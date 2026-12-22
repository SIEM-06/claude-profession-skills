# Training recipe

Read this when writing or reviewing a training loop, or choosing optimiser, schedule, and regularisation.

## 1. A reference loop

Complete and small, with the parts people forget. Works on CPU, one GPU, or Apple silicon.

```python
import math, os, random, numpy as np, torch
from torch import nn

def seed_everything(seed: int) -> None:
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)

def param_groups(model: nn.Module, weight_decay: float):
    """No weight decay on biases and normalisation weights (tensors with fewer than 2 dims)."""
    decay, no_decay = [], []
    for p in model.parameters():
        if p.requires_grad:
            (decay if p.ndim >= 2 else no_decay).append(p)
    return [{"params": decay, "weight_decay": weight_decay},
            {"params": no_decay, "weight_decay": 0.0}]

def warmup_cosine(step: int, warmup: int, total: int, floor: float = 0.01) -> float:
    if step < warmup:
        return (step + 1) / warmup
    progress = min(1.0, (step - warmup) / max(1, total - warmup))
    return floor + (1 - floor) * 0.5 * (1 + math.cos(math.pi * progress))

def set_train_mode(model):
    """model.train(), but BatchNorm layers whose weights are frozen stay in eval mode."""
    model.train()
    for m in model.modules():
        if isinstance(m, nn.modules.batchnorm._BatchNorm) and m.affine and not m.weight.requires_grad:
            m.eval()

@torch.inference_mode()
def evaluate(model, loader, loss_fn, device):
    model.eval()                                        # the caller switches back with set_train_mode
    loss_sum = correct = n = 0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        logits = model(x)
        loss_sum += loss_fn(logits, y).item() * len(y)     # weight by batch size
        correct += (logits.argmax(1) == y).sum().item()
        n += len(y)
    return loss_sum / n, correct / n

def train(model, train_loader, valid_loader, *, epochs, lr, device,
          weight_decay=0.05, accum=1, clip=1.0, ckpt="best.pt"):
    device = torch.device(device)                       # accepts "cpu", "cuda:0", or a torch.device
    model.to(device)
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.AdamW(param_groups(model, weight_decay), lr=lr)
    steps_per_epoch = math.ceil(len(train_loader) / accum)
    total = epochs * steps_per_epoch
    warmup = max(1, total // 20)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: warmup_cosine(s, warmup, total))
    use_bf16 = device.type == "cuda" and torch.cuda.is_bf16_supported(including_emulation=False)
    best = float("inf")

    for epoch in range(epochs):
        set_train_mode(model)
        opt.zero_grad(set_to_none=True)
        running, seen = torch.zeros((), device=device), 0
        for i, (x, y) in enumerate(train_loader):
            x, y = x.to(device, non_blocking=True), y.to(device, non_blocking=True)
            with torch.autocast(device_type=device.type, dtype=torch.bfloat16, enabled=use_bf16):
                loss = loss_fn(model(x), y)
            # the last group of an epoch may hold fewer than `accum` batches; build the loader with
            # drop_last=True, or a tiny last batch weighs as much as a full one
            group = min(accum, len(train_loader) - (i // accum) * accum)
            (loss / group).backward()
            running += loss.detach() * len(y); seen += len(y)    # .item() on every batch would stall the GPU
            if (i + 1) % accum == 0 or i + 1 == len(train_loader):
                norm = torch.nn.utils.clip_grad_norm_(model.parameters(), clip)
                if not torch.isfinite(norm):               # one GPU sync per step, accepted for safety
                    raise RuntimeError(f"non-finite gradient at epoch {epoch}, batch {i}")
                opt.step(); sched.step(); opt.zero_grad(set_to_none=True)
        val_loss, val_acc = evaluate(model, valid_loader, loss_fn, device)
        print(f"{epoch=} train_loss={running.item() / seen:.4f} {val_loss=:.4f} {val_acc=:.4f} grad_norm={norm:.2f}")
        if val_loss < best:
            best = val_loss
            torch.save({"model": model.state_dict(), "opt": opt.state_dict(),
                        "sched": sched.state_dict(), "epoch": epoch, "val_loss": val_loss}, ckpt + ".tmp")
            os.replace(ckpt + ".tmp", ckpt)                # a crash while saving cannot destroy the best file
    return best
```

`evaluate` runs in full precision here; for speed, wrap its forward pass in the same autocast. If only float16 is available, set the autocast dtype to it and add `scaler = torch.amp.GradScaler("cuda")`: `scaler.scale(loss / group).backward()`, then `scaler.unscale_(opt)` **before** clipping, then `scaler.step(opt)` and `scaler.update()`. With a scaler, an occasional non-finite gradient is normal and that step is skipped, so remove the hard error, and call `sched.step()` only if `scaler.get_scale()` did not fall in `update()`. Save `scaler.state_dict()` in the checkpoint.

## 2. Learning rate

The one hyperparameter that always deserves time.

- Run a few hundred steps at 1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3. Take the largest that is still stable, then go about 3 times lower if later training is unstable.
- Typical starting points, to be checked and not trusted: fine-tuning a transformer 1e-5 to 5e-5; a new head 1e-3; a small network from scratch with AdamW 1e-3 to 3e-4; SGD with momentum on convolutional networks 0.1 for batch 256.
- When batch size changes, the learning rate usually must too: linear scaling is the common rule for SGD, square root for Adam-type optimisers. Both are starting guesses.
- Step the scheduler per optimiser step, not per batch when accumulating. A schedule that is `accum` times too long is a classic silent error.

## 3. Fine-tuning a pretrained model

The gradual route below suits vision models and small data. For transformer text encoders the usual recipe is simpler: train everything from the start with 1e-5 to 5e-5 and warm-up.

1. Use the **exact** preprocessing the weights were trained with: size, normalisation, channel order, tokenizer.
2. Freeze the backbone, train the head for an epoch or so. This number is a useful baseline by itself (linear probe).
3. Unfreeze, with a backbone learning rate 5 to 10 times lower than the head, or layer-wise decay.
4. Little data (hundreds): freeze more, augment more, or use adapters such as LoRA.
5. When frozen, BatchNorm layers must stay in `eval()` mode, or their running statistics keep changing. `requires_grad=False` does not stop that, and `model.train()` switches them back; `set_train_mode` above handles both.

## 4. Regularisation, in the order to try

More data, better labels, augmentation that reflects real variation, a pretrained start, early stopping, weight decay (0.01 to 0.1 with AdamW), dropout (0.1 to 0.3, mostly before the head), label smoothing (0.1; it changes calibration), mixup or cutmix for images, a smaller model.

First get the model to overfit, then regularise. A model that never fitted the training data has nothing to regularise.

## 5. Batch size and accumulation

Accumulation reproduces the gradient of a large batch only if the loss is averaged correctly. For variable-length tokens, normalise by the total number of real tokens across the accumulated batches, not by the mean of means. BatchNorm still sees the small batches.

## 6. Checkpoints

- Save model, optimiser, scheduler, scaler, step, and config. For exact resumption also save random states and the data position.
- Write to a temporary name and rename, so a crash does not leave half a file.
- Keep the last, the best, and some periodic ones. Test resuming **before** the long run: train 100 steps, or 50, stop, resume, 50. The curves should agree.
- An exponential moving average of the weights often evaluates better than the raw weights; evaluate and save both.

## 7. Tuning on a budget

Order: learning rate, then regularisation and augmentation strength, then batch size and schedule length, then architecture. Use random search on short runs, promote the best few to longer runs, and remember that rankings can change with training length. Track every run including failed ones.
