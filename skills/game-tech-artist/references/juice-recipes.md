# Game feel recipes

Trauma shake, hit-stop, hit flash and squash-and-stretch in three languages. Same behaviour everywhere; pick the engine's version and wire it to real events.

Defaults are starting points. Tune by playing: change one value at a time.

## Trauma screen shake

Why trauma: shake proportional to `trauma²` makes small hits subtle and big hits dramatic, and stacking hits never exceeds the cap. Smooth noise instead of random jitter reads as camera motion instead of a glitch.

### TypeScript (Three.js, Phaser, Pixi, Canvas)

```ts
// src/fx/screenShake.ts
export interface ShakeSettings {
  maxOffset: number;   // px for 2D, metres for 3D
  maxRollDeg: number;
  decayPerSec: number;
  frequency: number;   // noise speed in Hz
  exponent: number;    // 2 = trauma squared
}

export const defaultShake: ShakeSettings = { maxOffset: 12, maxRollDeg: 3, decayPerSec: 1.2, frequency: 18, exponent: 2 };

// Cheap smooth 1D value noise in -1..1 (no dependency)
function hash(n: number): number {
  const s = Math.sin(n * 127.1) * 43758.5453;
  return (s - Math.floor(s)) * 2 - 1;
}
function noise1(x: number): number {
  const i = Math.floor(x);
  const f = x - i;
  const u = f * f * (3 - 2 * f);
  return hash(i) * (1 - u) + hash(i + 1) * u;
}

export class ScreenShake {
  trauma = 0;
  private t = 0;
  reducedMotion = false;
  constructor(public s: ShakeSettings = defaultShake) {}

  add(amount: number): void {
    this.trauma = Math.min(1, this.trauma + amount); // light hit 0.2, heavy 0.5, explosion 0.8
  }

  /** Returns the offset to apply to the camera this frame. Call once per frame with real (unscaled) dt. */
  update(dt: number): { x: number; y: number; rollDeg: number } {
    dt = Math.min(dt, 0.1);
    this.t += dt;
    this.trauma = Math.max(0, this.trauma - this.s.decayPerSec * dt);
    const cap = this.reducedMotion ? 0.25 : 1;
    const k = Math.pow(this.trauma, this.s.exponent) * cap;
    const f = this.t * this.s.frequency;
    return {
      x: this.s.maxOffset * k * noise1(f),
      y: this.s.maxOffset * k * noise1(f + 100),
      rollDeg: this.s.maxRollDeg * k * noise1(f + 200),
    };
  }
}
```

Apply the offset to a camera rig child, not to the camera's base position, so gameplay camera logic is unaffected:

```ts
// Three.js: cameraRig follows the player; camera is its child
const o = shake.update(dt);
camera.position.set(o.x * 0.02, o.y * 0.02, 0);         // maxOffset in px scaled to metres, or set maxOffset in metres
camera.rotation.z = THREE.MathUtils.degToRad(o.rollDeg);
// Phaser: this.cameras.main.setScroll(baseX + o.x, baseY + o.y); setRotation(o.rollDeg * Math.PI / 180)
// Pixi:   world.position.set(baseX + o.x, baseY + o.y); world.rotation = o.rollDeg * Math.PI / 180
```

For pixel-art games, round the offset to whole base pixels and consider turning roll off (rotation breaks the grid).

### GDScript (Godot 4, Camera2D or Camera3D)

```gdscript
# res://fx/screen_shake.gd: add as a child of the Camera2D; call ScreenShake.add() via a group or signal
class_name ScreenShake
extends Node

@export var max_offset := 12.0          # pixels (2D) or metres (3D)
@export var max_roll_deg := 3.0
@export var decay_per_sec := 1.2
@export var frequency := 18.0
@export var exponent := 2.0
@export var reduced_motion := false

var trauma := 0.0
var _t := 0.0
var _noise := FastNoiseLite.new()


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS   # keep decaying during hit-stop and pause
	_noise.noise_type = FastNoiseLite.TYPE_SIMPLEX_SMOOTH
	_noise.frequency = 1.0
	add_to_group("screen_shake")


func add(amount: float) -> void:
	trauma = minf(1.0, trauma + amount)


func _process(delta: float) -> void:
	delta = minf(delta, 0.1)
	_t += delta
	trauma = maxf(0.0, trauma - decay_per_sec * delta)
	var cap := 0.25 if reduced_motion else 1.0
	var k := pow(trauma, exponent) * cap
	var f := _t * frequency
	var cam := get_parent()
	if cam is Camera2D:
		cam.offset = Vector2(_noise.get_noise_1d(f), _noise.get_noise_1d(f + 100.0)) * max_offset * k
		cam.rotation = deg_to_rad(max_roll_deg * k * _noise.get_noise_1d(f + 200.0))
	elif cam is Camera3D:
		cam.h_offset = _noise.get_noise_1d(f) * max_offset * k
		cam.v_offset = _noise.get_noise_1d(f + 100.0) * max_offset * k
```

Camera2D rotation needs `ignore_rotation = false` on the camera. Triggering from anywhere: `get_tree().call_group("screen_shake", "add", 0.4)`.

### C# (Unity)

