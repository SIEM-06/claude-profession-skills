# Prosedürel 2D tarifleri (Mod A)

Bilinçli yapılmış gibi görünen, kodla üretilmiş varlıklar. Hepsi için kural: palet sanat kılavuzundan gelir, şekil onun şekil dilini izler ve sonuç renkli bir dikdörtgen değil, pivotu, filtrelemesi ve animasyonu olan gerçek bir doku ya da node'dur.

## 1. ASCII pixel art: gerçek sprite'lara en hızlı yol

Sprite'ı metin olarak yaz, piksel başına bir karakter, yanında bir palet eşlemesi. Okuması, diff'lemesi ve düzenlemesi kolaydır; PNG'ye (`scripts/ascii_to_png.py` ile) ya da çalışma zamanında dokuya (aşağıdaki tarifler) dönüşür.

Çalışılmış örnek: cozy preset'inin paletinde 16x16 bir slime. Yeşil rampada ton kaydırılmıştır: gölge `d` mavi-camgöbeğine, açık ton `l` sarı-yeşile kayar, parlak nokta `h` ise `textPrimary` rengindeki sıcak krem rengidir. Outline `o`, `shadowTint` rengidir, asla saf siyah değildir.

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

Işığın sol üstten geldiğine dikkat et (parlak nokta ve açık pikseller sol üstte, gölge pikselleri sağ altta); bu, kılavuzun ana ışığıyla eşleşir. Idle zıplaması alt satırı aynı taban çizgisinde tutar, böylece slime havada süzülmez.

Metinle çizim için ipuçları:

- Önce silueti outline karakteriyle çiz, sonra taban rengini doldur, ardından ışığın uzağındaki tarafa gölge ekle, en son bir iki parlak nokta pikseli koy.
- 16x16'da gözler ve küçük detaylar 1 ila 2 pikseldir; daha fazlasını ekleme isteğine direnç göster.
- Her karenin genişliğini ve yüksekliğini aynı tut; script uyuşmayan kareleri reddeder.

## 2. ASCII'den çalışma zamanı dokusu: TypeScript (Canvas, Phaser, PixiJS)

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

Kullanımı:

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

`addSpriteSheet` bir görsel ya da canvas kabul eder; kurulu Phaser tipleri itiraz ederse `strip.toDataURL()` ve `this.textures.addBase64` ile dönüştür ya da script'in ürettiği PNG'leri kullan.

## 3. ASCII'den çalışma zamanı dokusu: Godot 4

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

Node'un `texture_filter` değerini `TEXTURE_FILTER_NEAREST` yap (ya da proje varsayılanına güven) ve node'un orijini ayaklara otursun diye `centered = true` ile birlikte `offset = Vector2(0, -h / 2.0)` ayarla. `SpriteFrames.new()`, `default` adlı bir animasyonla başlar; kendi animasyonların oluşunca onu `remove_animation("default")` ile sil ya da idle animasyonuna `default` adını ver.

## 4. SVG objeler ve ikonlar (DOM arayüzü, vektör stiller ya da yüklemede rasterleştirme)

İkonları birkaç katmanlı şekilden kur: taban, ışığın uzağındaki tarafta bir gölge şekli, tek bir parlak nokta, outline. Çizgi kalınlığını boyutun sabit bir oranında tut (burada 32'lik bir viewBox üzerinde 2).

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

Pixel art oyunlarda HUD'da SVG ikon kullanma: ikonları piksel grid'i üzerinde çiz (tarif 1) ki aynı yoğunluğu paylaşsınlar.

## 5. İkincil hareketli prosedürel karakterler (kodla sürülen, pixel olmayan)

Düz ya da vektör stillerde bir karakter, kodla animasyonu yapılan küçük bir şekil hiyerarşisi olabilir. Onu canlı kılanlar:

- **Alanı koruyan squash and stretch:** `scaleY = 1 + s`, `scaleX = 1 / (1 + s)`; `s` bir yaydan gelir, inişte (negatif) ve zıplamada (pozitif) tetiklenir.
- **Zıplama (bob):** `y = sin(t * 2π * f) * amplitude`; beklerken 1 ila 2 Hz, yürürken adıma bağlı.
- **Takip (follow-through):** kulaklar, pelerinler, antenler, sönümlü bir yayla (sertlik 120 ila 200, sönüm 10 ila 16) çapalarını kovalayan noktalar olarak; böylece dönüşlerde geride kalırlar.
- **Yön:** pivot etrafında `scaleX = -1` ile çevir; pivotu farklı olan aynalanmış bir kopyaya geçerek asla.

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

## 6. Kodla tile'lar ve parallax katmanları

- Arazi tile'ları: 16'lık (köşe) ya da 47'lik (blob) seti tek bir taban dokusu artı kenar maskelerinden üret ya da ASCII olarak çiz. Yerleştirme otomatik olsun diye onları bir Godot `TileSet` terrain'i ya da bir Unity Rule Tile olarak kaydet.
- Çeşitlilik için gürültü (çim tutamları, taş çatlakları) düşük genlikte ve aynı rampadan; asla rastgele renkler değil.
- Parallax: her katman en az bir ekran genişliğinde dikişsiz bir şerittir; kontrast ve doygunluk oynanabilir katmana doğru artar; arka katmanlar için 0.1, 0.3, 0.6, oyun katmanı için 1.0, seyrek bir ön plan için 1.2 gibi katsayılar. Pixel oyunlarda her katmanın offset'ini ayrı ayrı tam piksellere yuvarla.
