# Materyal, ışık ve performans tarifleri

## Three.js ışık düzeni (WebGLRenderer; aynı ışıklar WebGPURenderer ile de çalışır)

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

Gözle bakarak şu sırayla ayarla: pozlama, key yoğunluğu, fill yoğunluğu (gölgeler siyah değil okunaklı olmalı), rim. Büyük bölümlerde gölge kamerasını oyuncuyla birlikte taşı (`key.position` ve `key.target` oyuncuyu takip eder; titreşmeyi önlemek için gölge haritası texel'lerine hizalanır).

Metaller ve parlak yüzeyler için ortam: `scene.environment = pmremGenerator.fromScene(new RoomEnvironment(), 0.04).texture` (`three/addons/environments/RoomEnvironment.js` içinden) ya da sürüme göre `HDRLoader` / `RGBELoader` ile yüklenip `PMREMGenerator` ile önceden filtrelenmiş bir HDR. Ortam olmadan metalness 1 karanlık görünür.

WebGPURenderer: post-processing, node tabanlı `RenderPipeline` yapısına taşındı (r183 öncesinde adı `PostProcessing` idi) ve özel materyaller TSL kullanır. Işıklar, gölgeler ve yükleyici sarmalayıcı aynıdır. Orası teknik sanatçının alanı.

## Three.js'te materyaller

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

## Godot 4 ışıklandırması

- `DirectionalLight3D`: dönüş sanat kitabından (örneğin `rotation_degrees = Vector3(-45, -135, 0)`), `shadow_enabled = true`, büyük açık alanlar için `directional_shadow_mode = SHADOW_PARALLEL_4_SPLITS` ya da küçük arenalar için `SHADOW_ORTHOGONAL`, `directional_shadow_max_distance` kameranın gördüğünün hemen ötesinde (küçüldükçe daha keskin).
- Bir `Environment` ile `WorldEnvironment`: arka plan Sky (`ProceduralSkyMaterial` ya da `PhysicalSkyMaterial`) veya bir renk; ortam ışığı gökyüzünden ya da `SHADOW_TINT` yönüne kaydırılmış bir renkten; tone mapping ACES, Filmic ya da AgX (AgX, Godot 4.4 ile geldi); sis (derinlik sisi, ya da yalnızca Forward+ üzerinde volumetrik sis); bütçe izin verirse SSAO ve glow.
- Materyaller: SKILL.md'deki tabloya göre roughness ve metallic değerleriyle `StandardMaterial3D`; `shading_mode = SHADING_MODE_PER_PIXEL`; toon için `diffuse_mode = DIFFUSE_TOON` ve `specular_mode = SPECULAR_TOON`, ya da teknik sanatçıdan özel bir shader.
- Compatibility renderer'da (web, eski cihazlar) bazı özellikler yoktur (volumetrik sis, SDFGI); bunları vaat etmeden önce renderer'ı kontrol et.

## Unity 6 URP ışıklandırması

- Tek bir Directional Light (Realtime ya da Mixed), yumuşak gölgeler, dönüş sanat kitabından; gölge mesafesi ve cascade'ler URP Asset'te; depth ve normal bias ışıkta ya da asset'te.
- Ortam ışığı: Lighting penceresi, kaynak Skybox ya da Gradient (gökyüzü, ekvator ve zemin renkleri sanat kitabından), zemin rengi gölge tonuna doğru.
- İç mekânlardaki metaller için Reflection Probe.
- Post-processing (tone mapping, renk derecelendirme) bir Global Volume üzerinden; orası teknik sanatçının alanı, ama materyalleri kalibre etmeden önce tone mapping'i ayarla.
- Materyaller: URP Lit (Smoothness = 1 - roughness; Metallic tablodaki gibi), ya da stilize ve mobil için Simple Lit veya Unlit.

## Performans

Başlangıç bütçeleri, masaüstü; gerçek oyuna göre ayarla:

| Kalem | Bütçe |
|---|---|
| Kare başına draw call | masaüstünde yaklaşık 1000'in altı, mobil ve webde 100 ile 300 |
| Ekrandaki üçgenler | masaüstünde 1 ile 3 milyon, mobil ve webde 100k ile 500k |
| Doku belleği | masaüstünde toplamı birkaç yüz MB içinde tut; prop'lar için 1k ile 2k dokular |
| Gölge düşüren ışıklar | bir directional; point light gölgesi ya az ya hiç |
| Materyaller | paylaşılır; nesne başına değil, materyal türü başına bir tane |

Nasıl ölçülür:

- **Three.js:** her karede `renderer.info.render.calls` ve `.triangles`; `stats.js` paneli; kare yakalamak için Spector.js.
- **Godot:** Debugger > Monitors (draw call'lar, nesneler, primitifler), Visual Profiler.
- **Unity:** Stats penceresi, Frame Debugger, Rendering modülüyle Profiler.

Instancing örneği (Three.js):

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

Not: silindirin orijini merkezidir, bu yüzden y = s (2 m yüksekliğin yarısı çarpı ölçek) tabanı yere oturtur.