```csharp
// Assets/Scripts/FX/ScreenShake.cs: on a child of the camera rig (the camera itself or an empty parent of it)
using UnityEngine;

public class ScreenShake : MonoBehaviour
{
    public float maxOffset = 0.3f, maxRollDeg = 3f, decayPerSec = 1.2f, frequency = 18f, exponent = 2f;
    public bool reducedMotion;
    public float Trauma { get; private set; }
    float t;

    public void Add(float amount) => Trauma = Mathf.Min(1f, Trauma + amount);

    void LateUpdate()
    {
        float dt = Mathf.Min(Time.unscaledDeltaTime, 0.1f);   // unscaled: keeps decaying during hit-stop
        t += dt;
        Trauma = Mathf.Max(0f, Trauma - decayPerSec * dt);
        float k = Mathf.Pow(Trauma, exponent) * (reducedMotion ? 0.25f : 1f);
        float f = t * frequency;
        float nx = Mathf.PerlinNoise(f, 0f) * 2f - 1f;
        float ny = Mathf.PerlinNoise(0f, f + 100f) * 2f - 1f;
        float nr = Mathf.PerlinNoise(f + 200f, f + 200f) * 2f - 1f;
        transform.localPosition = new Vector3(nx, ny, 0f) * maxOffset * k;
        transform.localRotation = Quaternion.Euler(0f, 0f, maxRollDeg * k * nr);
    }
}
```

With Cinemachine 3, prefer its Impulse system (`CinemachineImpulseSource.GenerateImpulse`) driven by the same trauma idea, so shake cooperates with camera blends.

## Hit-stop (freeze frames)

```ts
// TypeScript: the game loop multiplies gameplay dt by timeScale; UI and audio use raw dt.
export class HitStop {
  private remaining = 0;
  trigger(ms: number): void { this.remaining = Math.max(this.remaining, ms / 1000); } // 40-80 ms typical
  /** Returns the time scale for gameplay this frame. */
  update(rawDt: number): number {
    if (this.remaining <= 0) return 1;
    this.remaining -= rawDt;
    return 0;
  }
}
// loop: const scale = hitStop.update(dt); world.update(dt * scale); ui.update(dt);
```

```gdscript
# Godot: a global (autoload) helper. Engine.time_scale affects everything that uses delta;
# nodes with PROCESS_MODE_ALWAYS still get delta scaled, so UI animations should use
# Time.get_ticks_msec() or create_tween().set_ignore_time_scale().
func hit_stop(ms: float) -> void:
	Engine.time_scale = 0.0
	await get_tree().create_timer(ms / 1000.0, true, false, true).timeout   # ignore_time_scale = true
	Engine.time_scale = 1.0
```

```csharp
// Unity: Time.timeScale = 0 pauses physics and scaled animation; UI should use unscaled time.
public IEnumerator HitStop(float ms)
{
    Time.timeScale = 0f;
    yield return new WaitForSecondsRealtime(ms / 1000f);
    Time.timeScale = 1f;
}
```

Global time scale is the simplest; for many simultaneous fights, freeze only the attacker and target (their own animation speed and velocity) instead.

## Hit flash

Logic (shared): on hit set `flash = 1`; each frame `flash = max(0, flash - dt / 0.1)`; the shader mixes the sprite colour toward the flash colour by `flash`. Shader code per engine is in [shader-recipes.md](shader-recipes.md). Without a custom shader:

- Phaser 4: `sprite.setTintFill(0xffffff)` then `clearTint()` after 60 to 80 ms (simple, but not a smooth fade).
- PixiJS 8: a `ColorMatrixFilter` with brightness up for a few frames, or a small custom filter.
- Godot: `modulate` cannot go above white for sprites without HDR 2D; use the canvas_item shader recipe.
- Unity: a material property block setting `_FlashAmount` on the sprite's material (avoids creating material copies).

## Squash and stretch spring

```ts
export class SquashSpring {
  s = 0; v = 0;
  constructor(public stiffness = 300, public damping = 18) {}
  kick(amount: number): void { this.v += amount; }     // land: -6, jump: +5
  update(dt: number): { sx: number; sy: number } {
    dt = Math.min(dt, 1 / 30);
    this.v += (-this.stiffness * this.s - this.damping * this.v) * dt;
    this.s += this.v * dt;
    const sy = 1 + this.s;
    return { sx: 1 / Math.max(0.2, sy), sy };  // area-preserving in 2D; use 1/sqrt(sy) for x and z in 3D
  }
}
```

Scale around the pivot at the feet so landing squash does not lift the sprite off the ground.

## Particles that read

| Effect | Count | Lifetime | Notes |
|---|---|---|---|
| Footstep dust | 3 to 6 | 0.3 to 0.5 s | low opacity, ground colour, drift back |
| Landing puff | 6 to 12 | 0.3 to 0.5 s | spread sideways, shrink to nothing |
| Hit sparks | 6 to 15 | 0.15 to 0.35 s | additive, focus colour, stretched along velocity |
| Pickup sparkle | 5 to 10 | 0.4 to 0.8 s | rising, `accentPrimary`, plus a ring |
| Explosion | core flash + 20 to 40 debris + smoke | 0.1 s flash, 0.5 to 1.5 s smoke | layers with different speeds |
| Trail | ribbon or 10 to 20 sprites | 0.1 to 0.3 s | fade by age |

Use the engine's particle system (Godot `GPUParticles2D/3D` or `CPUParticles` on Compatibility, Unity VFX Graph or Particle System, Three.js `Points` or instanced quads, Phaser particle emitters, Pixi `ParticleContainer`). Pool emitters for one-shot effects; cap total live particles in `fxQuality: low`.
