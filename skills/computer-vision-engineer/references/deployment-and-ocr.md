# Deployment, video, and OCR

Read this when bringing a vision system to its device, working with video streams, or reading text.

## 1. Time budget

At 25 images per second there are 40 ms for **everything**: capture and decode, resize, network, post-processing, logic, output. Measure each part. Decoding and resizing on the CPU often take longer than the network.

- Do you need every frame? People walking: 5 to 10 per second are often enough.
- **Drop old frames, do not queue them.** A growing buffer makes a live system show the past.
- Work in parallel stages (capture, inference, output) with a queue of length 1 or 2.
- Decode in hardware, use batches over several cameras, 16- or 8-bit inference (check quality for small objects again after quantising).

```python
import threading, time
import cv2

class LatestFrame:
    """Keeps only the newest frame of a stream and reconnects when it breaks."""
    def __init__(self, url: str, retry_s: float = 2.0):
        self.url, self.retry_s = url, retry_s
        self._lock, self._frame, self._t = threading.Lock(), None, 0.0
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True); self._thread.start()

    def _run(self):
        while not self._stop.is_set():
            cap = cv2.VideoCapture(self.url, cv2.CAP_FFMPEG, [       # or a stalled camera blocks read() for long
                cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 5000, cv2.CAP_PROP_READ_TIMEOUT_MSEC, 5000])
            while not self._stop.is_set():
                ok, frame = cap.read()
                if not ok:
                    break
                with self._lock:
                    self._frame, self._t = frame, time.monotonic()
            cap.release()
            self._stop.wait(self.retry_s)

    def read(self, max_age_s: float = 1.0):
        """Newest frame (BGR), or None if there is none or it is too old: treat None as a fault."""
        with self._lock:
            fresh = self._frame is not None and time.monotonic() - self._t <= max_age_s
            return self._frame.copy() if fresh else None

    def close(self):
        self._stop.set(); self._thread.join(timeout=5)
```

OpenCV delivers **BGR**; most networks expect RGB. Forgetting it is a frequent cause of "worse after deployment". For RTSP, transport over TCP avoids smeared pictures at the price of some delay.

**Export** (ONNX, then TensorRT, OpenVINO, Core ML, or similar): fix the input shape or declare which dimensions vary; decide whether box merging is inside the exported graph; calibrate 8-bit with a few hundred images **from the site**; compare raw outputs with the training framework on the same tensors before measuring accuracy. Remaining differences usually come from resizing: PIL, OpenCV, and the device interpolate differently.

## 2. Where to run it

| Place | For | Against |
|---|---|---|
| On the device | Privacy, delay, no network | Limited computing, updates, heat |
| Local server | Several cameras, control | Hardware on site |
| Cloud | Load that varies, large models | Bandwidth, delay, data protection |

Often good: detection on the device, only events or cuts are sent.

## 3. The camera is part of the system

Watch: no image, frozen image (consecutive frames identical), too dark or bright, blurred (variance of the Laplacian against this camera's normal value), shifted (compare with a reference picture), covered, dirty. Each has an alarm and a defined behaviour. A system that sees nothing must not report "no defect".

Also watch: detections per hour against the same time last week, share of low confidence, processing time, temperature. Store a random sample and doubtful cases, within data protection rules, for later training.

**Updating devices:** signed packages, a few first, automatic return to the old version, configuration per site in version control.

## 4. Handing over to a person or machine

Show the picture with the box and the reason. Make "wrong" one click; this is your next training data. For machines: what happens on timeout or doubt (sort out for checking), and who may override. Emergency stops and safety functions belong to certified equipment.

## 5. OCR and documents

1. **Decide the type:** digital PDF (take the text directly, no OCR), clean scan, phone photo, text in a scene, handwriting.
2. **Prepare:** rotate, straighten, correct perspective, about 300 dpi or characters at least 20 to 30 pixels high, contrast. Strong black-and-white conversion helps old engines and harms modern ones.
3. **Choose:** classic engine for clean print; neural OCR for photos and many scripts; document or multimodal model for tables, forms, and relations. Test on 50 of your own documents, in your language.
4. **Extract:** key words with position, or a layout or multimodal model with a schema.
5. **Check in code:** sums (net + tax = total), check digits, dates, known customers. Two independent readings that agree are a strong sign.
6. Doubtful fields go to a person, with the cut-out picture.

- Multimodal models can produce **plausible text that is not there**, especially with blurred numbers. Ask for the position or a second reading for amounts and IDs.
- **Measure per field,** exact match, besides the character error rate. 99% per character is about 90% for a field of 10 characters.
- Meters, displays, number plates: find the zone, straighten, read, check format, combine over several frames by majority.
- Turkish and others: test ı, İ, ş, ğ, and that the engine has the language installed.

## 6. Licences and rights

| Check | Typical trap |
|---|---|
| Code | AGPL: distributing it, also inside a device or on a customer's server, or offering a modified version over a network, can oblige you to release source code under the same licence. Vendors may also claim models trained with their package. Take legal advice, buy a commercial licence, or choose a permissive detector **before** training |
| Weights | Different licence than the code; research only |
| Dataset | Non-commercial, or images without permission of the people shown |
| Video codec, SDK | Fees, limits per device |

Write a list with version and licence for each part. Changing the detector after the launch is expensive.

## 7. Before going live

- [ ] Same result for 100 images on the development machine and on the device
- [ ] 72 hours of continuous running, memory and temperature stable
- [ ] Power, network, and camera failure tried
- [ ] Time synchronised; time stamps with zone
- [ ] Signs, notices, and storage periods for people in view are settled
- [ ] Someone on site knows how to clean, align, switch off, and whom to call
