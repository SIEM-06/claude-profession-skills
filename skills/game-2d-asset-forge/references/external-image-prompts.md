# External image generator prompts (Mode B)

How to get usable game assets out of image generators, and how to describe what to ask for. Generator features change every few months; the tool notes below were checked in December 2026 and should be re-checked against the tool's documentation before relying on a parameter.

## What generators are good and bad at

| Good | Bad |
|---|---|
| one isolated subject, clear view | the same character identical across many poses |
| concept art, key art, backgrounds, splash screens | true pixel grids (pixels drift in size) |
| icons as a set when one style reference is reused | sprite sheets with fixed cell sizes and a constant baseline |
| props, items, tile textures | exact palettes (they approximate colours) |
| texture ideas for 3D | transparent backgrounds (most fake them with a checkerboard) |

So the pipeline is: generate the hero image, clean it, then make game-ready derivatives yourself (downscale to grid, cut out, rig, slice).

## Prompt structure

```text
[asset category and view] [subject, silhouette and key props] [pose or layout]
[isolation and cleanliness] [STYLE_TOKEN_BLOCK] [lighting] [negatives]
```

- **Category and view:** "2D game sprite, side view", "isometric 2:1 game tile", "top-down three-quarter game prop", "inventory icon, front view".
- **Subject:** what it is and what makes its silhouette: "stocky dwarf blacksmith with an oversized hammer resting on one shoulder, leather apron, braided beard".
- **Pose or layout:** "standing idle, full body, centered", "character turnaround: front, three-quarter, side, back, evenly spaced in one row".
- **Isolation:** "isolated on a plain flat white background, no cast floor shadow, full body in frame, nothing cropped". For white or very light subjects use "plain flat chroma green #00FF00 background" instead.
- **Style:** paste the art bible's `STYLE_TOKEN_BLOCK` verbatim.
- **Lighting:** the bible's key light, "lit from the top-left".
- **Negatives:** "no text, no watermark, no signature, no border, no frame, no extra characters".

Do not use: named living artists, studio names, copyrighted characters or franchises, "in the style of <game>". They raise legal risk and make the game look derivative.

## Tool notes

### Midjourney (V9, default since 9 December 2026)

- Parameters at the end of the prompt: `--ar 1:1` (whole numbers), `--raw` (less of Midjourney's own beautification; use it for asset work), `--s 50` to `--s 150` (lower stylize keeps closer to the prompt), `--no text, watermark, shadow`, `--seed <n>` (V9 seeds give near-identical but not exact results), `--tile` for seamless textures (V9 also lists directional `--tile x` / `--tile y`), `--chaos 0` for consistent sets.
- Consistency: `--sref <image URL or style code>` with `--sw` (style weight) to lock a series to one look. Omni Reference (`--oref`, `--ow`) is a V7 feature and does not work in V9; V9 uses its Edit model for changes from a reference image.
- Not in V9: `--q`, `::` multi-prompt weights, Turbo.
- No real transparency: generate on flat white or green and remove the background afterwards.

Example:

```text
2D game sprite, side view, stocky dwarf blacksmith with an oversized hammer resting on one shoulder, leather apron, braided beard, standing idle, full body, centered, isolated on a plain flat white background, no cast floor shadow, <STYLE_TOKEN_BLOCK>, lit from the top-left --ar 1:1 --raw --s 75 --no text, watermark, frame, extra characters
```

### FLUX.2 (Black Forest Labs)

- Variants: [pro] and [flex] (API), [max], [dev] (open weights, non-commercial use), [klein] (small; the 4B open weights are Apache 2.0, the 9B weights non-commercial). Check the licence of the variant before commercial use.
- Reference images: up to 8 through the API for [pro], [flex] and [max] (about 6 recommended for [dev], 4 for [klein]). Pass the hero image and style references to keep a set consistent.
- Reads HEX colour codes in the prompt, so the bible's palette can be given exactly: "palette strictly #2B2A3A, #F2B544, #7FC8A9".
- Write natural, descriptive sentences; [klein] does no prompt upsampling, so be explicit.
- No parameter syntax like Midjourney's; aspect ratio and seed are API or UI fields.

### Google image models (Imagen, Gemini image models)

- Natural-language prompts; good at following edits on a provided image ("same character, now holding a torch, same style"), which helps with pose variations.
- Use the same isolation and negative wording in sentence form ("The background is plain flat white. There is no text.").

### Stable Diffusion and ComfyUI

- Full control: fixed seed, a style LoRA trained on the game's own art, ControlNet (pose or line art) to force poses and silhouettes, IP-Adapter for character consistency.
- Pixel art: generate at 8x the target grid, then downscale with nearest-neighbour and quantise to the bible's palette.
- Check the licence of every model and LoRA; many are non-commercial.

## Cleaning the output

1. **Background removal:** use a dedicated tool (rembg, an editor's subject selection, or the generator's own remover) instead of trusting a transparent request. Check edges on dark and light backgrounds for halos.
2. **Pixel art:** downscale with nearest-neighbour to the grid size, reduce to the bible's palette (indexed colour), then fix stray pixels, doubles and the outline by hand.
3. **Painted art:** crop to the cell, align the feet to the baseline, export at display size (or 2x with mipmaps).
4. **Consistency pass:** put all assets of a scene side by side at game size; adjust levels so values match the bible's tiers.
5. **Record** the prompt, tool, seed and licence in the manifest entry (`prompt`, `source`, `license`).

## Requests from a human artist instead

When the user or an artist will draw the asset, give them a spec instead of a prompt:

```text
Asset: hero_walk            Drop path: assets/sprites/hero/hero_walk.png
Cell: 32x32 px              Frames: 8, one horizontal strip, 256x32 total
Pivot: bottom-center (16, 31)   Baseline: y = 31 in every frame
Palette: art bible ramps only (attached swatch)   Outline: 1 px sel-out
Light: top-left             Facing: right (the game flips for left)
Timing: 100 ms per frame, contact frames 0 and 4
```

## Disclosure and rights

- Platforms ask about AI-generated content that players see. Steam's content survey covers generated art shipped in the game (its January 2026 rewording focuses on content players consume, not on AI tools used behind the scenes). The user decides what to declare; record `source` in the manifest so the answer is easy.
- Copyright protection for purely AI-generated images is limited or absent in several jurisdictions, which matters for trademarks and logos: keep human-made work at the core of logos and key characters if the user wants to protect them.
