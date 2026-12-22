# Eğitim reçetesi

Eğitim döngüsü yazarken ya da incelerken, optimizer, çizelge ve düzenlileştirme seçerken oku.

## 1. Referans döngü

Tam, küçük ve insanların unuttuğu parçaları içeriyor. CPU'da, tek GPU'da ve Apple silicon'da çalışır.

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

`evaluate` burada tam hassasiyette çalışır; hız için ileri geçişini aynı autocast içine al. Yalnızca float16 varsa autocast türünü buna çevir ve `scaler = torch.amp.GradScaler("cuda")` ekle: `scaler.scale(loss / group).backward()`, kırpmadan **önce** `scaler.unscale_(opt)`, sonra `scaler.step(opt)` ve `scaler.update()`. Scaler ile ara sıra sonsuz gradyan olağandır ve o adım atlanır; bu yüzden sert hatayı kaldır, `sched.step()` çağrısını da yalnızca `update()` içinde `scaler.get_scale()` düşmediyse yap. Checkpoint'e `scaler.state_dict()` ekle.

## 2. Öğrenme oranı

Her zaman vakit ayırmayı hak eden tek hiperparametre.

- 1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3 değerlerinde birkaç yüz adım çalıştır. Hâlâ kararlı olan en büyüğünü al; ileride kararsızlaşırsa yaklaşık 3 kat düşür.
- Güvenmek için değil denemek için tipik başlangıçlar: transformer ince ayarı 1e-5 ile 5e-5; yeni başlık 1e-3; sıfırdan küçük ağ ve AdamW 1e-3 ile 3e-4; konvolüsyonel ağda momentumlu SGD, batch 256 için 0,1.
- Batch boyutu değişince öğrenme oranı da genelde değişmeli: SGD için yaygın kural doğrusal, Adam türleri için karekök ölçekleme. İkisi de başlangıç tahminidir.
- Biriktirme yaparken scheduler'ı batch başına değil optimizer adımı başına ilerlet. `accum` kat uzun çizelge klasik bir sessiz hatadır.

## 3. Önceden eğitilmiş modele ince ayar

Aşağıdaki kademeli yol görüntü modellerine ve az veriye uygundur. Transformer metin kodlayıcılarda alışılmış reçete daha basittir: ısınmayla birlikte baştan itibaren her şeyi 1e-5 ile 5e-5 arasında eğit.

1. Ağırlıkların eğitildiği ön işlemenin **aynısını** kullan: boyut, normalizasyon, kanal sırası, tokenizer.
2. Gövdeyi dondur, başlığı bir epoch kadar eğit. Bu sayı tek başına yararlı bir temel çizgidir (linear probe).
3. Gövdeyi, başlığınkinden 5-10 kat küçük öğrenme oranıyla ya da katman bazında azalan oranla aç.
4. Az veri (yüzlerce): daha çok katman dondur, daha çok artırma yap ya da LoRA gibi adaptör kullan.
5. Donmuş BatchNorm katmanları `eval()` modunda kalmalı, yoksa kayan istatistikleri değişmeye devam eder. `requires_grad=False` bunu durdurmaz, `model.train()` da onları geri açar; yukarıdaki `set_train_mode` ikisini de çözer.

## 4. Düzenlileştirme, deneme sırasıyla

Daha çok veri, daha iyi etiket, gerçek çeşitliliği yansıtan artırma, önceden eğitilmiş başlangıç, erken durdurma, weight decay (AdamW ile 0,01-0,1), dropout (0,1-0,3, çoğunlukla başlıktan önce), label smoothing (0,1; kalibrasyonu değiştirir), görüntüde mixup veya cutmix, daha küçük model.

Önce modeli aşırı öğret, sonra düzenlileştir. Eğitim verisine hiç uymamış modelde düzenlileştirilecek bir şey yoktur.

## 5. Batch boyutu ve biriktirme

Biriktirme, ancak kayıp doğru ortalanırsa büyük batch'in gradyanını verir. Uzunluğu değişen token dizilerinde ortalamaların ortalamasına değil, biriken batch'lerdeki toplam gerçek token sayısına böl. BatchNorm yine küçük batch'i görür.

## 6. Checkpoint'ler

- Modeli, optimizer'ı, scheduler'ı, scaler'ı, adımı ve ayarları kaydet. Birebir devam için rastgelelik durumlarını ve verideki konumu da sakla.
- Geçici ada yazıp yeniden adlandır; böylece çökme yarım dosya bırakmaz.
- Son, en iyi ve birkaç dönemsel checkpoint'i tut. Devam etmeyi uzun çalıştırmadan **önce** dene: bir yanda 100 adım, öte yanda 50 adım, dur, devam et, 50 adım. Eğriler uyuşmalı.
- Ağırlıkların üstel hareketli ortalaması çoğu zaman ham ağırlıktan iyi sonuç verir; ikisini de değerlendir ve sakla.

## 7. Bütçeyle ayar

Sıra: öğrenme oranı, sonra düzenlileştirme ve artırma şiddeti, sonra batch boyutu ve çizelge uzunluğu, sonra mimari. Kısa çalıştırmalarda rastgele ara, en iyi birkaçını uzun çalıştırmaya taşı; sıralamanın eğitim süresiyle değişebileceğini unutma. Başarısızlar dahil her çalıştırmayı kaydet.
