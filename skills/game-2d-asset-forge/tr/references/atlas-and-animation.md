# Atlaslar, yükleyiciler ve animasyon bağlantısı

Harici sanatı önceden bağla ki geriye kalan tek adım PNG'yi klasöre bırakmak olsun ve oyun o zamana kadar prosedürel bir yedekle çalışsın.

## Yedek (fallback) deseni (her motorda)

```text
1. Try to load assets/sprites/<entity>/<entity>_<anim>.png (or the atlas JSON).
2. If it loads: slice it, set pivot and filtering, build the animations.
3. If not: build the same animations from the procedural (Mode A) frames.
4. Log one line once: "<file> missing, using procedural fallback". Not an error, not per frame.
5. Both paths produce the same animation keys, so gameplay code never knows which is running.
```

## Phaser 4

```ts
// In preload(): queue the files; a missing file fires loaderror instead of crashing.
const missing = new Set<string>();
this.load.on("loaderror", (file: Phaser.Loader.File) => {
  missing.add(file.key);
  console.info(`${file.src} missing, using procedural fallback`);
});
this.load.spritesheet("hero_walk", "assets/sprites/hero/hero_walk.png", { frameWidth: 32, frameHeight: 32 });

// In create():
if (!this.textures.exists("hero_walk") || missing.has("hero_walk")) {
  this.textures.addSpriteSheet("hero_walk", framesToStrip(heroWalkFrames, pal) as any, { frameWidth: 32, frameHeight: 32 });
}
this.anims.create({
  key: "hero-walk",
  frames: this.anims.generateFrameNumbers("hero_walk", { start: 0, end: 7 }),
  frameRate: 10,
  repeat: -1,
});
```

Aseprite kullananlar: etiketlerle (tags) birlikte "Array" JSON dışa aktarın, `this.load.aseprite(key, png, json)` ile yükleyin, ardından `this.anims.createFromAseprite(key)` çağırın; etiketler animasyon anahtarlarına dönüşür ve kare başına süreler korunur.

## PixiJS 8

```ts
import { Assets, AnimatedSprite, Texture, Rectangle, TextureSource } from "pixi.js";

TextureSource.defaultOptions.scaleMode = "nearest"; // pixel art

async function loadStrip(url: string, frameW: number, frameH: number, fallback: () => HTMLCanvasElement): Promise<Texture[]> {
  let base: Texture;
  try {
    base = await Assets.load<Texture>(url);
  } catch {
    console.info(`${url} missing, using procedural fallback`);
    base = Texture.from(fallback());
  }
  const count = Math.floor(base.width / frameW);
  return Array.from({ length: count }, (_, i) =>
    new Texture({ source: base.source, frame: new Rectangle(i * frameW, 0, frameW, frameH) }));
}

const walk = new AnimatedSprite(await loadStrip("assets/sprites/hero/hero_walk.png", 32, 32, () => framesToStrip(heroWalkFrames, pal)));
walk.anchor.set(0.5, 1);
walk.animationSpeed = 10 / 60; // frames per tick at 60 ticks per second
walk.play();
```

Çok sayıda sprite için onları tek bir atlasa paketle (bir paketleyiciden spritesheet JSON) ve bunun yerine onu yükle: tek doku, daha az draw call.

## Godot 4

```gdscript
# res://actors/hero_sprite.gd
extends AnimatedSprite2D

const STRIP_PATH := "res://assets/sprites/hero/hero_walk.png"
const CELL := Vector2i(32, 32)


func _ready() -> void:
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	if ResourceLoader.exists(STRIP_PATH):
		sprite_frames = _frames_from_strip(load(STRIP_PATH), "walk", 10.0)
	else:
		print_rich("[color=yellow]%s missing, using procedural fallback[/color]" % STRIP_PATH)
		sprite_frames = PixelSprite.to_sprite_frames({"walk": HeroArt.WALK}, HeroArt.PALETTE, 10.0)
	centered = true
	offset = Vector2(0, -CELL.y / 2.0)  # node origin at the feet
	play("walk")


func _frames_from_strip(tex: Texture2D, anim: String, fps: float) -> SpriteFrames:
	var frames := SpriteFrames.new()
	if not frames.has_animation(anim):
		frames.add_animation(anim)
	frames.set_animation_speed(anim, fps)
	var count := tex.get_width() / CELL.x
	for i in count:
		var atlas := AtlasTexture.new()
		atlas.atlas = tex
		atlas.region = Rect2(i * CELL.x, 0, CELL.x, CELL.y)
		frames.add_frame(anim, atlas)
	return frames
```

