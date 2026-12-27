# Studio protocol: how the five game art skills work together

This file is identical in all five game art studio skills. If you change it, change it in all five folders.

## The five roles

| Skill | Owns | Reads | Never edits |
|---|---|---|---|
| `game-art-director` | `docs/art-bible.md`, the theme token file, the manifest's top-level fields | the whole repo | gameplay code |
| `game-ui-implementer` | UI components, screens, UI theme resources | art bible, tokens, manifest | the art bible, token values |
| `game-2d-asset-forge` | 2D sprites, tiles, icons, atlases, 2D loaders | art bible, tokens, manifest | UI layout, shaders |
| `game-3d-pipeline` | meshes, materials, lighting rig, model loaders | art bible, tokens, manifest | UI, post-processing |
| `game-tech-artist` | shaders, VFX, post-processing, camera feel, quality settings | art bible, tokens, manifest | token values, asset source files |

A role that needs something another role owns writes a request into the manifest's `requests` array (see below) and tells the user. It does not quietly change the other role's file. The one exception: any role may fix an obvious typo or a broken import in another role's file, and must say so in its reply.

## The three shared files

All five roles read these before they work. They are the reason the user never has to explain the style twice.

1. **`docs/art-bible.md`**: the visual rules in at most about 80 lines. Pillars, camera and scale, the colour table, lighting, outlines, typography, forbidden patterns, and the `STYLE_TOKEN_BLOCK` for external generators.
2. **The theme token file**: the same colours and numbers as code the game imports. Its path depends on the engine:
   - Web (TypeScript): `src/config/artTokens.ts`, plus `src/styles/art-tokens.css` when the UI is DOM/CSS
   - Godot 4: `res://config/art_tokens.gd`
   - Unity: `Assets/Scripts/Config/ArtTokens.cs`
   - Other engines: the nearest equivalent, recorded in the manifest's `tokenFile` field
3. **`docs/asset-manifest.json`**: the register of everything the studio made or is waiting for. Schema below; a validator ships in every skill as `scripts/validate_manifest.py`.

If the project already keeps these somewhere else, use the existing location and write it into the manifest's `paths` object instead of creating a second copy.

## When the shared files are missing

- If there is no art bible and the user asked for UI, sprites, models or effects, do not stop. Read the existing visuals, derive a small temporary token set from them, mark it in code with a `// TEMP TOKENS: run game-art-director` comment (or the language's equivalent), and say in the reply that running `game-art-director` will unify it.
- Never invent a full art bible from inside another role. That is the art director's job, and two competing bibles are worse than none.

## Order of work

1. `game-art-director` once at the start, and again for a visual overhaul.
2. The other four in any order, in parallel if the user wants, because each owns different files.
3. After the user plays the build: small "delta" requests to one role at a time ("the background is too bright, the player gets lost"). The role changes only its own files and does not re-run its whole setup.

A change to the palette or the style goes back to the art director. The art director bumps `styleVersion` in the manifest, and every asset whose `styleVersion` is lower is flagged `stale` until its owner revisits it.

## Manifest schema (version 1)

```json
{
  "manifestVersion": 1,
  "project": "Ember Hollow",
  "engine": "godot-4",
  "styleVersion": 1,
  "targetResolution": [1920, 1080],
  "pixelGrid": 16,
  "unitsPerMeter": 1,
  "tokenFile": "res://config/art_tokens.gd",
  "paths": { "artBible": "docs/art-bible.md" },
  "sprites": [],
  "models3d": [],
  "uiScreens": [],
  "shaders": [],
  "vfx": [],
  "requests": []
}
```

`pixelGrid` is `null` for non-pixel games. `unitsPerMeter` is `1` for Godot, Unity and Three.js; set it for engines that use other units (Unreal uses centimetres, so `100`).

Every entry in the five asset arrays has these fields:

| Field | Type | Meaning |
|---|---|---|
| `id` | string, unique across the file | `snake_case`, such as `hero_idle`, `prop_barrel`, `hud_main`, `fx_hit_flash` |
| `owner` | one of the five skill names | who made it and may change it |
| `status` | see below | where it stands |
| `path` | string | file path in the project (the planned path while awaiting) |
| `styleVersion` | integer | the `styleVersion` it was made for |

Status values: `procedural-live` (generated in code and running), `awaiting-raster` (external 2D image expected; a fallback is running), `awaiting-model` (external 3D model expected; a fallback is running), `imported` (external file in place and wired), `stale` (made for an older style version), `deprecated` (kept only until references are removed).

Useful optional fields by array:

- `sprites`: `size` `[w, h]`, `frames` (object of animation name to frame count), `pivot` (`"bottom-center"`, `"center"`, or `[x, y]` in pixels), `filter` (`"nearest"` or `"linear"`), `prompt` (the external prompt used, if any), `source` (`"procedural"`, `"midjourney"`, `"flux"`, `"hand-drawn"`...)
- `models3d`: `targetHeightM`, `triBudget`, `pivot`, `fallback` (path of the procedural stand-in), `prompt`, `source`
- `uiScreens`: `route` or `scene`, `hotkey`, `states` (list)
- `shaders` and `vfx`: `target` (what it is attached to), `params` (object of name to default), `quality` (`"low"`, `"high"`, or `"all"`)

`requests` entries: `{ "from": "game-ui-implementer", "to": "game-art-director", "what": "need a disabled-state colour with 3:1 against bgElevated", "status": "open" }`. The owner sets `status` to `done` when handled.

## Handoff in chat

Each role ends its reply with the short output contract given in its SKILL.md: files changed, where to see it in the running game, and the two to four knobs worth tweaking. Long rationale goes into files or nowhere, not into chat.

## Language

Answer the user in the language they write in. File contents meant for the repository (code, comments, the art bible, the manifest) are in English unless the project already uses another language. External generator prompts are always in English, because the generators are tuned on English.

## What always goes back to the user

- Spending money or credits on an external generator (Midjourney, FLUX, Meshy, Tripo and similar) or signing up for one.
- Choosing a licence-sensitive source: fonts, asset packs, models found online. Record the licence in the manifest entry's `license` field.
- Anything that removes or replaces the user's own art.
- Shipping AI-generated content in a commercial release. Platforms ask for disclosure (Steam's content survey asks about AI-generated content that players see), and the user decides what to declare.
