# Procedural 2D recipes (Mode A)

Code-made assets that look intentional. The rule for all of them: the palette comes from the art bible, the shape follows its shape language, and the result is a real texture or node with a pivot, filtering and animation, not a coloured rectangle.

## 1. ASCII pixel art: the fastest route to real sprites

Write the sprite as text, one character per pixel, with a palette map. It is easy to read, diff and edit, and it turns into PNGs (with `scripts/ascii_to_png.py`) or into textures at runtime (recipes below).

Worked example: a 16x16 slime in the cozy preset's palette. The green ramp is hue-shifted: the shadow `d` leans blue-teal, the light `l` leans yellow-green, the highlight `h` is the warm cream from `textPrimary`. The outline `o` is `shadowTint`, never pure black.

```json
{
  "palette": {".": null, "o": "#1C1B2E", "d": "#2F6B67", "b": "#5FAF94", "l": "#A6DDA0", "h": "#F4EBD9", "e": "#1C1B2E"},
  "frames": {
    "idle_0": [
      "................",
      "................",
      "................",
      "................",
      "................",
      "......oooo......",
      "....oobbbboo....",
      "...oblhbbbbbo...",
      "..obllbbbbbbbo..",
      "..oblbbebbebbo..",
      ".obbbbbebbebbbo.",
      ".obbbbbbbbbbbdo.",
      ".odbbbbbbbbbddo.",
      ".oddbbbbbbbdddo.",
      "..oodddddddddoo.",
      "....ooooooooo..."
    ],
    "idle_1": ["(same size, squashed one pixel lower and wider: the idle bob)"]
  },
  "animations": {"idle": ["idle_0", "idle_1"]}
}
```

```bash
python <skill-dir>/scripts/ascii_to_png.py slime.json assets/sprites/slime/ --sheet --name slime
# -> idle_0.png, idle_1.png, slime_idle.png (horizontal strip), slime_sheet.json (cell, frames, pivot)
python <skill-dir>/scripts/ascii_to_png.py slime.json /tmp/preview --scale 12   # enlarged preview to look at
```

Note how the light comes from the top-left (highlight and light pixels on the upper left, shadow pixels on the lower right), matching the bible's key light. The idle bob keeps the bottom row on the same baseline, so the slime does not float.

Tips for drawing in text:

- Draw the silhouette with the outline character first, then fill the base colour, then add shadow on the side away from the light, then one or two highlight pixels.
- Eyes and small details are 1 to 2 pixels at 16x16; resist adding more.
- Keep each frame the same width and height; the script refuses mismatched frames.

## 2. Runtime texture from ASCII: TypeScript (Canvas, Phaser, PixiJS)

```ts
// src/art/pixelSprite.ts
export type Palette = Record<string, string | null>;

/** Draws ASCII rows into an offscreen canvas at 1 pixel per character. Scale in the engine with nearest filtering. */
export function asciiToCanvas(rows: string[], palette: Palette): HTMLCanvasElement {
  const h = rows.length;
  const w = rows[0].length;
  const canvas = document.createElement("canvas");
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext("2d")!;
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const c = palette[rows[y][x]];
      if (!c) continue;
      ctx.fillStyle = c;
      ctx.fillRect(x, y, 1, 1);
    }
  }
  return canvas;
}

/** Packs several frames side by side into one strip, for spritesheet APIs. */
export function framesToStrip(frames: string[][], palette: Palette): HTMLCanvasElement {
  const w = frames[0][0].length;
  const h = frames[0].length;
  const strip = document.createElement("canvas");
  strip.width = w * frames.length;
  strip.height = h;
  const ctx = strip.getContext("2d")!;
  frames.forEach((rows, i) => ctx.drawImage(asciiToCanvas(rows, palette), i * w, 0));
  return strip;
}
```

Using it:

```ts
// Phaser 4 (game config has pixelArt: true)
this.textures.addSpriteSheet("slime", framesToStrip([idle0, idle1], pal) as any, { frameWidth: 16, frameHeight: 16 });
this.anims.create({ key: "slime-idle", frames: this.anims.generateFrameNumbers("slime", { start: 0, end: 1 }), frameRate: 3, repeat: -1 });
const slime = this.add.sprite(160, 120, "slime").setOrigin(0.5, 1).play("slime-idle"); // origin at the feet

// PixiJS 8
import { Texture, Sprite, TextureSource } from "pixi.js";
TextureSource.defaultOptions.scaleMode = "nearest";
const sprite = new Sprite(Texture.from(asciiToCanvas(idle0, pal)));
sprite.anchor.set(0.5, 1);

// Plain canvas: ctx.imageSmoothingEnabled = false; then drawImage at an integer scale.
```

`addSpriteSheet` accepts an image or canvas; if the installed Phaser typings complain, convert with `strip.toDataURL()` and `this.textures.addBase64`, or use the PNGs from the script.

