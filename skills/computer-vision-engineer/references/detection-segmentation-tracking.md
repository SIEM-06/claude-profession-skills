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

In this order: optics and distance; larger input; **tiles with overlap** (overlap larger than the largest small object, merge at the borders, and also run the full image for large objects); crop to the relevant zone; model with a high-resolution output layer. Tiles multiply computing time by their number.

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

**Counting people or vehicles:** count tracks that cross a line, with direction, not boxes per frame. The track must be confirmed on both sides, which removes flicker at the line.

```python
def crossed(prev, cur, a, b):
    """+1 or -1 when the path prev->cur crosses the segment a->b, else 0. Points are (x, y)."""
    side = lambda p, q, r: (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    s0, s1 = side(a, b, prev), side(a, b, cur)
    t0, t1 = side(prev, cur, a), side(prev, cur, b)
    if (s0 >= 0) != (s1 >= 0) and (t0 >= 0) != (t1 >= 0):
        return 1 if s1 >= 0 else -1
    return 0
```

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
