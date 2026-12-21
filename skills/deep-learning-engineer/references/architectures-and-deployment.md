# Architectures, losses, and deployment

Read this when choosing a model or loss, or when moving a trained network to where it will run.

## 1. Choosing a starting point

Pick by task, data size, and deployment limit. Model names age quickly: search the model hubs and current leaderboards, then check licence, input size, and real latency yourself.

| Data | Sensible family |
|---|---|
| Images, small data or edge devices | Modern convolutional networks (ConvNeXt, EfficientNet type, MobileNet type) |
| Images, more data or strong self-supervised weights | Vision transformers |
| Text | Pretrained transformer encoders for classification and tagging, decoders for generation |
| Audio | Pretrained speech or audio encoders; spectrograms with an image network as a simple baseline |
| Sensor or time series | 1D convolutions or a small transformer; compare with boosted trees on window statistics |
| Graphs | Graph networks; compare with boosted trees on hand-made neighbourhood features |
| Several modalities | Pretrained encoders with late fusion first; joint training later |

Before accepting a bigger model, plot quality against latency for three sizes. The knee is usually the answer.

## 2. Losses

| Task | Loss | Watch for |
|---|---|---|
| One of C classes | Cross-entropy on logits | Class weights shift calibration |
| Several labels at once | Binary cross-entropy on logits | Threshold per label, `pos_weight` for rare ones |
| Regression | MSE; Huber or L1 with outliers | Normalise the target, invert it for metrics |
| Rare positives, dense prediction | Focal, or Dice plus cross-entropy | Focal scores are not probabilities |
| Similarity and retrieval | Contrastive (InfoNCE), triplet | Needs many or hard negatives; false negatives hurt |
| Sequences without alignment | CTC | After downsampling, input length ≥ target length + number of adjacent repeats ("aa" needs 3 frames), or the loss is infinite |

With several losses, log each separately. If one is 100 times larger, it is the only one being trained.

## 3. Export

1. Freeze the reference: save a few hundred real inputs and the original outputs.
2. Export to the target format: ONNX for portable runtimes, `torch.export` as the PyTorch graph format, or a vendor toolkit. TorchScript is legacy; avoid it for new work.
3. Compare outputs numerically, then compare the **task metric** on the full evaluation set.
4. Put pre- and post-processing under test too. Different resize or decoding libraries are the most frequent cause of "the exported model is worse".

```python
import numpy as np, onnxruntime as ort, torch

model.eval()
example = torch.randn(2, 3, 224, 224)
batch = torch.export.Dim("batch", min=1, max=64)
torch.onnx.export(model, (example,), "model.onnx", dynamo=True,
                  input_names=["image"], output_names=["logits"],
                  dynamic_shapes=({0: batch},))

sess = ort.InferenceSession("model.onnx", providers=["CPUExecutionProvider"])
x = torch.randn(5, 3, 224, 224)                    # a different batch size on purpose
with torch.inference_mode():
    ref = model(x).numpy()
out = sess.run(None, {sess.get_inputs()[0].name: x.numpy()})[0]
np.testing.assert_allclose(ref, out, rtol=1e-3, atol=1e-4)
```

## 4. Making it smaller and faster

Order by effort: right-size the input, choose a smaller architecture, lower precision, distil, prune.

- **16-bit** inference on GPU: nearly free, check quality anyway.
- **8-bit post-training quantisation:** needs a calibration set of a few hundred representative samples. Quantise weights per channel. Keep the first and last layers in higher precision if quality drops.
- **Quantisation-aware training** when post-training loses too much.
- **Distillation:** train a small model on the large model's soft outputs plus real labels, ideally with extra unlabelled data. Check that the teacher's licence allows it.
- **Pruning** speeds things up only when whole channels or heads go, or the runtime supports sparsity.
- Compare quality **per slice** after compression. The average can hold while the rare class collapses.

## 5. Measuring latency

Measure on the target device, with the real input size and real preprocessing, after warm-up, with the batch size used in production. Report median, 95th, and 99th percentile, plus throughput and peak memory. Test on a hot phone, not a cool one: throttling can halve the speed.

## 6. Handover sheet

```text
Model name, version, training config and code version
Input: shape, dtype, range, channel order, normalisation, resize method
Output: meaning, order of classes, threshold
Reference inputs and outputs for the parity test
Quality: overall and per slice, original and exported
Latency and memory: device, batch, percentiles
Licences: weights, data, code
Known failure cases
```
