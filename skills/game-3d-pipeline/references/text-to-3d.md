# Text-to-3D and image-to-3D prompts

How to ask generators for models that survive import, and what to expect from them. Tool details were checked in December 2026 (Meshy API documentation); re-check parameters before relying on them, because these services change models every few months.

## What makes a generated model usable

Ask for, every time:

- **One object**, isolated, centred, complete, nothing cropped, no base, pedestal or ground plane, no floating debris.
- **Characters in a symmetrical A-pose** (arms about 45 degrees down) or T-pose, standing straight, feet slightly apart, hands open, for clean auto-rigging. A-pose deforms shoulders better.
- **Flat, even lighting in the texture:** "flat diffuse albedo, evenly lit, no baked shadows, no baked highlights, no ambient occlusion in the colour texture". Baked light fights the engine's real lights and shadows.
- **Chunky, readable geometry:** "solid watertight mesh, clean low-to-mid poly silhouette, no paper-thin parts". Thin cloth, hair strands, chains and foliage cards come out broken.
- **The art bible's `STYLE_TOKEN_BLOCK`**, adapted: remove 2D-only words (pixel, sprite, brushwork on paper) and keep palette, shape language, finish.

Avoid: scenes (generators make one object), text and logos on the model, transparent or glass parts, interlocking parts that must move separately (generate them separately).

## Image-to-3D usually beats text-to-3D

For consistency with the 2D art and between assets, the stronger route is: generate or draw a clean front view (or front, side and back views) with the 2D skill's isolation rules, then feed it to image-to-3D. The image fixes the design; the 3D tool only has to add depth. Multi-view input, where supported, reduces invented backs.

## Meshy (API v2, December 2026)

Text-to-3D is two steps on `POST /openapi/v2/text-to-3d`:

1. `mode: "preview"`: untextured mesh. Key fields:
   - `prompt`: at most 800 characters (longer returns an error)
   - `ai_model`: `meshy-7.1` or `latest` (= 7.1) for best quality; `meshy-6` and `meshy-6-lite` cheaper; `meshy-7` is deprecated for 3D generation and retires on 31 December 2026
   - `model_type: "smart-topology"` with `ai_model: "meshy-t2.5"` for game-ready triangle topology at a set budget (`target_polycount` 100 to 30000, default 15000); the older `lowpoly` model type was retired in October 2026
   - `topology`: `triangle` (default) or `quad` (quad is not available with smart topology)
   - `should_remesh` with `target_polycount` (100 to 300000) for the standard models
   - `pose_mode`: `a-pose`, `t-pose` or empty
   - `geometry_resolution`: `standard`, `2k` or `4k` (higher needs 7.1)
2. `mode: "refine"` with `preview_task_id`: adds textures. `texture_prompt` (also at most 800 characters) can describe surfaces separately; `texture_resolution` `2k` (default), `4k` or `8k`; ask for PBR maps if offered.
3. `target_formats`: request `glb` (also `fbx`, `obj`, `usdz`, `stl`, `3mf`).

Deprecated fields to leave out: `art_style`, `symmetry_mode`, `is_a_t_pose`, `ultra_mode`, `hd_texture`. Meshy also offers image-to-3D, auto-rigging and a library of animations for humanoids.

Texture size: 2k is plenty for most game props; 8k textures waste memory and download size. Resize after download if needed.

## Tripo and Rodin

Both offer text-to-3D and image-to-3D with game-oriented options (polygon budgets, quad or triangle topology, PBR textures, rigging on some plans). Use the same prompt rules. Check the current model names, limits and licence terms in their documentation; they were not verified for this file.

## Prompt template

```text
[object type], [key shape description: proportions, silhouette, main parts], [materials named simply],
[pose for characters: symmetrical A-pose, standing straight], single isolated object, centered,
no base, no ground plane, solid watertight mesh, chunky readable forms, no thin parts,
flat diffuse albedo, evenly lit, no baked shadows or highlights, [adapted STYLE_TOKEN_BLOCK]
```

Example, prop:

```text
stylized wooden barrel with three thick iron bands, slightly bulging middle, chunky planks with
softly beveled edges, single isolated object, centered, no base, no ground plane, solid watertight
mesh, chunky readable forms, flat diffuse albedo, evenly lit, no baked shadows or highlights,
stylized low-poly, faceted forms, warm terracotta and muted teal palette, clean solid colors
```

Example, character for rigging:

```text
stocky dwarf blacksmith, broad shoulders, short legs, large hands, leather apron over a simple
tunic, thick braided beard kept close to the chest, symmetrical A-pose, standing straight, feet
apart, hands open, single isolated character, centered, no base, solid watertight mesh, no thin
strands, flat diffuse albedo, evenly lit, no baked shadows, stylized low-poly, chunky readable
silhouette, warm ochre and slate palette
```

Notes: beard "kept close to the chest" and "no thin strands" avoid geometry that breaks when rigged; "hands open" helps finger rigging.

## After generation: the checklist

1. Inspect: `npx @gltf-transform/cli inspect model.glb` (triangles, texture sizes).
2. Scale, pivot, forward: handled by the loader wrapper ([glb-pipeline.md](glb-pipeline.md)).
3. Triangles over budget: regenerate with smart topology or a lower `target_polycount`, or simplify and check the silhouette.
4. Baked lighting visible in the colour texture: regenerate with stronger flat-lighting wording, or paint it out.
5. Characters: rig (Meshy, Mixamo, or Blender), test the extreme poses (arms up, crouch) for tearing.
6. Record prompt, tool, model version, polycount and licence in the manifest entry.

## Rights and disclosure

Read the generator's terms for commercial use (free tiers often restrict it or require attribution). Steam's content survey asks about AI-generated content that players see; the user decides what to declare. Never generate a model of a trademarked character, vehicle or product design.
