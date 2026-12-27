# GLB pipeline: normalise, fall back, register

Every external model passes through one wrapper, so a model from Meshy, Tripo, Sketchfab or Blender lands at the same height, on the ground, facing forward, with shadows set, and the game keeps running if the file is not there yet.

## What the wrapper does, in order

1. Load the file; on failure, return the procedural fallback and log one line.
2. Turn it to face the engine's forward (glTF models face +Z).
3. Measure the bounding box after rotation.
4. Scale uniformly so the height (Y extent) equals the target height in metres.
5. Centre on X and Z; move so the lowest point is at y = 0.
6. Put it under a parent node, so gameplay code moves the parent and the pivot stays at the feet.
7. Set shadow casting and receiving; optionally override materials with the project's.
8. Count triangles and warn above the budget.

## Three.js (r18x, ES modules)

```ts
// src/three/loadModel.ts
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";

export interface ModelOptions {
  targetHeight: number;           // metres
  triBudget?: number;
  faceYawDeg?: number;            // extra turn if the model's front is not +Z
  castShadow?: boolean;
  receiveShadow?: boolean;
  materialOverride?: (mesh: THREE.Mesh) => THREE.Material | THREE.Material[] | null;
}

/** Normalises any Object3D in place and returns a parent whose origin is the bottom-centre pivot. */
export function normalizeModel(model: THREE.Object3D, opts: ModelOptions): THREE.Group {
  if (opts.faceYawDeg) model.rotation.y = THREE.MathUtils.degToRad(opts.faceYawDeg);
  model.updateMatrixWorld(true);

  const box = new THREE.Box3().setFromObject(model);
  const size = box.getSize(new THREE.Vector3());
  if (size.y <= 0) throw new Error("model has no height");
  const s = opts.targetHeight / size.y;
  model.scale.multiplyScalar(s);
  model.updateMatrixWorld(true);

  box.setFromObject(model);
  const center = box.getCenter(new THREE.Vector3());
  model.position.x -= center.x;
  model.position.z -= center.z;
  model.position.y -= box.min.y;

  let tris = 0;
  model.traverse((o) => {
    const mesh = o as THREE.Mesh;
    if (!mesh.isMesh) return;
    mesh.castShadow = opts.castShadow ?? true;
    mesh.receiveShadow = opts.receiveShadow ?? true;
    const g = mesh.geometry;
    tris += (g.index ? g.index.count : g.attributes.position.count) / 3;
    const m = opts.materialOverride?.(mesh);
    if (m) mesh.material = m;
  });
  if (opts.triBudget && tris > opts.triBudget) {
    console.warn(`model has ${Math.round(tris)} triangles, budget ${opts.triBudget}`);
  }

  const pivot = new THREE.Group();
  pivot.add(model);
  pivot.userData.triangles = Math.round(tris);
  return pivot;
}

const loader = new GLTFLoader();

/** Loads a GLB with fallback. The fallback builder must return a model of the same target height. */
export async function loadModel(url: string, opts: ModelOptions, fallback: () => THREE.Object3D): Promise<THREE.Group> {
  try {
    const gltf = await loader.loadAsync(url);
    return normalizeModel(gltf.scene, opts);
  } catch {
    console.info(`${url} missing or invalid, using procedural fallback`);
    return normalizeModel(fallback(), opts);
  }
}
```

Usage:

```ts
const barrel = await loadModel("assets/models/prop_barrel.glb", { targetHeight: 0.9, triBudget: 2000 }, makeProceduralBarrel);
barrel.position.set(3, 0, -2);
scene.add(barrel);
```

Compressed files: if the GLB uses Draco or meshopt compression (for example after `gltf-transform optimize`), attach `DRACOLoader` (`loader.setDRACOLoader(...)`) or `MeshoptDecoder` (`loader.setMeshoptDecoder(...)`), and `KTX2Loader` for KTX2 textures. Skinned or animated models: keep `gltf.animations` and create an `AnimationMixer` on the normalised model; uniform scaling does not break skinning.

React Three Fiber: the same function works on `useGLTF(url).scene` (clone it with `SkeletonUtils.clone` for skinned models used more than once); wrap the component in `<Suspense>` with the procedural model as the fallback, and an error boundary that renders the procedural model when the file is missing.

## Godot 4

Imported GLB files become `PackedScene`s. Set import options once per file in the Import dock (or with a `.import` preset): Root Scale, "Apply Root Scale", generate LODs, shadow meshes, and physics shapes. Runtime normalisation:

