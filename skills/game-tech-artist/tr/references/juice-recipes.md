# Oyun hissi tarifleri

Üç dilde trauma shake, hit-stop, hit flash ve squash and stretch. Davranış her yerde aynı; motorun sürümünü seç ve gerçek olaylara bağla.

Varsayılanlar başlangıç noktasıdır. Oynayarak ayarla: her seferinde tek bir değeri değiştir.

## Trauma tabanlı screen shake

Neden trauma: `trauma²` ile orantılı sarsıntı, küçük vuruşları ince, büyük vuruşları dramatik kılar ve üst üste binen vuruşlar asla tavanı aşmaz. Rastgele titreme yerine yumuşak gürültü, bir hata gibi değil kamera hareketi gibi okunur.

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

Kaydırmayı kameranın temel konumuna değil, kamera düzeneğinin (rig) bir alt nesnesine uygula; böylece oynanışa ait kamera mantığı etkilenmez:

```ts
// Three.js: cameraRig follows the player; camera is its child
const o = shake.update(dt);
camera.position.set(o.x * 0.02, o.y * 0.02, 0);         // maxOffset in px scaled to metres, or set maxOffset in metres
camera.rotation.z = THREE.MathUtils.degToRad(o.rollDeg);
// Phaser: this.cameras.main.setScroll(baseX + o.x, baseY + o.y); setRotation(o.rollDeg * Math.PI / 180)
// Pixi:   world.position.set(baseX + o.x, baseY + o.y); world.rotation = o.rollDeg * Math.PI / 180
```

Piksel sanat oyunlarında kaydırmayı tam temel piksellere yuvarla ve roll'u kapatmayı düşün (döndürme ızgarayı bozar).

### GDScript (Godot 4, Camera2D veya Camera3D)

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

Camera2D döndürmesi için kamerada `ignore_rotation = false` gerekir. Herhangi bir yerden tetiklemek için: `get_tree().call_group("screen_shake", "add", 0.4)`.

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

Cinemachine 3 kullanıyorsan aynı trauma fikriyle sürülen Impulse sistemini (`CinemachineImpulseSource.GenerateImpulse`) tercih et; böylece sarsıntı kamera geçişleriyle uyumlu çalışır.

## Hit-stop (donma kareleri)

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

Global zaman ölçeği en basit yoldur; aynı anda çok sayıda dövüş varsa bunun yerine yalnızca saldıranı ve hedefi (kendi animasyon hızlarını ve hızlarını) dondur.

## Hit flash

Mantık (ortak): vuruşta `flash = 1` ata; her karede `flash = max(0, flash - dt / 0.1)`; shader, sprite rengini `flash` oranında flash rengine doğru karıştırır. Motor başına shader kodu [shader-recipes.md](shader-recipes.md) dosyasında. Özel shader olmadan:

- Phaser 4: `sprite.setTintFill(0xffffff)`, ardından 60 ila 80 ms sonra `clearTint()` (basit, ama yumuşak bir sönme değil).
- PixiJS 8: birkaç kare boyunca parlaklığı artırılmış bir `ColorMatrixFilter` ya da küçük bir özel filtre.
- Godot: HDR 2D olmadan sprite'larda `modulate` beyazın üstüne çıkamaz; canvas_item shader tarifini kullan.
- Unity: sprite'ın materyalinde `_FlashAmount` değerini ayarlayan bir material property block (materyal kopyaları oluşturmayı önler).

## Squash and stretch yayı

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

İniş squash'ının sprite'ı yerden kaldırmaması için ölçeklemeyi ayaklardaki pivot etrafında yap.

## Okunaklı parçacıklar

| Efekt | Sayı | Ömür | Notlar |
|---|---|---|---|
| Ayak sesi tozu | 3 ila 6 | 0.3 ila 0.5 s | düşük opaklık, zemin rengi, geriye doğru süzülme |
| İniş bulutu | 6 ila 12 | 0.3 ila 0.5 s | yanlara yayılır, küçülüp kaybolur |
| Vuruş kıvılcımları | 6 ila 15 | 0.15 ila 0.35 s | additive, odak rengi, hız yönünde uzatılmış |
| Toplama pırıltısı | 5 ila 10 | 0.4 ila 0.8 s | yükselen, `accentPrimary`, artı bir halka |
| Patlama | çekirdek flaş + 20 ila 40 enkaz + duman | 0.1 s flaş, 0.5 ila 1.5 s duman | farklı hızlarda katmanlar |
| İz (trail) | şerit (ribbon) veya 10 ila 20 sprite | 0.1 ila 0.3 s | yaşa göre solma |

Motorun parçacık sistemini kullan (Godot'da `GPUParticles2D/3D` veya Compatibility'de `CPUParticles`, Unity VFX Graph veya Particle System, Three.js `Points` ya da instanced quad'lar, Phaser particle emitter'ları, Pixi `ParticleContainer`). Tek seferlik efektler için emitter'ları havuzla; `fxQuality: low` modunda toplam canlı parçacık sayısına üst sınır koy.