Notlar:

- `ResourceLoader.exists` import edilmiş dosyalar için çalışır; editör kapalıyken bırakılan bir PNG, editörün bir sonraki açılışında import edilir. Dışa aktarılmış build'lerde yalnızca import edilmiş kaynaklar vardır.
- Kare başına süreler: `frames.add_frame(anim, tex, duration)`; burada duration, temel kare süresinin bir çarpanıdır. Hazırlık ve darbedeki beklemeler için kullan.
- Tile'lar: atlası içeren bir `TileSet`, otomatik tile yerleşimi için terrain set'ler, bir `TileMapLayer` üzerine boyanmış olarak (Godot 4.3 eski `TileMap` node'unun yerine `TileMapLayer` getirdi).

## Unity 2D

- Pixel art için import ayarları: Texture Type Sprite (2D and UI), Sprite Mode Multiple, tüm varlıklarda eşit Pixels Per Unit (çoğunlukla tile boyutu, ör. 16), Filter Mode Point, Compression None, Generate Mip Maps kapalı.
- Sprite Editor'da hücre boyutuna göre dilimle; karakterler için pivotu Bottom Center (ya da Custom) yap.
- Unity'de eksik dosya yedeği genellikle varlığı bir editör script'inde kontrol etmek ya da başarısızlık callback'i olan Addressables üzerinden yüklemek demektir. Daha basiti: prosedürel `Texture2D` üreticisini varsayılan sprite kaynağı olarak tut ve import edilen varlık Inspector'da atandığında değiştir.

```csharp
// Building a sprite from code (procedural stand-in)
Texture2D tex = new Texture2D(w, h, TextureFormat.RGBA32, false) { filterMode = FilterMode.Point, wrapMode = TextureWrapMode.Clamp };
tex.SetPixels32(pixels); // Color32[] from the ASCII rows, bottom row first (Unity's origin is bottom-left)
tex.Apply();
Sprite sprite = Sprite.Create(tex, new Rect(0, 0, w, h), new Vector2(0.5f, 0f), pixelsPerUnit: 16); // pivot at the feet
```

Satır sırasına dikkat: Unity dokuları sol alttan başlar, bu yüzden ASCII satırlarını ters çevir.

## Atlas paketleme

- Ücretsiz: Free Texture Packer, Godot (AtlasTexture / atlas olarak import) ve Unity'nin (Sprite Atlas) yerleşik paketleyicileri, Aseprite'ın sheet dışa aktarımı.
- Ticari: TexturePacker.
- Ayarlar: modern GPU'larda ikinin kuvveti şart değil, ama mobil için atlasları 4096x4096 veya altında tut; filtrelenmiş sanat için 1 px extrusion ile 2 px padding, nearest filtrelenen pixel art için 0 ila 1 px padding; kırpmayı (trimming) yalnızca motor kare başına offset destekliyorsa kullan (aksi halde pivot zıplar).

## Manifest girdisi örneği

```json
{
  "id": "hero_walk",
  "owner": "game-2d-asset-forge",
  "status": "awaiting-raster",
  "path": "assets/sprites/hero/hero_walk.png",
  "styleVersion": 1,
  "size": [32, 32],
  "frames": { "walk": 8 },
  "pivot": "bottom-center",
  "filter": "nearest",
  "source": "procedural",
  "prompt": "2D game sprite sheet ... (see reply)"
}
```
