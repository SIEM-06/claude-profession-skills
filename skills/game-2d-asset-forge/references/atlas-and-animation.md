# Atlases, loaders and animation wiring

Pre-wire external art so that dropping the PNG in is the only step left, and so the game runs with a procedural stand-in until then.

## The fallback pattern (every engine)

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

Aseprite users: export "Array" JSON with tags and load with `this.load.aseprite(key, png, json)`, then `this.anims.createFromAseprite(key)`; tags become animation keys and per-frame durations are kept.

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

For many sprites, pack them into one atlas (spritesheet JSON from a packer) and load that instead: one texture, fewer draw calls.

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

Notes:

- `ResourceLoader.exists` works for imported files; a PNG dropped in while the editor is closed is imported on the next editor start. In exported builds only imported resources exist.
- Per-frame durations: `frames.add_frame(anim, tex, duration)` where duration is a multiplier of the base frame time; use it for holds on anticipation and impact.
- Tiles: a `TileSet` with the atlas, terrain sets for auto-tiling, painted on a `TileMapLayer` (Godot 4.3 replaced the old `TileMap` node with `TileMapLayer`).

## Unity 2D

- Import settings for pixel art: Texture Type Sprite (2D and UI), Sprite Mode Multiple, Pixels Per Unit equal for all assets (often the tile size, e.g. 16), Filter Mode Point, Compression None, Generate Mip Maps off.
- Slice in the Sprite Editor by cell size; set the pivot to Bottom Center (or Custom) for characters.
- A missing-file fallback in Unity usually means checking for the asset in an editor script or loading through Addressables with a failure callback. Simpler: keep the procedural `Texture2D` generator as the default sprite source and swap when the imported asset is assigned in the Inspector.

```csharp
// Building a sprite from code (procedural stand-in)
Texture2D tex = new Texture2D(w, h, TextureFormat.RGBA32, false) { filterMode = FilterMode.Point, wrapMode = TextureWrapMode.Clamp };
tex.SetPixels32(pixels); // Color32[] from the ASCII rows, bottom row first (Unity's origin is bottom-left)
tex.Apply();
Sprite sprite = Sprite.Create(tex, new Rect(0, 0, w, h), new Vector2(0.5f, 0f), pixelsPerUnit: 16); // pivot at the feet
```

Note the row order: Unity textures start at the bottom-left, so reverse the ASCII rows.

## Packing atlases

- Free: Free Texture Packer, the packers built into Godot (AtlasTexture / import as atlas) and Unity (Sprite Atlas), Aseprite's sheet export.
- Commercial: TexturePacker.
- Settings: power-of-two not required on modern GPUs, but keep atlases at or below 4096x4096 for mobile; padding 2 px with extrusion 1 px for filtered art, 0 to 1 px padding for nearest-filtered pixel art; trimming only if the engine supports per-frame offsets (otherwise the pivot jumps).

## Manifest entry example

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
