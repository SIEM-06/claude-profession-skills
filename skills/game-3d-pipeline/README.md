# Game 3D Pipeline (Claude Skill)

A Claude skill that makes Claude build 3D that renders in the live scene (stylized props, calibrated materials, a full lighting rig) and a pipeline that drops external GLB models from Meshy, Tripo, Rodin or Blender in at the right size, on the ground, facing forward, with a procedural stand-in until the file exists.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice and engine documentation, starting from drafts made with Google Gemini. No professional game artist has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Conventions | Up, forward, handedness and units for Three.js, Godot 4, Unity and glTF |
| Scale and pivots | 1 unit = 1 m, canonical heights, bottom-centre pivots |
| Materials and light | Roughness and metalness by material class, key, coloured fill and rim, shadow bias, tone mapping |
| External models | Text-to-3D and image-to-3D prompts, Meshy API parameters (checked December 2026), cleanup |
| Pipeline | Normalising loaders for Three.js, Godot and Unity, gltf-transform, performance budgets, instancing |

## Part of the game art studio

This is one of five skills that work as a small game art studio. Each works alone. Together they share three files in the game's repository (`docs/art-bible.md`, a theme token file, `docs/asset-manifest.json`) and one protocol, `references/studio-protocol.md`, that says who owns which file and what always goes back to you. Run the art director first; the others read its files. The others: [Game Art Director](../game-art-director/), [Game UI Implementer](../game-ui-implementer/), [Game 2D Asset Forge](../game-2d-asset-forge/), [Game Tech Artist](../game-tech-artist/).

## Files

```text
SKILL.md                                 The skill: conventions, scale, modelling, materials, lighting, external models, performance, quality gate
references/glb-pipeline.md               Normalise-and-fallback loaders per engine, common symptoms and fixes
references/text-to-3d.md                 Prompt rules, Meshy parameters, templates, post-generation checklist
references/materials-and-lighting.md     Lighting rigs and materials per engine, budgets, instancing
references/studio-protocol.md            Shared by all five studio skills
scripts/validate_manifest.py             Manifest validator
tr/                                      Complete Turkish version
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/game-3d-pipeline/` (or `.claude/skills/` inside one game's repository). For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/oyun-3d-hatti/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md`, `references/` and `scripts/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "My model comes in tiny and floating. Fix the import."
- "The scene looks flat. Light it properly."
- "Write a Meshy prompt for a stylized barrel and set up the loader."

## Status

Version 0.1, December 2026. The Three.js code type-checked against three r188 and the normaliser was run on a test model (scaled to 1.8 m, base at y = 0). The Godot loader ran in Godot 4.7.2 with the fallback. The Unity code was not compiled, no scene was rendered, and no Meshy request was sent. It has not been tested against a formal evaluation set or reviewed by game artists. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
