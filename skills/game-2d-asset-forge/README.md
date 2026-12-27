# Game 2D Asset Forge (Claude Skill)

A Claude skill that makes Claude produce game-ready 2D art in two modes: drawn in code and live in the game on the next run (pixel buffers, Canvas, SVG), or prepared for Midjourney, FLUX, Imagen or ComfyUI with locked English prompts plus the loader, slicing, pivot and animation code, with a procedural stand-in until the PNG arrives.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice and engine documentation, starting from drafts made with Google Gemini. No professional game artist has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Pixel art | One density, nearest filtering, integer scaling, hue-shifted ramps, sel-out, clean curves |
| Animation | Frame counts and holds per action, pivots and baselines, secondary motion |
| Procedural | ASCII pixel art to PNG or runtime textures (TypeScript, Godot), SVG icons, springs |
| External generators | Prompt structure, Midjourney V9, FLUX.2, Google models, ComfyUI, cleanup, specs for human artists |
| Wiring | Fallback loaders for Phaser 4, PixiJS 8, Godot 4, Unity 2D; atlases; manifest entries |

## Part of the game art studio

This is one of five skills that work as a small game art studio. Each works alone. Together they share three files in the game's repository (`docs/art-bible.md`, a theme token file, `docs/asset-manifest.json`) and one protocol, `references/studio-protocol.md`, that says who owns which file and what always goes back to you. Run the art director first; the others read its files. The others: [Game Art Director](../game-art-director/), [Game UI Implementer](../game-ui-implementer/), [Game 3D Pipeline](../game-3d-pipeline/), [Game Tech Artist](../game-tech-artist/).

## Files

```text
SKILL.md                                 The skill: modes, craft standards, prompt rules, wiring, verification, quality gate
references/pixel-and-2d-craft.md         Ramps, mixels, lines, readability, animation principles, sheets, isometric
references/procedural-2d-recipes.md      ASCII sprites, runtime textures, SVG icons, procedural characters, tiles
references/external-image-prompts.md     Generator notes (checked December 2026), cleanup, rights and disclosure
references/atlas-and-animation.md        Fallback loaders per engine, atlases, manifest example
references/studio-protocol.md            Shared by all five studio skills
scripts/ascii_to_png.py                  ASCII pixel art to PNG frames and sprite strips (standard library only)
scripts/validate_manifest.py             Manifest validator
tr/                                      Complete Turkish version
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/game-2d-asset-forge/` (or `.claude/skills/` inside one game's repository). For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/oyun-2d-varlik-atolyesi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md`, `references/` and `scripts/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "The player is just a rectangle. Give it a proper sprite with idle and walk."
- "Make 6 inventory icons in our pixel style."
- "Write Midjourney prompts for the three enemies and wire the PNGs in."

## Status

Version 0.1, December 2026. `ascii_to_png.py` was run and its output inspected. The TypeScript recipes (including the Phaser 4 and PixiJS 8 loaders) type-checked. The Godot recipes ran in Godot 4.7.2, with the PNG missing and present. Unity code was not compiled, and no prompts were run through a generator. It has not been tested against a formal evaluation set or reviewed by game artists. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
