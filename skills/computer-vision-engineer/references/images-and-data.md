# Images and data

Read this when planning a camera setup, collecting or labelling images, splitting, or augmenting.

## 1. Will it be visible? Calculate first

```text
pixels per mm        = image width in pixels / field of view in mm
pixels on the object = object size in mm × pixels per mm
field of view        ≈ sensor width × distance / focal length      (distance much larger than focal length)
motion blur in pixels = speed in mm/s × exposure in s × pixels per mm
```

Example: field of view 400 mm, camera 2448 pixels wide: 6.1 pixels per mm. A scratch of 0.3 mm covers 1.8 pixels: too little. For 3 to 4 pixels, enough to find a high-contrast scratch, you need 10 to 13 pixels per mm: a view of about 185 to 245 mm, so two or three cameras. To measure its width (about 10 pixels) you need 33 pixels per mm, a view of about 73 mm. A belt at 500 mm/s with 1 ms exposure at 6.1 pixels per mm blurs by 3 pixels; at 0.2 ms, 0.6 pixels.

These figures are the upper limit: lens sharpness, focus, and depth of field decide what is really resolved. Look at a test chart or a real part.

**And afterwards the network shrinks the image.** 2448 pixels resized to 640 divides everything by 3.8. Often the answer is tiles or a larger input, not another model.

## 2. Light and camera

- **Indoors, controlled:** keep light constant with your own lamp, a cover against daylight, and fixed exposure, gain, and white balance. Automatic settings change the picture between shots.
- **Outdoors or changing light:** fixed exposure gives white pictures at noon and black ones at night. Use automatic exposure with limits: a longest exposure (motion blur) and a highest gain (noise). Test the switch between day and night (infrared) mode.
- Direction reveals: low side light for scratches and embossing, backlight for outlines and holes, diffuse light for shiny parts, polarising filters against glare.
- Global shutter for fast movement; rolling shutter bends moving things.
- Fixed mount with marks. Record position and settings, so the camera can be put back.
- JPEG and video compression destroy fine texture. Save test images the way the system will really receive them.

## 3. Collecting

List the conditions that vary (site, camera, light, weather, background, kind, state, angle, distance, crowding), then fill a table of combinations. Cover the ones expected in use, not only the easy ones.

- **Variety beats number.** 500 images from 50 situations beat 5,000 from one.
- Rough start: 100 to 300 images per class for fine-tuning a classifier, several hundred to 1,500 objects per class for a detector. Then let the learning curve decide.
- Include **empty images** with the typical background. Without them, false alarms rise.
- Rare events: stage them safely, cut and paste with care, use synthetic images for training. Test only on real ones.
- From video choose frames that differ (scene change, movement), not every frame.
- Keep a record: site, camera, time, settings, rights to use.

## 4. Annotation rules

Write down with pictures: tight box or with margin; hidden objects (visible part or guessed whole); cut off at the border; smallest size to be labelled; groups; reflections and pictures of objects; doubtful cases (an "ignore" label).

- Label **all** instances. An unlabelled object teaches the detector to suppress it.
- Two people label 50 images. Match boxes, compare. Where people disagree about a defect, no model will be stable; ask the quality manager for the rule.
- Model-assisted labelling saves time, but the annotator accepts too easily. Check a random part from scratch.
- After every export, draw boxes on 50 random images. Typical faults: swapped x and y, relative as absolute, class number shifted by one, EXIF rotation ignored.

## 5. Split

Group by what is new in use: site, camera, day, production batch, person, video. Near-duplicates are found with a perceptual hash or embeddings. Keep one complete site or period as final test. If the score drops from 0.95 (random split) to 0.70 (new site), 0.70 is the truth.

## 6. Augmentation

| Change | Good for | Harmful when |
|---|---|---|
| Horizontal flip | Most scenes | Text, traffic signs, left and right matter |
| Vertical flip, rotation | Aerial, microscope, parts lying freely | Street scenes, upright objects |
| Crop, scale | Nearly always | The object disappears but the label stays |
| Brightness, contrast, colour | Changing light | Colour is the class |
| Blur, noise, compression | Real cameras | It hides the defect |
| Mosaic, mixing | Detectors with little data | End of training; switch off for the last epochs |

Box and mask must move with the image; a library does this if the boxes are passed to it. Check the licence of the library too: the classic `albumentations` is MIT but no longer actively developed, its successor is under AGPL or a commercial licence; `torchvision.transforms.v2` handles boxes and masks as well.

```python
import torch
from torchvision import tv_tensors
from torchvision.transforms import v2

train_tf = v2.Compose([
    v2.RandomPhotometricDistort(p=0.5),
    v2.RandomIoUCrop(),
    v2.RandomHorizontalFlip(p=0.5),
    v2.Resize((640, 640)),
    v2.SanitizeBoundingBoxes(),          # drops boxes that became empty, with their labels
    v2.ToDtype(torch.float32, scale=True),
])
h, w = image.shape[-2:]                  # image: uint8 tensor, C×H×W
image, target = train_tf(tv_tensors.Image(image), {
    "boxes": tv_tensors.BoundingBoxes(boxes, format="XYXY", canvas_size=(h, w)),
    "labels": labels,
})
```

`Resize((640, 640))` changes the proportions. If the deployed system pads instead (letterbox), do the same here.
