# Art bible şablonu

Aşağıdaki bloğu `docs/art-bible.md` dosyasına kopyala ve doldur. Yaklaşık 80 satırın altında kal: diğer ajanlar bu dosyayı her görevde okur ve uzun bir bible üstünkörü taranır. Her satır birinin kontrol edebileceği bir kural olmalıdır.

Renk tablosunun biçimi önemlidir: `scripts/check_art_tokens.py`, `| name | #RRGGBB | ... |` biçimindeki satırları okur. Anlamsal adı ilk sütunda, HEX değerini ikinci sütunda tut.

````markdown
# Art Bible: <Game title>

styleVersion: 1 · engine: <godot-4 | unity-urp | threejs | phaser | ...> · tokens: <path to token file>

## Pillars
1. <Concrete pillar, e.g. "Darkness hides, light reveals: every threat is first seen as a silhouette.">
2. <...>
3. <...>

## Camera, scale, grid
- Projection: <side view | top-down 3/4 | 2:1 dimetric | orthographic 3D at 35° | perspective, 60° vertical FOV>
- Base resolution: <e.g. 320x180, integer scaling, nearest filtering> or <1920x1080 reference, UI scales with height>
- Grid / units: <16x16 px tiles | 1 unit = 1 m, character 1.8 m>
- Character size on screen: <e.g. 24 px tall at base resolution | about 1/8 of screen height>

## Colour
| Token | HEX | Usage rule | Tier |
|---|---|---|---|
| bgPrimary | #...... | <where it may appear, what never sits on it> | canvas |
| bgElevated | #...... | | structure |
| surfaceBorder | #...... | | structure |
| textPrimary | #...... | | text |
| textMuted | #...... | | text |
| accentPrimary | #...... | player, primary CTA only | focus |
| accentSecondary | #...... | | focus |
| stateSuccess | #...... | | state |
| stateWarning | #...... | | state |
| stateDanger | #...... | | state |
| shadowTint | #...... | all cast shadows, multiplied | light |
| focusRing | #...... | keyboard and gamepad focus | focus |
| envFar | #...... | | canvas |
| envMid | #...... | | canvas |
| envNear | #...... | | structure |

Ratio: canvas about 60%, structure about 30%, focus about 10% of any gameplay frame. Grayscale test must pass.

## Light and shadow
- Key light: <direction and angle, colour temperature>
- Fill: <hemisphere / ambient colour>
- Shadows: <hard | soft>, colour shadowTint, <length/direction for 2D>
- Emissive / glow: <focus tier only>

## Line, shape, surface
- Outlines: <e.g. 2 px #1C1B2E on actors and pickups, none on terrain>
- Shape language: player <round>, enemies <angular>, pickups <diamond>, structures <rectangular>
- Corners: <0-2 px | 8 px | 12 px+>; borders <1 px surfaceBorder>
- Texture: <flat | hand-painted brush | noise max 4% opacity>; texel density <e.g. 16 px per tile / 512 px per m>

## Typography
| Role | Font | Licence | Sizes at 1080p |
|---|---|---|---|
| Display | <...> | <OFL / commercial> | <48-96 px> |
| UI body | <...> | | <18-24 px> |
| Numbers | <tabular or mono> | | <20-32 px> |
Covers: <Latin + Turkish (ğ ı İ ş) + ...>

## Motion
- UI: hover 100 ms ease-out, press 50 ms, modal 180 ms
- World: <idle bob amplitude, hit-stop length, screen-shake ceiling>
- Reduced motion: <what turns off>

## Forbidden
1. <specific ban>
2. <...>
3. <...>
4. <...>

## STYLE_TOKEN_BLOCK
```text
<45-65 English words: medium, silhouette grammar, named palette mood, light direction, surface finish, camera>
```
````

## İyi temel ilkeler yazmak

Temel ilke, seçenekleri eleyen bir karardır. "Güzel ve sürükleyici" hiçbir şeyi elemez. Karşılaştır:

| Zayıf | Güçlü |
|---|---|
| Atmosferik | Sis 20 m ötesindeki her şeyi gizler; yalnızca aydınlatılmış nesnelerin doygun rengi vardır |
| Sevimli | Tüm canlıların tepesi yuvarlaktır ve 90 dereceden dar keskin köşeleri yoktur |
| Retro | Her piksel 320x180'de 16 px'lik bir ızgaraya oturur; sprite'larda döndürme yok, alt piksel hareket yok |
| Temiz UI | Hiçbir ekranda üçten fazla metin boyutu yok; sayılar her zaman mono fontta |

## Renk kullanım kuralını yazmak

Rengin nerede görünebileceğini ve asla ne yapmaması gerektiğini söyle. Örnekler: "accentPrimary: oyuncu konturu, birincil düğme, seçili slot; asla düşmanlarda ya da arazide değil". "stateDanger: hasar sayıları ve düşman saldırı işaretleri; asla dekoratif değil". %10'luk odak katmanını %10'da tutan şey bu kullanım kurallarıdır.
