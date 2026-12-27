# Post-processing, quality settings and budgets

## Post-processing stack per engine

Order matters. A typical stack, in order: (scene) → ambient occlusion → bloom → depth of field (rarely in gameplay) → tone mapping → colour grading / LUT → vignette → film grain or scanlines → anti-aliasing (FXAA/SMAA, if not MSAA) → UI drawn on top, untouched.

### Three.js

- **WebGLRenderer:** `EffectComposer` from `three/addons/postprocessing/` (`RenderPass`, `UnrealBloomPass`, `OutputPass` last for tone mapping and colour space), or the pmndrs `postprocessing` library, which merges effects into fewer passes and is usually faster. With a composer, set tone mapping in the output pass, not twice.
- **WebGPURenderer:** node-based `RenderPipeline` (renamed from `PostProcessing` in r183) with TSL effects such as `bloom()` from `three/addons/tsl/display/`; check the installed version's examples for exact imports.
- Selective bloom: put focus-tier emissive objects above a luminance threshold (emissive intensity over 1 with tone mapping) instead of a separate render, which is the cheapest way.

### Godot 4

- `WorldEnvironment` > `Environment`: tone map, glow (bloom; set HDR threshold so only emissive and bright things glow), SSAO, SSIL, SDFGI (Forward+), fog and volumetric fog (Forward+), adjustments (brightness, contrast, saturation, colour correction LUT).
- `CameraAttributes`: exposure, depth of field.
- Custom full-screen effects: a `ColorRect` covering the screen on a `CanvasLayer` with a `canvas_item` shader using `hint_screen_texture` (2D or a cheap 3D overlay), or a `CompositorEffect` for 3D in Forward+ and Mobile.
- Compatibility renderer: a reduced set (no SSAO, SSIL, SDFGI, volumetric fog); check before promising.

### Unity URP

- A Global Volume with a Volume Profile: Tonemapping (ACES or Neutral), Color Adjustments, Bloom, Vignette, Film Grain, Depth of Field, Lift Gamma Gain, Color Lookup.
- Post-processing must be enabled on the camera and in the URP Renderer.
- Custom full-screen effects in Unity 6: Full Screen Pass Renderer Feature with a Fullscreen Shader Graph, or a ScriptableRenderPass using the Render Graph API (Unity 6 made Render Graph the URP default; old `Execute`-based passes run only in compatibility mode).
- Local Volumes (with colliders) for area moods: a cave colder and darker, a shrine warmer.

### 2D web

- PixiJS 8: filters on the stage or a container (`BlurFilter`, `ColorMatrixFilter`, `DisplacementFilter`, community `pixi-filters` such as CRT, bloom, glow). Each filter renders an offscreen pass; combine where possible.
- Phaser 4: camera filters for full-screen effects and per-object filters (Phaser 4 replaced v3's post pipelines with filters).
- Canvas 2D: `globalCompositeOperation` ("lighter" for additive glows, "multiply" for shadows) and a pre-rendered vignette image instead of per-frame gradients.

## Colour grading in service of the bible

- Grade toward the bible's mood, then check text and pickups still meet contrast.
- Lift shadows toward the shadow tint instead of crushing them to black.
- Saturation up only on the focus tier, not globally.
- Make the grade a parameter (`grade_amount`), so it can be set to 0 to see the ungraded image.

## Quality settings

Give every effect a place in one quality switch:

| Setting | `fxQuality: low` | `fxQuality: high` |
|---|---|---|
| Particle count multiplier | 0.4 | 1.0 |
| Max live particles | 300 | 2000 |
| Bloom | off or half resolution | on |
| SSAO / SSIL | off | on |
| Shadows | 1024 map, 1 cascade | 2048 to 4096, 2 to 4 cascades |
| Outline post pass | off (inverted hull on heroes only) | on |
| Render scale | 0.75 with upscaling | 1.0 |

And one accessibility switch:

| `reducedMotion: true` | |
|---|---|
| Screen shake | capped at 25% or off |
| Camera bob and sway | off |
| Hit-stop | kept (it is a pause, not motion) |
| Full-screen flashes | replaced by a border pulse |
| Motion blur, chromatic aberration | off |

Store both in the settings file; read them at effect creation and when they change (signal or event), not every frame.

## Budgets (starting points; measure on the target device)

| Item | Desktop 60 fps | Mobile and web 60 fps |
|---|---|---|
| Frame time total | 16.6 ms | 16.6 ms (aim for 12 ms to avoid thermal throttling) |
| Post-processing share | about 2 to 3 ms | under 1.5 ms |
| Full-screen passes | 4 to 8 | 1 to 3 |
| Live particles | 2000 to 10000 GPU | 200 to 800 |
| Transparent overdraw | avoid layers of large transparent quads | keep large transparent effects rare |

Measure, do not guess:

- **Web:** browser performance panel; `renderer.info` (Three.js); Spector.js frame capture; test on a mid-range phone, not only a desktop GPU.
- **Godot:** Debugger > Profiler and Visual Profiler (GPU time per pass), Monitors.
- **Unity:** Profiler (GPU module), Frame Debugger, Rendering Debugger.

## Frame-rate and resolution independence checklist

- Every time-based value uses delta time; springs and decays clamp delta (0.1 s or 1/30 s).
- Particle emission by time (per second), not per frame.
- Screen-space widths in normalised units or scaled by `resolution.y / 1080`.
- UI and hit-stop: UI uses unscaled time.
- Test: cap the game at 30 fps and at 144 fps (or run with a slowed and sped clock) and compare.
