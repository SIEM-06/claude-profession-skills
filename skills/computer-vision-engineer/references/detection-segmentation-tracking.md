# Detection, segmentation, tracking

Read this when choosing or training a model for a vision task.

## 1. Classification

Pretrained backbone, new head, then fine-tune everything with a small rate (see the `deep-learning-engineer` skill). With few images: frozen features from a self-supervised or image-text model with a linear classifier are strong and train in seconds. If the object is small in the picture, detect or crop first. Look at saliency maps with doubt; the better test is covering the background and seeing whether the answer changes.

## 2. Detection: choosing

| Need | Direction |
|---|---|
| Real time on small hardware | Small single-stage or light transformer detectors |
| Best accuracy on a server | Larger transformer detectors |
| No labels yet | Open-vocabulary detector with text prompts, to label and to prove feasibility |
| Rotated things (aerial, parts) | Detectors with oriented boxes |

Names and rankings change every few months: look at current comparisons, then measure two or three on **your** data. **Licence first:** the Ultralytics YOLO packages are AGPL-3.0 or paid; others such as RF-DETR, or D-FINE and RT-DETR type models, have been published under Apache 2.0, sometimes with exceptions for single model sizes. Check the exact file you will ship: the same architecture loaded through an AGPL package falls under that package's licence.

**Training order**

1. Convert the data, draw it, train on 20 images until they are learned by heart.
2. Default settings, pretrained weights, input size from the arithmetic of the smallest object.
3. Read misses and false alarms **before** changing settings.
4. Then: data, input size, model size. Loss weights and anchors last.

## 3. Small objects

In this order: optics and distance; larger input; **tiles with overlap** (overlap larger than the largest object the tiles must find, and also run the full image for large objects); crop to the relevant zone; model with a high-resolution output layer. Tiles multiply computing time by their number.

Two things go wrong with tiles. A box cut at a tile border overlaps the full box too little for ordinary merging, so a double stays: drop boxes that touch an inner border when the neighbouring tile covers the object, or merge per class by intersection over the **smaller** box (which can also swallow a small object standing in front of a large one of the same class). And a detector trained on shrunken full images sees another scale: train on tiles of the same size, empty ones included.

## 4. Merging boxes

Many detectors need non-maximum suppression; others deliver final results. Threshold too low: neighbouring objects are removed. Too high: doubles stay. Merge **per class** by default, so that overlapping objects of different kinds survive. Merge across classes if the model puts two similar labels on one object and different objects rarely overlap that much. The confidence threshold used for mAP (very low) is not the one for operation.

```python
from torchvision.ops import batched_nms

def postprocess(boxes, scores, labels, conf=0.35, iou=0.6):
    keep = scores >= conf
    boxes, scores, labels = boxes[keep], scores[keep], labels[keep]
    keep = batched_nms(boxes, scores, labels, iou)      # separately for each class
    return boxes[keep], scores[keep], labels[keep]
```

## 5. Segmentation

- **Semantic:** class per pixel (road, sky). **Instance:** every object by itself. **Panoptic:** both.
- Promptable models (Segment Anything type) are excellent for labelling and cutting out. They do not know your classes; combine them with a detector.
- Thin structures and small areas: Dice with cross-entropy, high resolution, a metric for borders.
- Area in mm² needs calibration, and an object in the plane that was calibrated.

## 6. Defects and anomalies

- Known kinds with examples: classification, detection, or segmentation.
- Few examples of defects, many good parts: anomaly detection that learns "normal" (comparison of pretrained features). Needs constant light and position; any change is "abnormal", dust included.
- Define the limit sample with quality management: from which length is a scratch a defect? Without this, the model is asked to settle an argument between people.
- The natural rate is low. With 0.5% defects, a system with 95% recall and 2% false alarms has a precision of only 19%: 0.475 ÷ (0.475 + 1.99). Plan a second check of rejected parts.

## 7. Tracking and counting

1. A good detector at a sufficient image rate. Tracking does not repair a poor detector.
2. Motion-based assignment (Kalman filter with overlap, ByteTrack type). Add appearance features when objects cross or disappear.
3. Settings: how long a lost track lives, how many hits confirm a new one, which overlap is accepted.

**Counting people or vehicles:** count tracks that cross a line, with direction, not boxes per frame. The track must be confirmed on both sides, which removes flicker at the line; the counter below does that with a dead zone and k frames in a row.

```python
import math

def side(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])

def crossed(prev, cur, a, b):
    """+1 or -1 when prev->cur crosses the segment a->b (ends included), else 0. A point on the line is no crossing."""
    s0, s1 = side(a, b, prev), side(a, b, cur)
    if s0 * s1 >= 0 or side(prev, cur, a) * side(prev, cur, b) > 0:
        return 0
    return 1 if s1 > 0 else -1

class LineCounter:
    """Counts a track once it has been k frames in a row beyond the dead zone (band, in pixels) on the other side."""
    def __init__(self, a, b, band=5.0, k=3):
        self.a, self.b, self.band, self.k = a, b, band, k
        self.state = {}                                  # track id -> [last confirmed point, its side, new side, hits]

    def update(self, track_id, point):
        d = side(self.a, self.b, point) / math.dist(self.a, self.b)
        now = 0 if abs(d) <= self.band else (1 if d > 0 else -1)
        st = self.state.setdefault(track_id, [None, 0, 0, 0])
        if now == 0 or now == st[1]:
            if now:
                st[0] = point
            st[2:] = [0, 0]
            return 0
        st[2:] = [now, st[3] + 1 if st[2] == now else 1]
        if st[3] < self.k:
            return 0
        result = crossed(st[0], point, self.a, self.b) if st[0] else 0
        st[:] = [point, now, 0, 0]
        return result
```

Delete the state of tracks that have ended. Set `band` from the jitter of a standing object, `k` from the image rate and the fastest object.

Use the bottom centre of the box for things standing on the ground; it lies on the ground plane, the centre does not. Dense crowds: density estimation instead of boxes.

**Speed and distance** need calibration (a homography from at least four known ground points) and are valid only on that plane. Give the error, measured with known distances.

## 8. Measuring and pose

1. **Calibrate** with a checkerboard or ChArUco board: 15 to 30 sharp views that fill the whole picture, tilted differently. Check the reprojection error on views that were not used, and undistort **before** any homography.
2. **Flat target:** homography. **Known 3D points:** solve the pose (PnP). **Unknown depth:** stereo or a depth sensor. A depth estimate from one picture has no dependable scale without a known length in view.
3. An object that is higher than the calibrated plane looks bigger. For precise gauging use a telecentric lens, whose magnification does not change with distance.
4. **Validate against a gauge:** 10 parts, 10 repetitions each. Report systematic error and repeatability separately, compared with the tolerance.
5. **Human or animal pose:** pretrained keypoint model, on crops when people are small. Measure per joint (OKS or PCK); wrists and ankles are worse than shoulders. Smooth over time, and give a joint "not visible" instead of a guess.

## 9. Classical methods still win

Fixed camera and light, clear contrast: threshold, contours, template matching, edge measurement with subpixel accuracy, colour in HSV or Lab, codes and markers. No training, explainable, quick, exact. Combine: network finds the part, classical code measures it.
