# Style presets

Six starting points. Each is a direction, not a finished bible: adapt the pillars and the palette to the actual game, then write the result into `docs/art-bible.md`. The UI colours of every preset were checked with `scripts/check_art_tokens.py` (text tokens reach at least 5.3:1 on both backgrounds, accents and states at least 3.5:1 on `bgPrimary`). The `env*` colours are world colours, ordered from far (low contrast) to near (higher contrast), and were not contrast-checked because they never carry text.

Do not use a preset unchanged for a commercial game. Its job is to save the first hour, not to replace a decision.

## How to adapt a preset

1. Keep the value structure (which tokens are dark, mid, light) and move the hues toward the game's mood.
2. Re-run the checker after every change.
3. Replace the generic forbidden patterns with ones about this game.
4. Rewrite the `STYLE_TOKEN_BLOCK` around the game's actual subjects and materials.

---

## 1. Cozy pixel (farming, life sim, small adventure)

- **Pillars:** warm and readable at a glance; soft, round silhouettes; the world feels lived in.
- **Projection:** top-down three-quarter, 320x180 base, 16x16 grid, integer scaling only, nearest filtering.
- **Light:** top-left, soft; shadows a desaturated violet (`shadowTint`), never black.
- **Outline:** 1 px selective outline (sel-out) on characters and pickups, none on ground tiles.

| Token | HEX | Use |
|---|---|---|
| bgPrimary | #2B2A3A | UI panels, night sky |
| bgElevated | #3A3850 | raised panels, tooltips |
| surfaceBorder | #5C5874 | panel borders, dividers |
| textPrimary | #F4EBD9 | body text |
| textMuted | #B8AFC4 | secondary labels |
| accentPrimary | #F2B544 | primary button, coins, selection |
| accentSecondary | #7FC8A9 | secondary highlights, water accents |
| stateSuccess | #8BD46E | harvest ready, success |
| stateWarning | #F2B544 | low energy |
| stateDanger | #F0705A | damage, spoiled crops |
| shadowTint | #1C1B2E | all cast shadows |
| focusRing | #FFE08A | keyboard and gamepad focus |
| envFar | #6E8F7A | distant trees, hills |
| envMid | #8FB07A | grass, foliage mass |
| envNear | #C9A66B | paths, wooden props |

`STYLE_TOKEN_BLOCK`: `cozy 16-bit pixel art, 16x16 tile grid, soft rounded silhouettes, warm sage green and honey ochre palette with dusty lavender shadows, gentle top-left light, 1-pixel selective dark outline on characters, flat color clusters with hue-shifted shading, no dithering noise, top-down three-quarter view, clean readable shapes, game sprite`

Forbidden to consider: pure black outlines on tiles, dithering gradients on large areas, sprites drawn at a different pixel size, saturated red outside danger.

## 2. Gothic horror (2D or 3D, exploration, survival)

- **Pillars:** darkness hides, light reveals; one warm light in a cold world; silhouettes first, detail second.
- **Projection:** side view or close third-person; low-key lighting with a single motivated source (lantern, window).
- **Light:** low and warm from the player's light; ambient almost black but tinted blue-green, so shapes still read in grayscale.
- **Outline:** none; separation by rim light and value.

| Token | HEX | Use |
|---|---|---|
| bgPrimary | #0F1012 | UI ground, void |
| bgElevated | #1B1C20 | panels, inventory slots |
| surfaceBorder | #3A3B40 | borders |
| textPrimary | #E6E1D6 | body text (bone white) |
| textMuted | #9C978C | secondary text |
| accentPrimary | #C23B2E | blood, the one saturated colour |
| accentSecondary | #8C9A7A | sickly green, safe-room signs |
| stateSuccess | #7FA36B | healed |
| stateWarning | #D9A441 | lantern oil low, candlelight |
| stateDanger | #E04A3A | critical health |
| shadowTint | #07080A | shadows |
| focusRing | #E6E1D6 | focus |
| envFar | #1A2226 | fog, distant walls |
| envMid | #2C3336 | stone, wood |
| envNear | #4A4640 | foreground props |

