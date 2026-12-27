# GLB hattı: normalleştir, yedeğe düş, kaydet

Her dış model tek bir sarmalayıcıdan geçer; böylece Meshy, Tripo, Sketchfab ya da Blender'dan gelen bir model aynı boyda, yere basarak, öne bakarak ve gölgeleri ayarlanmış olarak sahneye iner, dosya henüz yoksa da oyun çalışmaya devam eder.

## Sarmalayıcı sırasıyla ne yapar

1. Dosyayı yükler; başarısız olursa prosedürel yedeği döndürür ve tek satır log bırakır.
2. Modeli motorun ileri yönüne çevirir (glTF modelleri +Z'ye bakar).
3. Döndürmeden sonra sınırlayıcı kutuyu ölçer.
4. Yükseklik (Y uzunluğu) metre cinsinden hedef boya eşit olacak şekilde düzgün (uniform) ölçekler.
5. X ve Z'de ortalar; en alçak nokta y = 0'da olacak şekilde taşır.
6. Modeli bir üst node'un altına koyar; böylece oyun kodu üst node'u hareket ettirir ve pivot ayaklarda kalır.
7. Gölge düşürme ve almayı ayarlar; istenirse materyalleri projeninkilerle değiştirir.
8. Üçgenleri sayar ve bütçe aşılırsa uyarır.

## Three.js (r18x, ES modülleri)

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

Kullanım:

```ts
const barrel = await loadModel("assets/models/prop_barrel.glb", { targetHeight: 0.9, triBudget: 2000 }, makeProceduralBarrel);
barrel.position.set(3, 0, -2);
scene.add(barrel);
```

Sıkıştırılmış dosyalar: GLB Draco ya da meshopt sıkıştırması kullanıyorsa (örneğin `gltf-transform optimize` sonrasında) `DRACOLoader` (`loader.setDRACOLoader(...)`) ya da `MeshoptDecoder` (`loader.setMeshoptDecoder(...)`) ekle, KTX2 dokular için de `KTX2Loader`. Skinned ya da animasyonlu modeller: `gltf.animations` değerini sakla ve normalleştirilmiş model üzerinde bir `AnimationMixer` oluştur; düzgün ölçekleme skinning'i bozmaz.

React Three Fiber: aynı fonksiyon `useGLTF(url).scene` üzerinde de çalışır (birden fazla kez kullanılan skinned modelleri `SkeletonUtils.clone` ile klonla); bileşeni yedek olarak prosedürel modeli gösteren bir `<Suspense>` ile ve dosya eksik olduğunda prosedürel modeli render eden bir error boundary ile sar.

## Godot 4

İçe aktarılan GLB dosyaları `PackedScene` olur. İçe aktarma seçeneklerini her dosya için bir kez Import panelinden (ya da bir `.import` hazır ayarıyla) belirle: Root Scale, "Apply Root Scale", LOD üretimi, gölge mesh'leri ve fizik şekilleri. Çalışma zamanında normalleştirme:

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

Modelin kendi transform'u da hesaba katılır, dolayısıyla AABB pivotun uzayındadır. Gölgeler: `GeometryInstance3D.cast_shadow` varsayılan olarak açıktır; küçük prop'larda kapat. glTF'den gelen Godot karakterleri +Z'ye bakar; oyun kodu -Z boyunca hareket ediyorsa (`-basis.z`) modeli 180 derece döndür (`yaw_deg = 180`) ya da `look_at(target, Vector3.UP, true)` kullan.

## Unity (glTFast)

`com.unity.cloud.gltfast` paketini (Unity'nin glTF içe aktarıcısı) kur. `Assets/` altındaki dosyalar otomatik olarak prefab olarak içe aktarılır; çalışma zamanında `GltfImport` kullan. Renderer sınırlarıyla normalleştir:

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

Renderer sınırları dünya uzayındadır ve mesh'ler için bir kare sonra doğrudur; `SkinnedMeshRenderer` için `skinnedMesh.sharedMesh.RecalculateBounds()` çağır ya da model bind pozundaysa `localBounds` kullan. İçe aktarılan glTF materyalleri URP Lit'e eşlenir; sanat kitabı toon shading istiyorsa bunları projenin materyalleriyle değiştir.

## Kullanmadan önce bir GLB'yi incelemek

`npx @gltf-transform/cli inspect model.glb` mesh'leri, üçgen sayılarını, dokuları ve boyutlarını, kullanılan uzantıları listeler. İşe yarayan düzeltmeler:

- `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress ktx2` (web teslimi)
- `gltf-transform resize in.glb out.glb --width 1024 --height 1024` (üreticilerden gelen, çoğu zaman 2k ile 8k arası aşırı büyük dokular)
- `gltf-transform weld` ve `simplify` (üçgen azaltma; sonrasında silueti kontrol et)

## Sık görülen belirtiler ve nedenleri

| Belirti | Olası neden | Çözüm |
|---|---|---|
| Model minicik ya da devasa | cm ya da rastgele birimlerle dışa aktarılmış | sarmalayıcı hedef boya ölçekler |
| Havada duruyor ya da gömülmüş | pivot tabanda değil | sarmalayıcı en düşük y'yi 0'a taşır |
| Arkasını dönmüş | motorun ileri yönü farklı | `faceYawDeg` / `yaw_deg` 180 |
| Her yer simsiyah | ışık ya da ortam yok, veya ters normaller | ışık düzenini ekle; Blender'da normalleri yeniden hesapla |
| Plastik gibi görünüyor | her yerde varsayılan roughness 0.5 | materyal sınıfına göre kalibre et |
| Dokuya pişmiş gölgeler gerçek gölgelerle çakışıyor | üretici ışığı dokuya pişirmiş | düz ışık prompt'uyla yeniden üret ya da dokudan ışığı temizle (delight) |
| Metal gri ve donuk görünüyor | ortam haritası yok | bir ortam ekle (Three.js'te PMREM, Godot'da sky, Unity'de reflection probe) |
| Model ilk göründüğünde takılma | ilk kullanımda derlenen shader'lar, devasa dokular | önceden ısıt (Three.js `renderer.compileAsync`), dokuları küçült |
