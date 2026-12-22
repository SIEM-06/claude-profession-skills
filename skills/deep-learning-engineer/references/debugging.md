# Debugging training

Read this when a network does not learn, diverges, or behaves differently from what was expected. Change one thing at a time and prefer tests that take a minute.

## 1. Symptom table

| Symptom | Likely causes, most common first | Quick test |
|---|---|---|
| Cannot overfit one batch | Labels misaligned, wrong loss or activation, frozen parameters, detached graph, learning rate far off | Print shapes, dtypes, min and max; list parameters whose `grad` is `None` |
| Initial loss far from ln(C) | Unnormalised inputs, bad output layer initialisation, wrong labels | Print logits: they should be small and similar |
| Initial loss about ln(C), but it stalls well above zero even on one batch | Softmax applied before `CrossEntropyLoss`; with 10 classes the loss then cannot fall below 1.46 | The output rows must not sum to 1 |
| Loss flat from the start | Learning rate too low or far too high, dead activations, inputs constant after preprocessing | Sweep the rate over 5 orders; look at the decoded inputs |
| Loss falls, then becomes NaN | Learning rate too high, float16 overflow, `log(0)`, division by zero, one corrupt sample | Run in float32; lower the rate 10 times; check each batch with `isfinite` |
| Loss spikes now and then | Bad batches, no clipping, rate too high at the end of warm-up | Log the indices of the batch at each spike and look at it |
| Train good, validation bad | Overfitting, or validation preprocessed differently, or a split problem | Evaluate the **training** set through the validation code path |
| Validation better than train | Dropout and augmentation active only in training (normal), or leakage | Evaluate the training set in eval mode |
| Validation jumps around | Small validation set, learning rate too high, BatchNorm with small batches | Enlarge validation; use an averaged model |
| Good in training, bad after loading | Missing `eval()`, different preprocessing, or keys not loaded: compiled models save names with `_orig_mod.`, DDP with `module.`, and `strict=False` hides the mismatch | Compare outputs on one fixed input before saving and after loading |
| Predicts one class | Imbalance, learning rate too high, labels broken | Count predictions and labels per class |
| Metric good, users unhappy | Validation data does not look like reality | Read 50 real failures |

The strongest test in the table is evaluating training samples through the validation path. If training loss is 0.1 and the same samples score 2.0 there, the problem is code, not overfitting.

## 2. Bugs that do not raise errors

- `CrossEntropyLoss` given probabilities instead of logits. It applies log-softmax itself. For binary or multi-label use `BCEWithLogitsLoss` on raw logits.
- Broadcasting: `pred` of shape (N, 1) and `target` of shape (N) in `MSELoss` gives an N×N comparison. PyTorch warns, once. Assert equal shapes.
- `view` or `reshape` used where `permute` or `transpose` was needed: shapes agree, content is scrambled.
- `zero_grad` missing, or called between accumulation steps.
- Parameters created after the optimiser was built, or layers kept in a plain Python list instead of `nn.ModuleList`: they never train.
- Attention or padding mask inverted. PyTorch modules do not all use the same meaning for `True`: in `scaled_dot_product_attention`, `True` means "may attend"; in `nn.MultiheadAttention` masks, `True` means "ignore". Test it: changing a padded token must not change the output; changing a future token must not change earlier outputs in a causal model.
- Shuffling images and labels separately.
- Augmentation that destroys the label: flipping digits or text, rotating "left arrow".
- Averaging a metric such as F1 or AUC over batches. Collect all predictions, compute once.
- Random crops cached once, so every epoch sees the same "random" sample.
- Data loader workers repeating the same random numbers. PyTorch seeds `random` and NumPy's global state for each worker, but a `np.random.default_rng()` object created in the dataset's `__init__` is copied to all of them. Create it inside the worker. Draw a few samples from every worker and compare.

## 3. Instruments

```python
def report(model):
    """Call after backward(), before the optimiser step."""
    for name, p in model.named_parameters():
        if not p.requires_grad:
            continue
        if p.grad is None:
            print(f"{name:50s} NO GRAD"); continue
        g, w = p.grad.norm().item(), p.detach().norm().item()
        print(f"{name:50s} grad={g:.2e} weight={w:.2e} ratio={g / (w + 1e-12):.1e}")
```

- `torch.autograd.set_detect_anomaly(True)` names the operation whose **backward** pass produced a NaN. It does not check forward outputs or infinities. Slow; use it for a few steps only.
- Forward hooks to record activation mean, standard deviation, and share of zeros per layer.
- **Dependency test:** set the loss to the sum of output `i` only, backpropagate to the input, and check that only sample `i` has a gradient. Run it in `eval()`, since BatchNorm mixes samples legitimately in training. It exposes mixing across the batch dimension.
- Compare with a known-good implementation: same weights, same input, compare layer by layer until the first difference.

## 4. NaN procedure

1. Reproduce from the last good checkpoint with the same batch.
2. Is the input finite? Is the target in range? An index outside the class count fails clearly on the CPU, so move there for a readable error.
3. Is it the forward pass or the backward pass? Check `torch.isfinite(loss)` before `backward()`. Not finite: find the first bad layer with forward hooks. Finite, but the gradients are not: anomaly mode names the operation.
4. Try float32. If it disappears, the cause is range: normalise earlier, keep the loss and softmax in float32, or use bfloat16.
5. Look for `sqrt`, `log`, division, `norm` at zero (the gradient of `sqrt(0)` is infinite). Add the epsilon **inside** the function.
6. Lower the rate, lengthen warm-up, clip. If only this helps, find out what grew: log the gradient norm.

## 5. Reproducibility

Seeds fix one machine and one software version at best. `torch.use_deterministic_algorithms(True)` makes non-deterministic operations raise an error, at a speed cost. Different hardware, batch layout, or library versions still change the last digits, and training amplifies them. So: use fixed seeds for debugging, and several seeds with mean and spread for conclusions. A gain smaller than the seed spread is not a gain.

## 6. When it learns, but not enough

Decide which gap dominates before choosing a remedy:

- **Training error above target:** larger or better pretrained model, longer training, less regularisation, better optimisation, or labels too noisy to do better (measure human agreement).
- **Training fine, validation poor:** more or better data, augmentation, regularisation.
- **Validation fine, real use poor:** the validation set does not represent reality. Rebuild it.
- Then read errors and group them. Fixing the labels in the worst class often beats a week of architecture work.
