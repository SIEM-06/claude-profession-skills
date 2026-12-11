# Generative Production: Pipeline and Templates

Reference for Mode B. Tool-specific syntax is deliberately left out because it changes often. When a tool is named, look up its current documentation.

## 1. Creative brief template

```text
Project:
Purpose (what the asset must achieve):
Audience:
Key message (one sentence):
Placements and formats (e.g. Instagram feed 4:5, web hero 16:9, print A4 300 dpi):
Number of assets:
Brand constraints (colors, fonts, tone, existing style):
Must include:
Must avoid:
References the client likes (described, not copied):
Deadline and review steps:
```

If the user gives only a one-line request, fill the brief with assumptions, show it, and continue.

## 2. Art direction block

Write this in words before prompting. Offer two or three, recommend one.

| Element | Question it answers |
|---|---|
| Subject | What is shown, doing what |
| Composition | Framing, angle, focal point, negative space for text |
| Style and medium | Photo, 3D render, flat vector, watercolor, collage; era and technique |
| Color | Palette, dominant and accent colors, contrast level |
| Lighting | Source, direction, quality (soft, hard), time of day |
| Mood | The feeling in two or three words |
| Typography needs | Where text will sit; keep that area simple |

Describe styles by their qualities. Write "muted gouache illustration with visible brush texture and flat perspective", not the name of a living artist.

## 3. Prompt system

Split every prompt into a constant base and a variable part.

```text
[VARIABLE] Subject and action: a courier handing a parcel to a customer at a doorway
[VARIABLE] Scene: narrow city street, morning
[BASE] Style: flat vector illustration, geometric shapes, subtle grain texture
[BASE] Color: deep navy, warm coral accent, off-white background
[BASE] Lighting and mood: soft even light, friendly, calm
[BASE] Composition: subject on the right third, empty space on the left for a headline
[BASE] Exclusions: no text, no logos, no watermarks
[PARAMS] Aspect ratio, model version, style strength (use the tool's current syntax)
```

Guidelines:

- Put the subject first; most models weight early terms more.
- Prefer concrete nouns and visual terms over abstract praise words such as "stunning" or "masterpiece".
- Ask for empty space where typography will go.
- For video, add: shot type, camera movement, subject motion, duration, and what must stay constant between shots.
- For UI mockups, generated images are mood references only. Build real UI in a design tool or code with real components.

## 4. Selection rubric

Score candidates against the brief, not against taste.

| Criterion | Question |
|---|---|
| Message | Does it say the key message without explanation? |
| Audience fit | Would the audience recognize it as meant for them? |
| Brand fit | Do palette, tone, and style match the brand constraints? |
| Composition | Clear focal point, room for text, works at the smallest placement size? |
| Technical quality | Free of artifacts at full size? |
| Distinctiveness | Does it avoid the generic "AI look" (over-smooth skin, symmetric faces, purple-teal glow, cluttered detail)? |
| Risk | Free of look-alike logos, real faces, and sensitive stereotypes? |

State the winner and one sentence on why the runner-up lost.

## 5. Refinement

- Change one variable per round and note what changed.
- Fix local defects with editing tools (inpainting, erase, extend) instead of regenerating.
- Use a reference image when words stop working.
- Stop when the asset meets the brief. More rounds usually trade one flaw for another.

## 6. Consistency across a set

- Keep the base block identical across all assets.
- Use the tool's reference features for style and character where they exist; check current docs for names and limits.
- Fix the seed where the tool supports it, when you need small variations of one composition.
- Create a small style sheet for the set: palette values, line weight, texture, lighting direction, character description.
- Review the set side by side, not one at a time.

## 7. QA checklist

- [ ] Hands, fingers, teeth, eyes, ears
- [ ] Text, numbers, signs (expect errors; replace with real type)
- [ ] Object logic: reflections, shadows, perspective, items merging into each other
- [ ] Edges and backgrounds: halos, repeated patterns, melted details
- [ ] Brand safety: nothing resembling an existing logo, product, or character
- [ ] People: no resemblance to a real person; respectful, non-stereotyped representation
- [ ] Legibility at the smallest size it will be used
- [ ] Contrast of any text overlay (4.5:1 minimum)
- [ ] Alt text written for web use

## 8. Finishing and export

- Add typography, logo, and layout in a design tool; never rely on generated text or marks.
- Logos and icons must end as vectors. Use generation for exploration, then redraw.
- Upscale only after selection, and inspect the result at 100%.
- Export per placement: correct aspect ratio and pixel size, sRGB for screens, CMYK and 300 dpi only when the printer asks for it, and compressed web formats where load time matters.
- Name files consistently (project_asset_size_version) and keep the final prompt pack with the files so the set can be extended later.

## 9. Rights and disclosure checklist

- [ ] No living artist named as a style target
- [ ] No real person's likeness without consent
- [ ] No third-party logos, characters, or trade dress
- [ ] Tool's current commercial-use terms checked for the user's plan
- [ ] Client informed where copyright protection of AI output is uncertain (important for logos and key brand assets)
- [ ] Disclosure or labelling requirements checked for the platform and jurisdiction, especially for realistic media and advertising

This checklist is general information, not legal advice.

## 10. Prompt pack format for handoff

```text
PROJECT: <name>
DIRECTION: <one-line summary of the chosen art direction>
TOOL AND VERSION: <as verified on date>

BASE BLOCK:
<constant style, color, lighting, composition, exclusions>

ASSET 1: <name, placement, aspect ratio>
<variable block>

ASSET 2: ...

PARAMETERS: <current tool syntax>
REFERENCES: <style or character reference files>
NOTES: <what worked, what to avoid, seeds if used>
```
