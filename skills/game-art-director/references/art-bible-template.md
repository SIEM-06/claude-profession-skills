# Art bible template

Copy the block below into `docs/art-bible.md` and fill it in. Stay under about 80 lines: other agents read this file on every task, and a long bible gets skimmed. Every line should be a rule someone can check.

The colour table format matters: `scripts/check_art_tokens.py` reads rows of the form `| name | #RRGGBB | ... |`. Keep the semantic name in the first column and the HEX in the second.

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

## Writing good pillars

A pillar is a decision that rules options out. "Beautiful and immersive" rules nothing out. Compare:

| Weak | Strong |
|---|---|
| Atmospheric | Fog hides everything beyond 20 m; only lit objects have saturated colour |
| Cute | All living things are round at the top and have no sharp corners under 90 degrees |
| Retro | Every pixel sits on a 16 px grid at 320x180; no rotation, no sub-pixel movement for sprites |
| Clean UI | No more than three text sizes on any screen; numbers always in the mono font |

## Writing the colour usage rule

Say where the colour may appear and what it must never do. Examples: "accentPrimary: player outline, primary button, selected slot; never on enemies or terrain". "stateDanger: damage numbers and enemy attack telegraphs; never decorative". These usage rules are what keep the 10% focus tier at 10%.
