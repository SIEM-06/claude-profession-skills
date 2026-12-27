# Game Art Director (Claude Skill)

A Claude skill that makes Claude work like a game art director: it inspects the project, locks measurable visual rules (value hierarchy, one light, one projection, pixel grid, typography, forbidden patterns) and writes them as files the rest of the work reads: `docs/art-bible.md`, a theme token file the game imports, `docs/asset-manifest.json`, and a `STYLE_TOKEN_BLOCK` for external generators.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice and engine documentation, starting from drafts made with Google Gemini. No professional game artist has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Visual rules | Pillars, 60-30-10 value tiers, grayscale test, colour-blind safety, light and shadow colour, projection and scale |
| Pixel art scale | Base resolutions that scale by whole numbers, grid sizes, filtering |
| Code | Theme token files for TypeScript and CSS, Godot 4 (with a Theme builder), Unity C#; wired into the game |
| Checks | `check_art_tokens.py`: HEX parity between bible and code, WCAG text and non-text contrast, value ladder |
| Presets | Six checked starting palettes: cozy pixel, gothic horror, low-poly 3D, isometric, terminal UI, neon arcade |

## Part of the game art studio

This is one of five skills that work as a small game art studio. Each works alone. Together they share three files in the game's repository (`docs/art-bible.md`, a theme token file, `docs/asset-manifest.json`) and one protocol, `references/studio-protocol.md`, that says who owns which file and what always goes back to you. Run the art director first; the others read its files. The others: [Game UI Implementer](../game-ui-implementer/), [Game 2D Asset Forge](../game-2d-asset-forge/), [Game 3D Pipeline](../game-3d-pipeline/), [Game Tech Artist](../game-tech-artist/).

## Files

```text
SKILL.md                                 The skill: what to inspect, what to ask, the laws, the three files, verification, quality gate
references/art-bible-template.md         Fill-in art bible, with how to write pillars and colour rules
references/theme-token-templates.md      Token files for web, Godot, Unity and other engines
references/style-presets.md              Six contrast-checked starting points with STYLE_TOKEN_BLOCKs
references/studio-protocol.md            Shared by all five studio skills: file ownership, manifest schema, handoffs
scripts/check_art_tokens.py              Parity and contrast checker (standard library only)
scripts/validate_manifest.py             Manifest validator (standard library only)
tr/                                      Complete Turkish version
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/game-art-director/` (or `.claude/skills/` inside one game's repository). For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/oyun-sanat-yonetmeni/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md`, `references/` and `scripts/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Start a new game: cozy farming sim, pixel art, Godot 4."
- "The colours are a mess and the player gets lost in the background. Fix the palette."
- "Give me a style block I can paste into Midjourney and Meshy so everything matches."

## Status

Version 0.1, December 2026. The two scripts were run against good and deliberately broken files. The token templates were checked for parity with the checker; the GDScript template ran in Godot 4.7.2 and the TypeScript template type-checked with TypeScript 5.9. The C# and Love2D templates were not compiled. It has not been tested against a formal evaluation set or reviewed by game artists. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