`STYLE_TOKEN_BLOCK`: `gothic horror illustration, heavy chiaroscuro, single warm lantern light from low left, cold blue-green ambient shadows, desaturated bone, rust and moss palette with one deep blood-red accent, weathered stone and wet wood surfaces, strong readable silhouettes, subtle film grain, no neon, side view, painterly but clean edges`

Forbidden to consider: jump-scare red flashes over text, grain strong enough to hide pickups, pure black areas where the player must navigate, more than one saturated accent.

## 3. Stylized low-poly 3D (adventure, exploration)

- **Pillars:** big readable shapes; colour carries the material, not textures; sunny optimism.
- **Projection:** perspective, 60 degree vertical field of view, or orthographic at 35 degrees for a diorama look.
- **Light:** warm sun from top-left at 45 degrees; sky-ground hemisphere fill; shadows tinted blue (`shadowTint`).
- **Shading:** flat shading or gentle gradients through vertex colours or a small palette texture; no photographic textures.

| Token | HEX | Use |
|---|---|---|
| bgPrimary | #1E2B33 | UI ground |
| bgElevated | #2A3B45 | panels |
| surfaceBorder | #4A6170 | borders |
| textPrimary | #F5F1E8 | text |
| textMuted | #AEB9BF | secondary text |
| accentPrimary | #FF9F43 | player accents, interactables |
| accentSecondary | #5EC4D9 | water, magic |
| stateSuccess | #6CCB7A | success |
| stateWarning | #FFC857 | warning |
| stateDanger | #FF6B5B | danger |
| shadowTint | #3B4A6B | shadow colour (fill light tint) |
| focusRing | #FFD48A | focus |
| envFar | #9DB8C7 | sky haze, distant mountains |
| envMid | #6FA36A | grass, trees |
| envNear | #C98B5B | rocks, paths |

`STYLE_TOKEN_BLOCK`: `stylized low-poly 3D, faceted flat-shaded geometry, chunky readable silhouettes, warm orange and teal palette with sage greens and terracotta, soft blue-tinted shadows, warm sun key light from top-left, gentle atmospheric haze, clean solid colors without photo textures, diorama-like composition, soft ambient occlusion in creases, gentle cool rim light, three-quarter view`

Forbidden to consider: photographic textures on low-poly meshes, mixing flat and smooth shading on one object, grey default materials, bloom on non-emissive surfaces.

## 4. Isometric strategy or city builder

- **Pillars:** the board must be read in one glance; information over atmosphere; tiles feel like toys.
- **Projection:** 2:1 dimetric (tile width twice its height, e.g. 64x32), camera angle about 30 degrees; for 3D, orthographic camera rotated 45 degrees and tilted about 30 degrees.
- **Light:** top-left; every sprite lit from the same side; shadows projected bottom-right at a fixed length.
- **Outline:** 1 px darker edge on tile tops for separation; buildings with a slightly lighter top face.

| Token | HEX | Use |
|---|---|---|
| bgPrimary | #20262E | UI ground |
| bgElevated | #2C343E | panels |
| surfaceBorder | #4B5664 | borders |
| textPrimary | #EEF2F5 | text |
| textMuted | #A9B3BE | secondary |
| accentPrimary | #3FB8AF | selection, primary action |
| accentSecondary | #E8C15A | resources, gold |
| stateSuccess | #7BC96F | growth, positive |
| stateWarning | #E8C15A | shortage |
| stateDanger | #E76F51 | fire, attack, negative |
| shadowTint | #2E3550 | shadows |
| focusRing | #9EE6DF | focus |
| envFar | #7FA88A | grass tiles |
| envMid | #B9A27C | dirt, roads |
| envNear | #D8D2C4 | building tops |

