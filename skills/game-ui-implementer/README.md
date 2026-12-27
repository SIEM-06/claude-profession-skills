# Game UI Implementer (Claude Skill)

A Claude skill that makes Claude build game interfaces straight into the running game: HUDs, menus, inventories, dialogue, tooltips, styled only from the project's tokens, with every control state, keyboard and gamepad navigation, safe areas, scaling and translation-ready text, wired to real game state.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice and engine documentation, starting from drafts made with Google Gemini. No professional game artist has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Kinds of UI | Combat and ambient HUD, menus and settings, inventory and shops, dialogue, diegetic screens |
| Craft | Glanceability, tabular numbers, complete state matrix, focus rules, catch-up bars, UI motion |
| Engines | DOM and CSS, Canvas, Phaser, PixiJS, Godot Control and Theme, Unity UI Toolkit and uGUI |
| Accessibility | UI scale, subtitles, remapping, reduced motion, colour-independent cues, safe areas, Turkish casing |

## Part of the game art studio

This is one of five skills that work as a small game art studio. Each works alone. Together they share three files in the game's repository (`docs/art-bible.md`, a theme token file, `docs/asset-manifest.json`) and one protocol, `references/studio-protocol.md`, that says who owns which file and what always goes back to you. Run the art director first; the others read its files. The others: [Game Art Director](../game-art-director/), [Game 2D Asset Forge](../game-2d-asset-forge/), [Game 3D Pipeline](../game-3d-pipeline/), [Game Tech Artist](../game-tech-artist/).

## Files

```text
SKILL.md                                 The skill: what to read, kinds of UI, standards, build steps, verification, quality gate
references/ui-recipes.md                 Catch-up resource bar and full-state button for web, Godot and Unity; damage numbers
references/accessibility-and-input.md    Default accessibility settings, input architecture, focus rules, safe areas, translation
references/studio-protocol.md            Shared by all five studio skills
scripts/validate_manifest.py             Manifest validator
tr/                                      Complete Turkish version
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/game-ui-implementer/` (or `.claude/skills/` inside one game's repository). For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/oyun-arayuz-gelistiricisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md`, `references/` and `scripts/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Add a health bar and ammo counter to the HUD."
- "Make the pause menu work with a gamepad."
- "The inventory looks like a website. Make it feel like part of the game."

## Status

Version 0.1, December 2026. The TypeScript resource bar type-checked and its behaviour was run (damage and heal catch-up). The GDScript resource bar ran in Godot 4.7.2. The CSS, USS and C# recipes were not run. It has not been tested against a formal evaluation set or reviewed by game artists. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
