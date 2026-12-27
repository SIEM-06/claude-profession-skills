# Tema token şablonları

Token dosyası, art bible'ın kod halidir. Her motor için geçerli kurallar:

- Renkleri `scripts/check_art_tokens.py` bunları bible ile karşılaştırabilsin diye adlarının yanında `#RRGGBB` (ya da `#RRGGBBAA`) string literal'leri olarak yaz. Her satırda bir token tut.
- Bible'daki anlamsal adları kullan. Bible'ın listelemediği renkleri buraya ekleme; önce bible'a ekle.
- Boşluk, yarıçap, font rolleri ve hareket sürelerini aynı dosyada tut; böylece UI ve VFX kodu tek bir modülü içe aktarır.
- Bu dosyalardaki renkler sRGB'dir, tasarımcıların seçtiği biçimde. Doğrusal uzayda render eden motorlar kullanım sırasında dönüştürür; her motorun notlarına bak.

Örnek değerleri (cozy pixel hazır stilinden) projenin değerleriyle değiştir.

## Web: TypeScript (`src/config/artTokens.ts`)

Three.js, Phaser, PixiJS, Canvas ve React için çalışır.

```ts
// Generated from docs/art-bible.md (styleVersion 1). Change both files together.
export const color = {
  bgPrimary: "#2B2A3A",
  bgElevated: "#3A3850",
  surfaceBorder: "#5C5874",
  textPrimary: "#F4EBD9",
  textMuted: "#B8AFC4",
  accentPrimary: "#F2B544",
  accentSecondary: "#7FC8A9",
  stateSuccess: "#8BD46E",
  stateWarning: "#F2B544",
  stateDanger: "#F0705A",
  shadowTint: "#1C1B2E",
  focusRing: "#FFE08A",
  envFar: "#6E8F7A",
  envMid: "#8FB07A",
  envNear: "#C9A66B",
} as const;

export type ColorToken = keyof typeof color;

/** "#RRGGBB" -> 0xRRGGBB for Phaser and PixiJS APIs that take numbers. */
export const hexNum = (token: ColorToken): number => parseInt(color[token].slice(1, 7), 16);

export const space = { xs: 4, sm: 8, md: 16, lg: 24, xl: 40 } as const; // px at 1080p
export const radius = { none: 0, sm: 2, md: 8, lg: 16 } as const;
export const font = {
  display: "'Pixelify Sans', system-ui, sans-serif",
  body: "'Nunito', system-ui, sans-serif",
  numbers: "'JetBrains Mono', ui-monospace, monospace",
} as const;
export const motion = { hoverMs: 100, pressMs: 50, modalMs: 180, easeOut: "cubic-bezier(0.2, 0.8, 0.2, 1)" } as const;
export const pixel = { grid: 16, baseWidth: 320, baseHeight: 180 } as const; // delete for non-pixel games
```

Kullanımı:

```ts
import * as THREE from "three";
import { color, hexNum } from "./config/artTokens";

// Three.js: ColorManagement is on by default, so a CSS-style string is read as sRGB
// and converted to linear for lighting. Do not pre-convert.
const accent = new THREE.Color(color.accentPrimary);

// Phaser / PixiJS: many APIs take 0xRRGGBB numbers.
// this.add.rectangle(0, 0, 100, 20, hexNum("stateDanger"));
```

## Web: CSS özel özellikleri (`src/styles/art-tokens.css`)

Yalnızca UI DOM/CSS olduğunda (React, Svelte, düz HTML katmanları). Giriş stil dosyasından ya da `main.ts` içinden bir kez içe aktar.

```css
/* Generated from docs/art-bible.md (styleVersion 1). Change both files together. */
:root {
  --bg-primary: #2B2A3A;
  --bg-elevated: #3A3850;
  --surface-border: #5C5874;
  --text-primary: #F4EBD9;
  --text-muted: #B8AFC4;
  --accent-primary: #F2B544;
  --accent-secondary: #7FC8A9;
  --state-success: #8BD46E;
  --state-warning: #F2B544;
  --state-danger: #F0705A;
  --shadow-tint: #1C1B2E;
  --focus-ring: #FFE08A;
  --env-far: #6E8F7A;
  --env-mid: #8FB07A;
  --env-near: #C9A66B;

  --space-xs: 4px; --space-sm: 8px; --space-md: 16px; --space-lg: 24px; --space-xl: 40px;
  --radius-sm: 2px; --radius-md: 8px; --radius-lg: 16px;
  --font-display: 'Pixelify Sans', system-ui, sans-serif;
  --font-body: 'Nunito', system-ui, sans-serif;
  --font-numbers: 'JetBrains Mono', ui-monospace, monospace;
  --motion-hover: 100ms; --motion-press: 50ms; --motion-modal: 180ms;
  --ease-out: cubic-bezier(0.2, 0.8, 0.2, 1);
}

@media (prefers-reduced-motion: reduce) {
  :root { --motion-hover: 0ms; --motion-press: 0ms; --motion-modal: 0ms; }
}
```

İki dosya da varsa kaynak TypeScript dosyasıdır ve CSS onunla uyumlu tutulur; denetleyiciye ikisi birden verilebilir.

## Godot 4 (`res://config/art_tokens.gd`)

`class_name` içeren bir script, sınıf adıyla her yerden erişilebilir; bu yüzden sabitler için autoload gerekmez. Onu aynı adla ayrıca autoload olarak da kaydetme: Godot, adı global bir sınıfı gölgeleyen autoload'u reddeder.

