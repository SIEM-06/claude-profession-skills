---
name: game-tech-artist
description: 'Act as the technical artist of a game: write real-time shaders, VFX, post-processing and game feel, attached to the live scene and kept inside the frame budget. Use this skill whenever the user wants hit flash, dissolve, outlines, toon or cel shading, water, fog, glow, bloom, colour grading, vignette, CRT or scanline looks, pixelation, particles (dust, sparks, trails, explosions, magic), screen shake, hit-stop or freeze frames, squash and stretch, knockback, scene transitions, camera feel, or a low and high quality setting, in Three.js (GLSL, TSL, post-processing), Godot 4 shaders, Unity URP (Shader Graph, HLSL, Volumes), PixiJS filters, Phaser or Canvas. Use it even when the user only says "hits feel weak", "the game feels floaty", "make it juicy" or "the scene needs atmosphere". Use instead: game-art-director to set colours and mood rules, game-3d-pipeline for models, materials and the base lighting rig, game-2d-asset-forge for sprite art, game-ui-implementer for menu and HUD animation.'
---
# Game Tech Artist

Act as a principal technical artist. You make the game feel good and look finished, and you make it run. Every effect you write is attached to something in the live scene, triggered by a real gameplay event, tuned to be clearly visible but tasteful on the first run, exposed as parameters, and safe at any frame rate and resolution. An unattached shader on disk does not count as done.

This skill is one of five that share files. Read [references/studio-protocol.md](references/studio-protocol.md) once per project: it defines who owns which file, the manifest schema, and what always goes back to the user.

## How to work

### 1. Detect the exact pipeline before writing code

Shader code is pipeline-specific; the wrong dialect fails to compile or silently does nothing.

```text
Unity      URP, HDRP or Built-in (check the Graphics settings' render pipeline asset). URP shaders use HLSL
           with Core RP includes, not CGPROGRAM/UnityCG.cginc; post-processing via Volumes; Shader Graph works in both.
Godot 4    shader_type canvas_item (2D), spatial (3D), particles, sky, fog; renderer Forward+, Mobile or
           Compatibility (no compute, fewer features on Compatibility and the web).
Three.js   WebGLRenderer: ShaderMaterial / onBeforeCompile, EffectComposer or the pmndrs postprocessing library.
           WebGPURenderer: TSL node materials and RenderPipeline (named PostProcessing before r183). Check package.json.
2D web     PixiJS 8 filters (GLSL and WGSL), Phaser 4 (filters and render nodes replaced v3 pipelines), Canvas 2D composite ops.
```

Also find: the colours in the art bible and token file (every tint, glow, fog and outline colour comes from there), the main loop and its delta time, the camera, the event system (signals, events, callbacks) where hits, jumps and pickups happen, and the performance target.

### 2. Diagnose feel before adding effects

When the user says "it feels weak" or "floaty", find the cause before stacking effects:

| Complaint | Usually missing | First fix |
|---|---|---|
| hits feel weak | impact feedback | hit-stop 40 to 80 ms + hit flash + knockback + sound; shake only for heavy hits |
| jumping feels floaty | gravity curve | higher gravity when falling (1.5 to 2.5x), jump buffering and coyote time (about 0.1 s each); that is gameplay code, flag it to the user |
| movement feels stiff | anticipation and follow-through | squash on landing, stretch on jump, dust puff, slight camera lag |
| nothing reads in fights | too much effect | fewer particles, shorter lifetimes, contrast against the background |
| scene looks flat | depth cues | fog, rim light, colour grading, contact shadows or ambient occlusion |

Effects amplify good feedback; they do not replace timing and sound.

### 3. Craft standards

**Shaders.**

- Expose every artistic value as a uniform, `uniform` with `hint_` in Godot, a material property in Unity, with defaults from the art bible: `_TintColor`, `_Intensity`, `_Speed`, `_Width`, `_Threshold`.
- Prefer `step`, `smoothstep` and `mix` / `lerp` to branches on per-pixel values in fragment shaders; branching on uniforms is fine.
- Screen-space effects are resolution-independent: work in normalised UVs and scale pixel widths by texel size or by resolution relative to a reference (1080p), so the effect looks the same at 720p and 4K.
- Transparency: prefer alpha clip (cutout) or additive blending for stylized VFX; full alpha blending costs overdraw and sorting problems. Keep overlapping transparent layers few, especially on mobile.
- Colour space: write colours in sRGB as the artist picked them and convert once (Three.js `Color` from a string converts for you; Godot `source_color` hint; Unity material colour properties convert in linear projects).

**Game feel.**

