# Evaluating vision systems

Read this when reading or choosing metrics, setting thresholds, or analysing errors.

## 1. The terms

- **IoU:** overlap divided by union. For small objects it is harsh: a 10×10 box shifted by 2 pixels in both directions has IoU 0.47.
- **Precision, recall** at one IoU and one confidence limit: what operation feels like.
- **AP:** area under the precision-recall curve of one class. **mAP50:** mean over classes at IoU 0.5. **mAP50-95:** mean over ten IoU limits from 0.5 to 0.95, stricter about position.
- **Dice (F1) and IoU for masks:** Dice = 2 IoU ÷ (1 + IoU). Do not compare one with the other.
- **MOTA, IDF1, HOTA** for tracking: MOTA reflects mostly detection, IDF1 keeping the identity, HOTA balances both.

mAP helps to compare models. It does not tell how the system behaves: it averages over all thresholds and gives rare classes equal weight. **Always add** recall, precision, and false alarms per hour or per 1,000 images at the operating point.

If location does not matter (alarm, count), mAP50-95 punishes what nobody needs. Choose the metric that the decision uses.

## 2. Matching, in code

```python
import numpy as np

def iou_matrix(a, b):
    """a: N×4, b: M×4, xyxy."""
    a, b = np.asarray(a, float).reshape(-1, 4), np.asarray(b, float).reshape(-1, 4)
    lt = np.maximum(a[:, None, :2], b[None, :, :2])
    rb = np.minimum(a[:, None, 2:], b[None, :, 2:])
    inter = np.clip(rb - lt, 0, None).prod(-1)
    area = lambda x: (x[:, 2] - x[:, 0]) * (x[:, 3] - x[:, 1])
    return inter / np.maximum(area(a)[:, None] + area(b)[None] - inter, 1e-9)

def match(pred, scores, truth, iou_min=0.5):
    """One image, one class. Greedy by score. Returns (tp, fp, fn) index lists."""
    ious, free = iou_matrix(pred, truth), set(range(len(truth)))
    tp, fp = [], []
    for i in np.argsort(-np.asarray(scores, float), kind="stable"):
        j = max(free, key=lambda t: ious[i, t], default=None)
        if j is not None and ious[i, j] >= iou_min:
            tp.append((int(i), j)); free.discard(j)
        else:
            fp.append(int(i))
    return tp, fp, sorted(free)
```

For published numbers use an established tool (the COCO evaluation), since details such as the limit of 100 detections per image and "crowd" regions change the result.

## 3. Threshold

Draw recall against false alarms per hour (or per 1,000 parts) and let the user choose the point, with the consequences in their words: "At this setting we find 97 of 100 defects and reject 12 good parts out of 1,000." Separate thresholds per class are normal. Choose on validation data and confirm on the test set.

**Events:** define start, end, and which delay counts as detected. Require k hits in the last n frames: this removes flicker and adds delay (k ÷ image rate). Report events found, false alarms per day, delay.

**Counting:** error per interval, bias (systematically too few?), and total error. Errors that cancel over a day can matter per hour.

## 4. Errors, sorted

| Kind | Sign | Usual remedy |
|---|---|---|
| Missed, small | Recall low only for small ones | Optics, input size, tiles |
| Missed, hidden or cut | Crowds, borders | Such examples, tracking, second camera |
| Missed, new look | Kind or view absent in training | Collect it |
| Background taken for object | Same place, again and again | Empty images of that place, mask the zone |
| Wrong class | Similar kinds | Merge classes, or second stage on the crop |
| Bad position | Good at IoU 0.5, bad at 0.75 | Label rules, resolution |
| Double | Two boxes on one object | Merging threshold |
| Label wrong | Model is right | Correct the labels, first in the test set |

Look at the 50 most confident false alarms and 50 random misses. In many projects a noticeable part turns out to be wrong labels.

## 5. By condition

A table with day and night, rain, each site, size (small under 32², medium up to 96², large above, in pixels at evaluation size), and occlusion, each with counts. Add tests in which one thing is changed on purpose: darker, blurred, compressed, turned by 5 degrees, shifted. They show how close the edge is.

## 6. How sure?

Resample **sites or videos**, not frames, for the interval. With three test sites you know the performance on three sites. Say so.

## 7. Acceptance on site

```text
Duration and number of events agreed in advance (e.g. two weeks, at least 100 true events)
Truth from a second person who does not see the system's result
Bar per condition, not only overall
List of excluded situations, signed by both sides
What happens when missed: more data, changed setup, or stop
```