`STYLE_TOKEN_BLOCK`: `isometric 2:1 dimetric game tile, clean toy-like miniature buildings, soft rounded bevels, muted sage, sand and slate palette with teal and gold accents, consistent top-left lighting, short soft shadows to the bottom-right, crisp edges, flat clean surfaces with subtle texture, centered on tile, warm late-afternoon light, orthographic camera`

Forbidden to consider: perspective distortion on tiles, lighting from different sides on different buildings, team colours that differ only by hue, text baked into building sprites.

## 5. Terminal or OS-style diegetic UI (hacking, puzzle, narrative)

- **Pillars:** the screen is a machine in the world; every element looks like it was rendered by that machine; restraint is the style.
- **Projection:** flat 2D, one monospaced font everywhere, character grid (for example 8x16 px cells).
- **Light:** none; glow and scanlines come from the tech artist's post effect, kept subtle.
- **Note:** amber phosphor is chosen here because green-on-black is the cliché. Keep long reading text off pure saturated colour, or offer a high-legibility mode.

| Token | HEX | Use |
|---|---|---|
| bgPrimary | #0D0B08 | screen |
| bgElevated | #17130D | windows |
| surfaceBorder | #4A3A1E | window frames |
| textPrimary | #FFB547 | text (amber phosphor) |
| textMuted | #B8833A | secondary |
| accentPrimary | #FFD27A | cursor, highlights |
| accentSecondary | #7FD1C7 | links, system messages |
| stateSuccess | #A8D672 | access granted |
| stateWarning | #FFD27A | warning |
| stateDanger | #FF6A4D | errors, intrusion |
| shadowTint | #000000 | shadows (the one place black is right) |
| focusRing | #FFE3A8 | focus (inverted block) |

`STYLE_TOKEN_BLOCK`: `retro computer terminal interface, amber phosphor monochrome on warm black, monospaced bitmap font on a strict character grid, thin box-drawing borders, subtle scanlines and soft phosphor glow, minimal flat layout, no gradients, no 3D bevels, diegetic in-world screen, high legibility, generous line spacing, solid amber cursor block, front-on flat view`

Forbidden to consider: rounded SaaS cards, emoji icons, proportional fonts, chromatic aberration on text, glow strong enough to blur letters.

## 6. Neon arcade or cyberpunk (the one place neon is allowed)

- **Pillars:** dark city, light as the material; one hero colour per faction; motion leaves trails.
- **Projection:** any; often top-down or side view for arcade, perspective for 3D.
- **Light:** emissive sources only; ambient deep blue-black; bloom reserved for the focus tier.
- **Outline:** glowing hairline on interactive objects only.

| Token | HEX | Use |
|---|---|---|
| bgPrimary | #0B0D1A | UI ground |
| bgElevated | #151933 | panels |
| surfaceBorder | #2E3566 | borders |
| textPrimary | #EAF0FF | text |
| textMuted | #9AA3C7 | secondary |
| accentPrimary | #FF3EA5 | player, primary action |
| accentSecondary | #2DE2E6 | allies, info |
| stateSuccess | #3CF29C | success |
| stateWarning | #FFD23F | warning |
| stateDanger | #FF4D4D | danger |
| shadowTint | #05060D | shadows |
| focusRing | #2DE2E6 | focus |
| envFar | #1A1F3D | far buildings |
| envMid | #262C57 | mid buildings |
| envNear | #3A3170 | street level |

`STYLE_TOKEN_BLOCK`: `neon arcade cyberpunk, deep blue-black night city, hot magenta and electric cyan emissive light as the main color source, wet reflective surfaces, clean geometric silhouettes, thin glowing edge lines on interactive objects, controlled bloom, sharp readable shapes, light rain haze, deep shadows tinted indigo, no clutter, top-down view`

Forbidden to consider: bloom on text, more than two neon hues on screen at once (plus warning and danger), purple gradient backgrounds behind gameplay, magenta used for both player and enemies.
