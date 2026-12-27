# Game Tech Artist (Claude Skill)

A Claude skill that makes Claude the technical artist of the game: shaders, VFX, post-processing and game feel (trauma screen shake, hit-stop, hit flash, squash and stretch) written for the exact engine and render pipeline, attached to the live scene, triggered by real events, and kept inside the frame budget with low-quality and reduced-motion switches.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice and engine documentation, starting from drafts made with Google Gemini. No professional game artist has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Diagnosis | What usually causes 'weak hits', 'floaty jumps', 'flat scenes' before adding effects |
| Game feel | Trauma shake, hit-stop, hit flash, squash and stretch, particles that read; TypeScript, GDScript, C# |
| Shaders | Hit flash, dissolve, outlines, toon ramp, scanlines for Godot, PixiJS, Unity URP and Three.js |
| Post-processing | Stacks per engine, colour grading, quality and accessibility switches, budgets and measuring |

## Part of the game art studio

This is one of five skills that work as a small game art studio. Each works alone. Together they share three files in the game's repository (`docs/art-bible.md`, a theme token file, `docs/asset-manifest.json`) and one protocol, `references/studio-protocol.md`, that says who owns which file and what always goes back to you. Run the art director first; the others read its files. The others: [Game Art Director](../game-art-director/), [Game UI Implementer](../game-ui-implementer/), [Game 2D Asset Forge](../game-2d-asset-forge/), [Game 3D Pipeline](../game-3d-pipeline/).

## Files

```text
SKILL.md                                 The skill: pipeline detection, diagnosis, standards, build steps, verification, quality gate
references/juice-recipes.md              Shake, hit-stop, flash, squash, particles
references/shader-recipes.md             Shaders per engine
references/postfx-and-budgets.md         Post-processing, quality settings, budgets, frame-rate independence
references/studio-protocol.md            Shared by all five studio skills
scripts/validate_manifest.py             Manifest validator
tr/                                      Complete Turkish version
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/game-tech-artist/` (or `.claude/skills/` inside one game's repository). For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/oyun-teknik-sanatcisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md`, `references/` and `scripts/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Hits feel weak. Make combat juicy."
- "Add a dissolve when enemies die."
- "The scene needs atmosphere: fog and a subtle colour grade, with a low-quality option."

## Status

Version 0.1, December 2026. The TypeScript recipes type-checked, and shake, spring and timing behaviour was run (same decay at 30 and 144 fps). All Godot shaders compiled and the GDScript ran in Godot 4.7.2. The Unity HLSL and C#, the PixiJS filter at runtime, and the Three.js shader patch at runtime were not run. It has not been tested against a formal evaluation set or reviewed by game artists. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
