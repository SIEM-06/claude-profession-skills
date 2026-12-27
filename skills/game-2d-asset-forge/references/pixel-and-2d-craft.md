# Pixel and 2D craft

The rules behind the SKILL.md summary, with the reasons, so you can judge exceptions.

## Building a colour ramp

A ramp is the 3 to 5 shades used to shade one material. Build it from the art bible's colour as the base:

1. Put the bible colour in the middle.
2. Each step darker: lower lightness by about 10 to 15 points, rotate hue 10 to 20 degrees toward blue or purple (toward red-purple for warm materials like skin and wood), and raise saturation a little, except at the darkest step where saturation drops again.
3. Each step lighter: raise lightness, rotate hue 10 to 20 degrees toward yellow, lower saturation slightly at the top.
4. Share ramps: the darkest shade of the grass ramp can be the shadow shade of the stone ramp. Fewer total colours is more cohesive.

Why: real shadows are lit by the sky (blue) and real highlights by the sun (warm). Shading by adding black makes colours muddy and grey, the most common beginner tell.

Example from a sage green base (HSL): shadow 2 `hsl(180 30% 22%)`, shadow 1 `hsl(165 34% 36%)`, base `hsl(150 30% 52%)`, light `hsl(133 34% 70%)`, highlight `hsl(116 30% 87%)`. Each step moves the hue 15 to 17 degrees: toward blue going down, toward yellow going up.

## Mixels and why one density matters

A mixel is a pixel of a different size from its neighbours: a sprite drawn at 16x16 shown next to one drawn at 32x32 and scaled down, or a sprite scaled by 1.5x. The eye reads the grid as the style; breaking it looks like a mistake even to people who cannot name it. Fixes:

- Draw everything for the same base resolution.
- Scale the whole game by a whole number (the viewport method), not individual sprites.
- If an object must be bigger, draw it bigger, do not scale it.
- Rotation: draw the rotated frames (8 directions for top-down) or rotate in steps that keep the grid (90 degrees); free rotation is only acceptable for fast-moving particles.
- Text: a pixel font at its design size or a whole multiple, on the same grid.

## Lines and curves

- **Jaggies:** irregular steps on a curve (1, 3, 1, 2). Use steady progressions (3, 2, 1, 1, 2, 3) so curves read smooth.
- **Doubles:** a line two pixels thick where it should be one, usually at corners. Remove the extra pixel.
- **Sel-out (selective outline):** the outline takes the darker shade of the fill colour on the lit side and the darkest shade or `shadowTint` on the shadowed side and against the background. It softens the sprite while keeping the silhouette.
- **Pillow shading:** shading that darkens toward every edge regardless of light. Shade from the bible's light direction instead.
- **Banding:** parallel stripes of shades that follow the outline, making the form look flat. Break bands with cluster shapes that follow the form.

## Readability at gameplay size

Always judge an asset at the size and speed the player sees it, on the actual background:

- Preview at 1x and the game's scale, not only zoomed.
- Put the sprite on the darkest and lightest backgrounds of the level.
- Squint test or blur test: blur the screenshot; the player and threats should still stand out.
- Motion test: an animation that looks fine frame by frame can pop or slide at speed; watch it looping in the game.

## Animation principles that matter most in games

- **Anticipation** gives the player time to react to enemy attacks. Enemy wind-ups are gameplay, not decoration: 0.3 to 0.6 s for a telegraph the player should dodge.
- **Holds on impact** (2 to 4 frames, or one frame plus hit-stop from the tech artist) sell weight.
- **Smear frames:** a single stretched frame during a fast swing reads as motion blur.
- **Arcs:** limbs and weapons move on arcs, not straight lines.
- **Overlap and follow-through:** hair, capes, tails settle after the body stops.
- **Constant contact:** feet that should be planted do not slide; match stride to movement speed.
- **Readable first frame:** the first frame of an attack should already say "attack", in case the animation is interrupted or the player only sees a glimpse.

## Sprite sheet layout

- One animation per row, or one strip per animation; uniform cell size per sheet.
- Leave the cell size a little larger than the largest frame (for swings and effects) rather than per-frame trimming, unless a packer with per-frame offsets is used.
- Keep 1 to 2 px of transparent padding between cells if the engine samples with any filtering or mipmaps, to avoid bleeding.
- Name files `<entity>_<animation>.png` and frames `<entity>_<animation>_<index>` (zero-based); the manifest id matches the base name.

## Isometric specifics

- 2:1 dimetric: lines step 2 pixels across for 1 down. A tile of 64x32 has a diamond top; walls rise vertically.
- All objects lit from the same side; the bible fixes which.
- Sorting: draw by the y of the base (the bottom point), not the sprite's top; give each sprite its base pivot.
- Tall objects that the player can walk behind need either splitting into layers or a cut-away (fade) when the player is behind them.

## Vector and painted styles

- Stroke weight is a style decision: write it as a fraction of asset height (for example 1/32) so large and small assets match.
- Shading in 2 to 3 flat shapes (base, shadow, highlight), aligned with the bible's light.
- Texture overlays (paper, brush) at a fixed scale in screen or world space for all assets, not scaled with each sprite.
- When rasterising vector art for a game, export at the exact display size or twice it with mipmaps; never let the engine scale a small export up.