```gdscript
# res://three_d/model_loader.gd
class_name ModelLoader
extends RefCounted

## Returns a Node3D whose origin is the bottom-centre pivot of the model.
static func load_model(path: String, target_height: float, fallback: Callable, yaw_deg := 0.0) -> Node3D:
	var model: Node3D
	if ResourceLoader.exists(path):
		model = (load(path) as PackedScene).instantiate()
	else:
		print_rich("[color=yellow]%s missing, using procedural fallback[/color]" % path)
		model = fallback.call()
	return normalize(model, target_height, yaw_deg)


static func normalize(model: Node3D, target_height: float, yaw_deg := 0.0) -> Node3D:
	model.rotation_degrees.y = yaw_deg
	var aabb := _local_aabb(model)
	if aabb.size.y <= 0.0:
		push_warning("model has no height")
		return model
	var s := target_height / aabb.size.y
	model.scale = Vector3.ONE * s
	aabb = _local_aabb(model)
	var center := aabb.get_center()
	model.position -= Vector3(center.x, aabb.position.y, center.z)
	var pivot := Node3D.new()
	pivot.name = "%sPivot" % model.name
	pivot.add_child(model)
	return pivot


## AABB of all VisualInstance3D descendants, in the model's parent space (works before the node is in the tree).
static func _local_aabb(model: Node3D) -> AABB:
	var result := AABB()
	var first := true
	for vi in _visuals(model):
		var xf := _transform_to(model, vi)
		var box: AABB = xf * vi.get_aabb()
		if first:
			result = box
			first = false
		else:
			result = result.merge(box)
	return result


static func _transform_to(root: Node3D, node: Node3D) -> Transform3D:
	var xf := Transform3D.IDENTITY
	var n: Node = node
	while n != null:
		if n is Node3D:
			xf = (n as Node3D).transform * xf
		if n == root:
			break
		n = n.get_parent()
	return xf


static func _visuals(node: Node) -> Array[VisualInstance3D]:
	var out: Array[VisualInstance3D] = []
	if node is VisualInstance3D:
		out.append(node)
	for child in node.get_children():
		out.append_array(_visuals(child))
	return out
```

The model's own transform is included, so the AABB is in the pivot's space. Shadows: `GeometryInstance3D.cast_shadow` defaults to on; turn it off for small props. Godot characters from glTF face +Z; if gameplay code moves along -Z (`-basis.z`), turn the model 180 degrees (`yaw_deg = 180`) or use `look_at(target, Vector3.UP, true)`.

## Unity (glTFast)

Install `com.unity.cloud.gltfast` (Unity's glTF importer). Files under `Assets/` import as prefabs automatically; at runtime use `GltfImport`. Normalise with renderer bounds:

```csharp
// Assets/Scripts/ThreeD/ModelNormalizer.cs
using UnityEngine;

public static class ModelNormalizer
{
    /// Wraps the model in a pivot at its bottom-centre and scales it to targetHeight metres.
    public static Transform Normalize(GameObject model, float targetHeight, float yawDeg = 0f)
    {
        model.transform.localRotation = Quaternion.Euler(0f, yawDeg, 0f);
        var renderers = model.GetComponentsInChildren<Renderer>();
        if (renderers.Length == 0) return model.transform;

        Bounds b = renderers[0].bounds;
        foreach (var r in renderers) b.Encapsulate(r.bounds);
        float s = targetHeight / Mathf.Max(b.size.y, 1e-4f);
        model.transform.localScale *= s;

        b = renderers[0].bounds;
        foreach (var r in renderers) b.Encapsulate(r.bounds);
        var pivot = new GameObject(model.name + "Pivot").transform;
        pivot.position = new Vector3(b.center.x, b.min.y, b.center.z);
        model.transform.SetParent(pivot, true);

        foreach (var r in renderers)
        {
            r.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.On;
            r.receiveShadows = true;
        }
        return pivot;
    }
}
```

Renderer bounds are world-space and are correct for meshes after a frame; for `SkinnedMeshRenderer` call `skinnedMesh.sharedMesh.RecalculateBounds()` or use `localBounds` if the model is in a bind pose. Imported glTF materials map to URP Lit; replace them with the project's materials if the bible asks for toon shading.

## Inspecting a GLB before using it

`npx @gltf-transform/cli inspect model.glb` prints meshes, triangle counts, textures and sizes, and extensions used. Useful fixes:

- `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress ktx2` (web delivery)
- `gltf-transform resize in.glb out.glb --width 1024 --height 1024` (oversized textures from generators, often 2k to 8k)
- `gltf-transform weld` and `simplify` (reduce triangles; check the silhouette afterwards)

## Common symptoms and causes

| Symptom | Likely cause | Fix |
|---|---|---|
| Model tiny or huge | exported in cm or arbitrary units | the wrapper scales to target height |
| Floating or sunk | pivot not at the base | the wrapper moves min y to 0 |
| Facing backwards | engine forward differs | `faceYawDeg` / `yaw_deg` 180 |
| All black | no lights or environment, or flipped normals | add the rig; recalculate normals in Blender |
| Looks like plastic | default roughness 0.5 everywhere | calibrate by material class |
| Shadows baked into texture clash with real shadows | generator baked lighting | regenerate with flat lighting prompt, or delight the texture |
| Metal looks grey and dull | no environment map | add an environment (PMREM in Three.js, sky in Godot, reflection probe in Unity) |
| Stutter when the model first appears | shaders compiling on first use, huge textures | pre-warm (Three.js `renderer.compileAsync`), resize textures |