## 3. Runtime texture from ASCII: Godot 4

```gdscript
# res://art/pixel_sprite.gd
class_name PixelSprite
extends RefCounted

## rows: Array of Strings, palette: Dictionary of single-character String -> Color (absent = transparent)
static func to_texture(rows: Array, palette: Dictionary) -> ImageTexture:
	var h := rows.size()
	var w := (rows[0] as String).length()
	var img := Image.create_empty(w, h, false, Image.FORMAT_RGBA8)
	img.fill(Color(0, 0, 0, 0))
	for y in h:
		var row: String = rows[y]
		for x in w:
			var key := row[x]
			if palette.has(key):
				img.set_pixel(x, y, palette[key])
	return ImageTexture.create_from_image(img)


## Builds SpriteFrames for an AnimatedSprite2D from named frame lists.
static func to_sprite_frames(anims: Dictionary, palette: Dictionary, fps := 4.0) -> SpriteFrames:
	var frames := SpriteFrames.new()
	for anim_name in anims:
		if not frames.has_animation(anim_name):
			frames.add_animation(anim_name)
		frames.set_animation_speed(anim_name, fps)
		for rows in anims[anim_name]:
			frames.add_frame(anim_name, to_texture(rows, palette))
	return frames
```

Set the node's `texture_filter` to `TEXTURE_FILTER_NEAREST` (or rely on the project default), and `offset = Vector2(0, -h / 2.0)` with `centered = true` so the node's origin sits at the feet. `SpriteFrames.new()` starts with an animation named `default`; delete it with `remove_animation("default")` once yours exist, or name your idle animation `default`.

## 4. SVG props and icons (DOM UI, vector styles, or rasterised at load)

Build icons from a few layered shapes: base, shadow shape on the side away from the light, one highlight, outline. Keep the stroke width a fixed fraction of the size (here 2 on a 32 viewBox).

```ts
// src/art/icons.ts
import { color } from "../config/artTokens";

export function potionIcon(size = 32): string {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 32 32" shape-rendering="geometricPrecision">
  <path d="M13 4h6v6l6 9a7 7 0 0 1-6 10h-6a7 7 0 0 1-6-10l6-9z" fill="${color.stateDanger}" stroke="${color.shadowTint}" stroke-width="2" stroke-linejoin="round"/>
  <path d="M20 17l4 5a6 6 0 0 1-5 6h-3c3-2 5-6 4-11z" fill="${color.shadowTint}" opacity="0.35"/>
  <path d="M12 18c-1 2-1 4 0 5" stroke="${color.textPrimary}" stroke-width="2" stroke-linecap="round" fill="none"/>
  <rect x="12" y="2" width="8" height="3" rx="1" fill="${color.envNear}" stroke="${color.shadowTint}" stroke-width="2"/>
</svg>`;
}

/** Rasterise an SVG string to an image the game engine can use as a texture. */
export function svgToImage(svg: string): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = reject;
    img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  });
}
```

For pixel-art games, do not use SVG icons in the HUD: draw icons on the pixel grid (recipe 1) so they share the density.

## 5. Procedural characters with secondary motion (code-driven, non-pixel)

For flat or vector styles, a character can be a small hierarchy of shapes animated in code. What makes it alive:

- **Squash and stretch that keeps area:** `scaleY = 1 + s`, `scaleX = 1 / (1 + s)`, with `s` from a spring, kicked on landing (negative) and jump (positive).
- **Bob:** `y = sin(t * 2π * f) * amplitude`, with 1 to 2 Hz while idle and tied to stride while walking.
- **Follow-through:** ears, capes, antennae as points that chase their anchor with a damped spring (stiffness 120 to 200, damping 10 to 16), so they lag on turns.
- **Facing:** flip with `scaleX = -1` around the pivot, never by swapping to a mirrored copy that has a different pivot.

```ts
// Critically damped-ish spring, frame-rate independent enough for gameplay feel
export function springStep(x: number, v: number, target: number, k: number, d: number, dt: number): [number, number] {
  dt = Math.min(dt, 1 / 30);
  const a = k * (target - x) - d * v;
  v += a * dt;
  x += v * dt;
  return [x, v];
}
```

## 6. Tiles and parallax layers in code

- Terrain tiles: generate the 16-tile (corner) or 47-tile (blob) set from one base texture plus edge masks, or draw them as ASCII. Register them as a Godot `TileSet` terrain or a Unity Rule Tile so placement is automatic.
- Noise for variation (grass tufts, stone cracks) at low amplitude and from the same ramp; never random colours.
- Parallax: each layer is a seamless strip at least one screen wide; contrast and saturation rise toward the playable layer; factors such as 0.1, 0.3, 0.6 for back layers, 1.0 for the play layer, 1.2 for a sparse foreground. In pixel games, round each layer's offset to whole pixels separately.