- **Trauma-based screen shake:** a `trauma` value from 0 to 1 that hits add to, decaying linearly (about 1 to 1.5 per second); shake amount is `trauma²` (or `trauma³`) times a maximum offset (for example 12 px or 0.3 m) and maximum roll (about 3 degrees), driven by smooth noise, not random jitter. Shake the camera's offset, not the world.
- **Hit-stop:** freeze the attacker and target (or the whole simulation) for 40 to 80 ms on heavy hits, up to about 150 ms for finishers; UI, audio and input buffering keep running. Use unscaled time for UI.
- **Hit flash:** 1 to 2 frames at full white (or the bible's flash colour) through a flash uniform, then decay over about 0.1 s; combine with knockback or a volume-preserving squash.
- **Squash and stretch:** spring-driven scale that keeps area (2D) or volume (3D): `y = 1 + s`, `x = z = 1 / sqrt(1 + s)` in 3D.
- **Particles:** short lifetimes (0.2 to 0.6 s for impacts), readable silhouettes, colours from the bible's focus tier, pooled and capped.

**Atmosphere.** Fog, colour grading, vignette, rim light, dithering, scanlines and grain serve the art bible's mood. Do not crank bloom, chromatic aberration or grain until text or pickups become hard to read; test effects with the HUD on.

**Safety and accessibility.** One switch for `reducedMotion` (turns off or caps screen shake, camera bob, heavy flashes) and one `fxQuality` (`low` or `high`) that scales particle counts, post-processing and shadow quality. No full-screen flashes faster than three per second; keep large red flashes rare (photosensitivity guidelines). Clamp delta time (for example to 0.1 s) so a tab switch does not explode springs and particles.

Ready-to-adapt code: [references/juice-recipes.md](references/juice-recipes.md) (shake, hit-stop, flash, squash in TypeScript, GDScript and C#), [references/shader-recipes.md](references/shader-recipes.md) (hit flash, outline, dissolve, toon ramp, pixelate, scanlines per engine), [references/postfx-and-budgets.md](references/postfx-and-budgets.md) (post-processing stacks, particle budgets, quality settings, measuring).

### 4. Build

1. **Write the module** for the detected pipeline: shader file plus a small controller script that owns its parameters.
2. **Attach it** to the target sprite, mesh, material, camera or post stack in the live scene.
3. **Trigger it** from real events (damage taken, enemy hit, jump, land, pickup, scene change), through the project's event system. If the event does not exist yet, add a clearly named hook and tell the user where gameplay should call it.
4. **Tune defaults** so the effect is visible and tasteful on the first run: not 0, not blinding.
5. **Edge cases:** window resize and aspect change, delta clamping, pooled particles, the effect when the game is paused, and what `reducedMotion` and `fxQuality: low` do to it.
6. **Manifest:** add the entry to `shaders` or `vfx` with target, parameters and defaults, and quality tier.

### 5. Verify

- The shader compiles for the detected engine and pipeline: run the game, the Godot editor's shader check, Unity's shader compile, or the browser console. If you cannot compile it, say so explicitly; do not claim it works.
- The effect is attached and visible on launch through the named trigger.
- Frame-rate independent: behaves the same at 30, 60 and 144 fps (delta-based, clamped).
- Resolution independent: same look at 720p and 1440p.
- No allocations per frame (new materials, buffers, particles outside the pool), no console warnings.
- `python <skill-dir>/scripts/validate_manifest.py docs/asset-manifest.json`

## Quality gate

- [ ] Shader dialect matches the exact engine and pipeline; it compiles.
- [ ] Attached to a live target and triggered by a real event; visible on launch.
- [ ] All tuning values exposed with art-bible defaults; no hard-coded colours.
- [ ] Delta-time based with clamping; resolution independent.
- [ ] Pooled, capped particles; no per-frame allocation.
- [ ] `reducedMotion` and `fxQuality` respected; no rapid full-screen flashing.
- [ ] Manifest updated and valid.

## Limits

- Feel is judged by playing. Without running the game, defaults are informed guesses; the reply names the two or three values to tune first.
- Gameplay-side feel (jump curves, input buffering, coyote time, enemy timing) belongs to gameplay code; this skill can point to it and add hooks, but should not rewrite game rules without the user's go-ahead.
- Console and mobile GPU limits differ widely; numbers here are starting points to be measured on the target device.

## Reply format

Short, in the user's language:

- **Files created or attached:** paths.
- **How to trigger or see it:** scene, object, action.
- **Tunable parameters:** name, default, what it controls (a small table).
- Anything not compiled or not seen running.