```gdscript
# Generated from docs/art-bible.md (styleVersion 1). Change both files together.
class_name ArtTokens
extends RefCounted

const BG_PRIMARY := Color("#2B2A3A")
const BG_ELEVATED := Color("#3A3850")
const SURFACE_BORDER := Color("#5C5874")
const TEXT_PRIMARY := Color("#F4EBD9")
const TEXT_MUTED := Color("#B8AFC4")
const ACCENT_PRIMARY := Color("#F2B544")
const ACCENT_SECONDARY := Color("#7FC8A9")
const STATE_SUCCESS := Color("#8BD46E")
const STATE_WARNING := Color("#F2B544")
const STATE_DANGER := Color("#F0705A")
const SHADOW_TINT := Color("#1C1B2E")
const FOCUS_RING := Color("#FFE08A")
const ENV_FAR := Color("#6E8F7A")
const ENV_MID := Color("#8FB07A")
const ENV_NEAR := Color("#C9A66B")

const SPACE := {"xs": 4, "sm": 8, "md": 16, "lg": 24, "xl": 40}
const RADIUS := {"none": 0, "sm": 2, "md": 8, "lg": 16}
const HOVER_SEC := 0.10
const PRESS_SEC := 0.05
const MODAL_SEC := 0.18
const PIXEL_GRID := 16  # delete for non-pixel games


## Builds a Theme from the tokens, so Control nodes pick the palette up automatically.
## Assign the result to the root Control's `theme`, or save it with ResourceSaver
## to res://ui/game_theme.tres and set it in Project Settings > GUI > Theme > Custom.
static func build_theme() -> Theme:
	var theme := Theme.new()
	var panel := StyleBoxFlat.new()
	panel.bg_color = BG_ELEVATED
	panel.border_color = SURFACE_BORDER
	panel.set_border_width_all(2)
	panel.set_corner_radius_all(RADIUS["md"])
	panel.set_content_margin_all(SPACE["md"])
	theme.set_stylebox("panel", "PanelContainer", panel)
	theme.set_color("font_color", "Label", TEXT_PRIMARY)
	theme.set_color("font_color", "Button", TEXT_PRIMARY)
	return theme
```

Pixel projeleri Project Settings içinde ayrıca şunlara ihtiyaç duyar: Rendering > Textures > Canvas Textures > Default Texture Filter = Nearest; Display > Window > Stretch Mode = `viewport` (ya da Scale Mode = `integer` ile `canvas_items`) ve viewport boyutu olarak temel çözünürlük.

## Unity (`Assets/Scripts/Config/ArtTokens.cs`)

```csharp
// Generated from docs/art-bible.md (styleVersion 1). Change both files together.
using UnityEngine;

public static class ArtTokens
{
    public static readonly Color BgPrimary = Hex("#2B2A3A");
    public static readonly Color BgElevated = Hex("#3A3850");
    public static readonly Color SurfaceBorder = Hex("#5C5874");
    public static readonly Color TextPrimary = Hex("#F4EBD9");
    public static readonly Color TextMuted = Hex("#B8AFC4");
    public static readonly Color AccentPrimary = Hex("#F2B544");
    public static readonly Color AccentSecondary = Hex("#7FC8A9");
    public static readonly Color StateSuccess = Hex("#8BD46E");
    public static readonly Color StateWarning = Hex("#F2B544");
    public static readonly Color StateDanger = Hex("#F0705A");
    public static readonly Color ShadowTint = Hex("#1C1B2E");
    public static readonly Color FocusRing = Hex("#FFE08A");
    public static readonly Color EnvFar = Hex("#6E8F7A");
    public static readonly Color EnvMid = Hex("#8FB07A");
    public static readonly Color EnvNear = Hex("#C9A66B");

    public static class Space { public const float Xs = 4, Sm = 8, Md = 16, Lg = 24, Xl = 40; }
    public static class Radius { public const float None = 0, Sm = 2, Md = 8, Lg = 16; }
    public static class Motion { public const float Hover = 0.10f, Press = 0.05f, Modal = 0.18f; }
    public const int PixelGrid = 16; // delete for non-pixel games

    static Color Hex(string hex)
    {
        if (ColorUtility.TryParseHtmlString(hex, out var c)) return c;
        Debug.LogError($"ArtTokens: bad colour {hex}");
        return Color.magenta;
    }
}
```

Unity için notlar:

- Linear renk uzayına ayarlı bir projede (URP için varsayılan), `Material.SetColor` ve Inspector renk alanları bu sRGB değerlerini senin yerine dönüştürür. Bir rengi shader'a düz bir vektör olarak (`SetVector`) geçirdiğinde `color.linear` geçir.
- UI Toolkit renkleri C#'tan değil USS'ten okur. Token'ları `Assets/UI/art-tokens.uss` içinde USS değişkenleri olarak yansıt (`:root { --bg-primary: #2B2A3A; }`) ve o dosyayı da denetleyiciye ver.
- Pixel projeleri: sprite'ları Filter Mode = Point, Compression = None ve her yerde aynı Pixels Per Unit ile içe aktar; temel çözünürlükle URP Pixel Perfect Camera bileşenini ekle.

## Diğer motorlar

- **Love2D (Lua):** 0..1 aralığında `{r, g, b}` tablosu döndüren bir `tokens.lua`; HEX değeri aynı satırda bir yorumda tutulur (`bgPrimary = rgb("#2B2A3A"),`) ve küçük bir `rgb` yardımcı fonksiyonu bulunur.
- **Unreal:** `FColor::FromHex` ile oluşturulmuş `FLinearColor` değerlerinden oluşan bir Data Asset ya da `UPROPERTY` struct'ı, ayrıca shader'ların ihtiyaç duyduğu renkler için bir Material Parameter Collection. Unreal santimetre kullanır: manifest'te `unitsPerMeter: 100` ayarla.
- **Diğer her şey:** tek dosya, her satırda bir token, adın yanında HEX literal'i, manifest'in `tokenFile` alanına kaydedilmiş.
