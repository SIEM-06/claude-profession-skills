# Materials, lighting and performance recipes

## Three.js lighting rig (WebGLRenderer; the same lights work with WebGPURenderer)

```ts
// src/three/lightingRig.ts
import * as THREE from "three";
import { color } from "../config/artTokens";

export interface RigOptions {
  keyColor?: string;        // warm sun by default
  skyColor?: string;
  groundColor?: string;
  areaSize?: number;        // metres covered by the shadow camera
  keyAzimuthDeg?: number;   // from the art bible; 135 = from the front-left (camera side) when the camera looks down -Z
  keyElevationDeg?: number;
}

export function createLightingRig(scene: THREE.Scene, renderer: THREE.WebGLRenderer, o: RigOptions = {}) {
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; // or AgXToneMapping; pick one and keep it
  renderer.toneMappingExposure = 1.0;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const area = o.areaSize ?? 30;
  const az = THREE.MathUtils.degToRad(o.keyAzimuthDeg ?? 135);
  const el = THREE.MathUtils.degToRad(o.keyElevationDeg ?? 45);

  const key = new THREE.DirectionalLight(o.keyColor ?? "#FFE6C7", 2.5);
  key.position.set(Math.cos(az) * Math.cos(el), Math.sin(el), Math.sin(az) * Math.cos(el)).multiplyScalar(area);
  key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048);
  const cam = key.shadow.camera;
  cam.left = cam.bottom = -area / 2;
  cam.right = cam.top = area / 2;
  cam.near = 0.5;
  cam.far = area * 3;
  key.shadow.bias = -0.0005;
  key.shadow.normalBias = 0.03;
  scene.add(key, key.target);

  // Coloured fill: sky above, bounce below. The shadow tint comes from the art bible.
  const fill = new THREE.HemisphereLight(o.skyColor ?? "#BFD9FF", o.groundColor ?? color.shadowTint, 0.9);
  scene.add(fill);

  // Rim from behind and opposite the key, to separate actors from the background.
  const rim = new THREE.DirectionalLight("#FFFFFF", 0.6);
  rim.position.set(-key.position.x, key.position.y * 0.6, -key.position.z);
  scene.add(rim);

  scene.fog = new THREE.Fog(color.envFar, area * 0.6, area * 2.5);
  return { key, fill, rim };
}
```

Tune by looking, in this order: exposure, key intensity, fill intensity (shadows should be readable, not black), rim. Move the shadow camera with the player for large levels (`key.position` and `key.target` follow the player, snapped to shadow-map texels to avoid shimmering).

Environment for metals and glossy surfaces: `scene.environment = pmremGenerator.fromScene(new RoomEnvironment(), 0.04).texture` (from `three/addons/environments/RoomEnvironment.js`), or an HDR loaded through `HDRLoader` / `RGBELoader` depending on version, prefiltered with `PMREMGenerator`. Without an environment, metalness 1 looks dark.

WebGPURenderer: post-processing moved to node-based `RenderPipeline` (called `PostProcessing` before r183), and custom materials use TSL. Lights, shadows and the loader wrapper are the same. That is the tech artist's area.

## Materials in Three.js

```ts
// Shared, calibrated materials; create once, reuse everywhere.
import * as THREE from "three";
import { color } from "../config/artTokens";

export const mats = {
  stone: new THREE.MeshStandardMaterial({ color: color.envMid, roughness: 0.9, metalness: 0 }),
  paintedWood: new THREE.MeshStandardMaterial({ color: color.envNear, roughness: 0.55, metalness: 0 }),
  wornMetal: new THREE.MeshStandardMaterial({ color: "#8A8F96", roughness: 0.35, metalness: 1 }),
  focusGlow: new THREE.MeshStandardMaterial({ color: color.accentPrimary, emissive: color.accentPrimary, emissiveIntensity: 1.5, roughness: 0.4 }),
  lowPolyFlat: new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.8 }),
};

// Toon look: MeshToonMaterial with a 3- to 4-step gradient map (nearest filtered)
export function toonMaterial(base: string, steps = [0.35, 0.7, 1.0]): THREE.MeshToonMaterial {
  const data = new Uint8Array(steps.map((s) => Math.round(s * 255)));
  const ramp = new THREE.DataTexture(data, steps.length, 1, THREE.RedFormat);
  ramp.minFilter = ramp.magFilter = THREE.NearestFilter;
  ramp.needsUpdate = true;
  return new THREE.MeshToonMaterial({ color: base, gradientMap: ramp });
}
```

