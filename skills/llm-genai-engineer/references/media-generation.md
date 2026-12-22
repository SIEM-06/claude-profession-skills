# Image, video, and audio generation

Read this when building a pipeline that generates or edits media. For art direction and prompt style, use the `ai-designer` skill when installed.

## 1. Before choosing a model

```text
Use and audience, volume per day, who approves each asset
Must be exact: product shape, logo, text, face, colours
Rights: commercial use of the output, licence of weights and adapters, consent of people shown
Format: size, aspect ratio, duration, sample rate
Limits: seconds per asset, cost per accepted asset
```

If something must be exact, do not generate it. Generate the background and place the real product photo, logo, and text with ordinary image code.

## 2. Images

| Need | Technique |
|---|---|
| New image | Text to image |
| Keep layout or pose | Structural control (edges, depth, pose) |
| Same character, product, or style | Reference images; a trained adapter (LoRA) if references are not enough |
| Change one area | Mask and inpaint, then composite the untouched original back outside the mask |
| Larger | Upscaler, and check that it invented nothing |

- Diffusion settings that matter: steps, guidance (too high looks burnt), resolution near the trained one, seed. Fix the seed while comparing prompts.
- Training an adapter: 10 to 30 varied, sharp, captioned images. Caption what should stay variable. Overtrained means every output has the same pose or background. Only with the right to use the images.
- Store with each asset: model and version, prompt, seed, settings, references, date. Otherwise the picture the client loved cannot be made again.

## 3. Video

Work from an approved still (image to video), in short shots, one action and one camera move per shot, then edit. Check each clip for changing faces, hands, text, and physics. Expect to discard many: plan the budget by **accepted** second, not generated second.

## 4. Speech and voice assistants

- **Recognition:** test with your microphones, accents, noise, and vocabulary. Track word error rate, and separately the errors in names, numbers, and medicines, which matter more. Watch for text invented during silence.
- **Synthesis:** listen to names, numbers, dates, abbreviations, and language mixing. Normalise text before synthesis.
- **Voice agents:** time from the end of speech to the first sound decides whether it feels alive. Stream each stage, allow interruption, detect the end of a turn carefully, confirm critical data by reading it back.
- Say at the start that it is an automated voice. Recording and disclosure rules vary by country.

## 5. Quality control

- Automatic: size, duration, black frames, clipping, readable text (OCR), similarity to the reference, safety filter.
- By eye: a fixed checklist, and blind comparisons between versions.
- Aggregate scores (FID, CLIP score) compare models in bulk; they do not tell whether **this** picture is usable.
- Main business metric: **acceptance rate**, and cost per accepted asset = (generation cost + cost of reviewing one attempt) ÷ acceptance rate + finishing work. Rejected attempts are reviewed too, and at 10 to 30% acceptance review is often the larger part.

## 6. Rights and honesty

- No voice or likeness of a real person without documented consent. No imitation of a living artist as a selling point.
- Keep provenance data (such as C2PA content credentials) and watermarks; do not remove them.
- Labelling duties for synthetic media exist or are arriving in several places, including the EU AI Act. Check what applies where the content is shown.
- Copyright protection of generated output differs by country. Say so when a client expects exclusive rights.
- Generated images must not be presented as evidence, news photos, product results, or customer testimonials.
