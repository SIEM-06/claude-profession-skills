# Computer Vision Engineer (Claude Skill)

A Claude skill that makes Claude work like a senior computer vision engineer: it calculates whether the target is visible before choosing a network, picks the simplest task that answers the question, splits by site and not by frame, and treats the camera as part of the system.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Images and data | Resolution arithmetic, light, collection, annotation rules, augmentation |
| Tasks | Detection, segmentation, small objects, defects, tracking, counting, measuring |
| Evaluation | IoU, mAP, thresholds, event metrics, error analysis, acceptance on site |
| Deployment and OCR | Live video, edge devices, camera health, documents, licences |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Machine Learning Engineer](../machine-learning-engineer/), [Deep Learning Engineer](../deep-learning-engineer/), [LLM & Generative AI Engineer](../llm-genai-engineer/), [MLOps & Production AI Engineer](../mlops-engineer/), [Data Engineer](../data-engineer/), [Data Scientist](../data-scientist/), [NLP Engineer](../nlp-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  images-and-data.md                  Visibility, light, collection, labels, splits, augmentation
  detection-segmentation-tracking.md  Choosing and training, small objects, defects, counting, pose
  evaluation.md                       Metrics, thresholds, events, error types, acceptance
  deployment-and-ocr.md               Video streams, edge, camera health, OCR, licences
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/computer-vision-engineer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/bilgisayarli-goru-muhendisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Count the cars that pass this line in the video."
- "Which camera do I need to see a 0.3 mm scratch?"
- "It works on my pictures but not on site."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Opened while writing:

- Licence pages of Ultralytics and Albumentations

Further reading on the same ground, not opened while writing:

- COCO evaluation definitions
- torchvision and OpenCV documentation

## Status

Version 0.1, December 2026. The Python examples were run on torchvision and OpenCV 5.1, with synthetic images and a local video file. No live camera or edge device was tried. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