## Godot 4 lighting

- `DirectionalLight3D`: rotation from the bible (for example `rotation_degrees = Vector3(-45, -135, 0)`), `shadow_enabled = true`, `directional_shadow_mode = SHADOW_PARALLEL_4_SPLITS` for large open areas or `SHADOW_ORTHOGONAL` for small arenas, `directional_shadow_max_distance` just beyond what the camera sees (smaller is sharper).
- `WorldEnvironment` with an `Environment`: background Sky (`ProceduralSkyMaterial` or `PhysicalSkyMaterial`) or a colour; ambient light from the sky, or a colour tinted toward `SHADOW_TINT`; tone mapping ACES, Filmic or AgX (AgX arrived in Godot 4.4); fog (depth fog, or volumetric fog on Forward+ only); SSAO and glow if the budget allows.
- Materials: `StandardMaterial3D` with roughness and metallic by the table in SKILL.md; `shading_mode = SHADING_MODE_PER_PIXEL`; toon via `diffuse_mode = DIFFUSE_TOON` and `specular_mode = SPECULAR_TOON`, or a custom shader from the tech artist.
- Compatibility renderer (web, old devices) lacks some features (volumetric fog, SDFGI); check the renderer before promising them.

## Unity 6 URP lighting

- One Directional Light (Realtime or Mixed), soft shadows, rotation from the bible; shadow distance and cascades in the URP Asset; depth and normal bias in the light or asset.
- Environment lighting: Lighting window, source Skybox or Gradient (gradient sky, equator, ground from the bible), with the ground colour toward the shadow tint.
- Reflection Probe for metals in interiors.
- Post-processing (tone mapping, colour grading) through a Global Volume; that is the tech artist's area, but set tone mapping before calibrating materials.
- Materials: URP Lit (Smoothness = 1 - roughness; Metallic as in the table), or Simple Lit or Unlit for stylized and mobile.

## Performance

Starting budgets, desktop, adjust for the actual game:

| Item | Budget |
|---|---|
| Draw calls per frame | under about 1000 desktop, 100 to 300 mobile and web |
| Triangles on screen | 1 to 3 million desktop, 100k to 500k mobile and web |
| Texture memory | keep the total within a few hundred MB on desktop; 1k to 2k textures for props |
| Shadow-casting lights | one directional; few or no point light shadows |
| Materials | shared; one per material type, not per object |

How to measure:

- **Three.js:** `renderer.info.render.calls` and `.triangles` each frame; the `stats.js` panel; Spector.js for a frame capture.
- **Godot:** Debugger > Monitors (draw calls, objects, primitives), the Visual Profiler.
- **Unity:** the Stats window, Frame Debugger, Profiler with the Rendering module.

Instancing example (Three.js):

```ts
const trunkGeo = new THREE.CylinderGeometry(0.15, 0.25, 2, 6);
const trunks = new THREE.InstancedMesh(trunkGeo, mats.paintedWood, 500);
const m = new THREE.Matrix4();
for (let i = 0; i < 500; i++) {
  const s = 0.8 + Math.random() * 0.4;
  m.compose(
    new THREE.Vector3((Math.random() - 0.5) * 80, s, (Math.random() - 0.5) * 80),
    new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.random() * Math.PI * 2),
    new THREE.Vector3(s, s, s),
  );
  trunks.setMatrixAt(i, m);
}
trunks.castShadow = true;
scene.add(trunks); // 1 draw call instead of 500
```

Note: the cylinder's origin is its centre, so y = s (half of the 2 m height times scale) puts the base on the ground.
