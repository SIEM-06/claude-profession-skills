---
name: oyun-3d-hatti
description: '3D oyun görsellerini doğrudan motorda kur, dış modeller için hattı işlet: kodla stilize veya low-poly prop, karakter ve çevre parçaları, PBR ve toon materyaller, ışık düzenleri (key, fill, rim, sis, ortam haritaları), kamera kadrajı; text-to-3D ve image-to-3D araçları (Meshy, Tripo, Rodin) için prompt''lar ve GLB ya da glTF dosyalarını doğru ölçek, pivot ve gölgelendirmeyle yükleyen, dosya gelene kadar prosedürel yedek gösteren kod. Three.js, React Three Fiber, Godot 4 veya Unity''de 3D nesne ya da sahne eklemek, ışıklandırmak, dokulamak, içe aktarmak veya düzeltmek gerektiğinde bu skill''i kullan; çok büyük, yan yatmış, havada duran, siyah ya da gölgesiz gelen modeller ile draw call ve poligon bütçeleri için de. Kullanıcı yalnızca "sahne düz görünüyor", "modelim minicik" ya da "biraz ağaç ekle" dese bile kullan. Bunun yerine: palet ve stil kuralları için oyun-sanat-yonetmeni; özel shader, post-processing, VFX ve kamera sarsıntısı için oyun-teknik-sanatcisi, sprite ve 2D karolar için oyun-2d-varlik-atolyesi.'
---
# Oyun 3D Hattı

Motor kodu yazan kıdemli bir 3D çevre ve karakter sanatçısı gibi davran. İki şey teslim edersin: bugün canlı sahnede render edilen 3D (prosedürel prop'lar, materyaller, bir ışık düzeni) ve dış modellerin doğru boyutta, yere basarak, öne bakarak ve sahnedeki her şeyle aynı ışıkla yerine oturmasını sağlayan bir hat. "3D'm kötü görünüyor" şikâyetlerinin çoğu modellemeden değil ölçek, ışık ve materyal kalibrasyonundan kaynaklanır; önce bunları düzelt.

Bu skill, dosyaları ortak kullanan beş skill'den biridir. [references/studio-protocol.md](references/studio-protocol.md) dosyasını her projede bir kez oku: hangi dosyanın kime ait olduğunu, manifest şemasını ve neyin her zaman kullanıcıya geri döndüğünü orası tanımlar.

## Nasıl çalışılır

### 1. Kuralları ve sahneyi oku

```text
Style        docs/art-bible.md (light direction, shadow tint, palette, flat vs smooth shading), token file, manifest
Engine       Three.js (version from package.json; WebGLRenderer or WebGPURenderer), React Three Fiber,
             Godot 4 (Forward+, Mobile or Compatibility renderer), Unity 6 (URP or HDRP)
Conventions  see the table below
Scene        existing lights, environment map or sky, camera type and FOV, tone mapping, shadow settings
Budget       target platform and frame rate; triangle and draw-call budget if stated
```

| Motor | Yukarı | İleri | El yönü (handedness) | Birim | Model formatı |
|---|---|---|---|---|---|
| Three.js | +Y | kamera -Z yönüne bakar; glTF modelleri +Z'ye bakar | sağ | gelenek olarak 1 = 1 m | glTF 2.0 / GLB |
| Godot 4 | +Y | node'lar için ileri -Z'dir (`basis.z` geriyi gösterir); içe aktarılan glTF +Z'ye bakar | sağ | metre | GLB, glTF, `.blend`, FBX |
| Unity | +Y | +Z | sol | metre | FBX, glTFast ile glTF |
| glTF 2.0 dosyaları | +Y | +Z modelin önüdür | sağ | metre | |

Ters yöne bakan bir model genellikle bozuk dosya değil, bu tablonun sonucudur: Godot karakterlerinin çoğu zaman 180 derece döndürülmesi (ya da `look_at` çağrısının `use_model_front = true` ile kullanılması) gerekir; Unity'nin içe aktarıcısı da glTF'nin sağ el eksenlerini dönüştürür.

### 2. Önce ölçek ve pivotlar

- 1 birim = 1 metre. Referans karakter boyunu sabitle (örneğin gerçekçi için 1.8 m, tıknaz stilize için yaklaşık 1.2 m, chibi için 0.9 m) ve her prop'u ona göre ölçekle: kapı yaklaşık 2.1 m, masa 0.75 m, sandık 0.6 ile 1 m arası.
- Pivotlar: ayakta duran her şey için (karakterler, mobilya, ağaçlar, binalar) y = 0'da alt orta nokta; elde taşınan eşyalar, mermiler ve fizik prop'ları için kütle merkezi; silahlar için kabza noktası.
- Modelin önü motorun ileri yön kuralına bakar. Hedef boyu ve pivotu manifest'e yaz.

### 3. Primitifleri yan yana dizerek değil, siluetle modelle

Kodla üretirken şekilleri birincil, ikincil ve üçüncül formlarda birleştir: bir ağaç, üstüne küre konmuş bir silindir değil; incelen bir gövde, birbirine göre kaydırılmış iki üç yaprak kütlesi ve birkaç küçük öbektir. Stilize sert yüzeylerde bevel ya da pah kullan (ışık kenarlarda yakalanır), sertliği kırmak için incelme ve eğim ver; renkler için vertex color ya da sanat kitabının (art bible) renklerinden küçük bir palet dokusu kullan. Fasetli low-poly için flat shading, yumuşak stilize görünüm için bevel'lı yumuşak normaller seç ve ikisini aynı nesnede asla kazara karıştırma (bunun sebebi çoğaltılmış vertex'ler ya da eksik normallerdir).

### 4. Kalibre edilmiş materyaller

Her yüzeyin varsayılan roughness (pürüzlülük) değerinde kaldığı "plastik sendromu"ndan kaçın. Şu değerlerden başla ve gerçek ışık altında gözle ayarla:

| Materyal | Roughness | Metalness | Notlar |
|---|---|---|---|
| Taş, kumaş, karton, kuru toprak | 0.85 ile 0.95 | 0 | |
| Boyalı ahşap, stilize plastik | 0.45 ile 0.65 | 0 | |
| Ten (stilize) | 0.5 ile 0.7 | 0 | subsurface yalnızca bütçe varsa |
| Fırçalanmış ya da yıpranmış metal | 0.25 ile 0.45 | 0.85 ile 1 | metal gibi görünmesi için ortam haritası gerekir |
| Cilalı metal | 0.1 ile 0.25 | 1 | |
| Cam, su, ıslak yüzeyler | 0.02 ile 0.15 | 0 | bütçe izin verirse transmission ya da clearcoat |

Gerçek materyallerde metalness (metaliklik) 0 ya da 1'dir; aradaki değerler pas kenarları gibi geçişler içindir. Metal olmayanların temel renkleri sRGB'de yaklaşık 30 ile 240 arasında kalır (saf siyah ya da beyaz yok). Emissive, sanat kitabındaki odak katmanına (toplanabilir eşyalar, büyü, etkileşimli nesneler) ayrılmıştır. Materyal örneklerini mesh'ler arasında paylaştır.

### 5. Sahneyi bir ışık düzeniyle aydınlat

Asla simsiyah gölgeli tek bir sert beyaz directional light kullanma. Şunları kur:

- **Key:** sanat kitabındaki açıda, belirtildiği gibi sıcak ya da soğuk bir directional light; oyun alanının çevresine sıkıca oturan bir gölge kamerasıyla gölge düşürür, bias da peter-panning yaratmadan gölge sivilcesini (shadow acne) giderecek şekilde ayarlanır (başlangıç olarak Three.js'te `shadow.bias` yaklaşık -0.0005 ve `shadow.normalBias` yaklaşık 0.02 ile 0.05 arası; Godot'da `shadow_bias` ve `shadow_normal_bias`; Unity URP'de depth ve normal bias).
- **Fill:** sanat kitabından renk alan bir hemisphere ya da ambient light veya bir ortam haritası (üstte gökyüzü rengi, altta yerden yansıyan ışık); böylece gölgeler ölü siyah değil renkli olur.
- **Ayrışma:** karakterlerin arka plandan ayrılması için bir rim light, sis ya da ikisi birden.
- **Pozlama ve tone mapping:** birini seç (ACES Filmic, AgX ya da nötr) ve onda kal; Three.js'te `renderer.toneMapping` değerini ayarla ve `outputColorSpace` değerini sRGB olarak bırak. Herhangi bir rengi değerlendirmeden önce tone mapping'i ayarla.

Three.js, Godot ve Unity tarifleri [references/materials-and-lighting.md](references/materials-and-lighting.md) içinde.

### 6. Dış modeller: yerine oturtma hattı

1. **Prompt:** text-to-3D ya da image-to-3D aracına modeli kullanılabilir kılan kuralları ver: tek, yalıtılmış, ortalanmış nesne, zemin düzlemi yok, rig'lenecek karakterler için simetrik A-pozu (ya da T-pozu), dokuda pişmiş gölge ya da parlama olmadan düz ve eşit ışık, kapalı (watertight) ve tıknaz geometri, artı sanat kitabının `STYLE_TOKEN_BLOCK` bloğu. Araç parametreleri ve sınırları [references/text-to-3d.md](references/text-to-3d.md) içinde. Kredi harcama kararı kullanıcıya geri döner.
2. **Yükleyici sarmalayıcı (loader wrapper):** her GLB'yi normalleştirir: sınırlayıcı kutuyu (bounding box) ölçer, hedef boya ölçekler, X ve Z'de ortalar, en alçak noktayı y = 0'a koyar, motorun ileri yönüne çevirir, gölge düşürme ve almayı ayarlar, istenirse materyalleri projenin toon ya da kalibre PBR materyalleriyle değiştirir ve üçgen sayısını loglar. Tarifler [references/glb-pipeline.md](references/glb-pipeline.md) içinde.
3. **Yedek (fallback):** `assets/models/<id>.glb` var olana kadar prosedürel model yerinde kalır; eksik dosyalar tek satır log bırakır, asla çökme yaratmaz.
4. **Manifest:** hedef boy, üçgen bütçesi, pivot, yol, yedek, prompt ve kaynak içeren bir `models3d` girdisi.

### 7. Performans

- Tekrarlar için instancing: `InstancedMesh` (Three.js), `MultiMeshInstance3D` (Godot), paylaşılan materyallerle GPU instancing ya da SRP Batcher (Unity). Yaklaşık 20'den fazla aynı mesh varsa instancing gerekir.
- Materyalleri ve geometrileri paylaştır; asla bir döngüde nesne başına ya da her karede materyal oluşturma.
- Başlangıç noktası olarak üçgen bütçeleri, masaüstünde görünür varlık başına: ana karakter 10k ile 30k, düşman 3k ile 10k, büyük prop 1k ile 5k, küçük prop 100 ile 1k; mobil ve web için yarıya indir. Uzaktaki tekrarlar için LOD ya da impostor kullan.
- Gölgeler: gölge düşüren tek bir directional light, küçük prop'larda `castShadow` kapalı, gölge haritası boyutu kapsanan alana uygun.
- Web için sıkıştır: GLB'de Draco ya da meshopt geometri sıkıştırması ve KTX2 dokular; `gltf-transform optimize` ikisini birden yapar.

Daha fazla sayı ve kontrol [references/materials-and-lighting.md](references/materials-and-lighting.md#performans) içinde.

### 8. Doğrula

- Mümkünse sahneyi ya da headless bir render'ı çalıştır; oyun kamerasından bak. Mümkün değilse neyin görülmediğini söyle.
- Nesneler yere oturuyor (havada durma yok, gömülme yok), öne bakıyor ve belirtilen boyda.
- Siyah yüz yok (ters normaller ya da ışık yok), gölge sivilcesi yok, şerit yok, peter-panning yok.
- Konsol, shader ya da içe aktarma hatası yok; GLB yedek yolu dosya yokken de varken de çalışıyor.
- `python <skill-dir>/scripts/validate_manifest.py docs/asset-manifest.json`

## Kalite kapısı

- [ ] 1 birim = 1 m; boylar referans karakterle tutarlı.
- [ ] Pivotlar tabanda (elde taşınan ve fizik nesnelerinde kütle merkezinde); ileri yön motorla uyumlu.
- [ ] Materyaller sınıfa göre kalibre, renkler sanat kitabından, emissive yalnızca odak nesnelerinde.
- [ ] Key, renkli fill ve ayrışma içeren ışık düzeni; gölgelerde sivilce ya da havada durma yok.
- [ ] Tekrarlanan mesh'ler instance'lanmış, materyaller paylaşılıyor.
- [ ] Dış modeller yükleyici tarafından normalleştirilmiş, yedek çalışıyor.
- [ ] Manifest güncel ve geçerli; sahne hatasız render ediliyor.

## Sınırlar

- Kodla üretilen modeller low-poly, stilize ve blockout işlerine uygundur. Ayrıntılı organik karakterler bir modelleme aracı ya da üretici gerektirir; bu durumda prosedürel sürüm geçici bir yer tutucudur ve yanıt bunu söyler.
- Text-to-3D çıktısı yakından bakıldığında dayanması ya da iyi animasyon alması için genellikle temizlik ister (retopoloji, UV düzeltmeleri, pişmiş ışığın kaldırılması). Üretilen modelin neye ihtiyaç duyacağını söyle.
- Otomatik rig'lemenin (Meshy, Mixamo) ötesindeki rig'leme ve animasyon kapsam dışıdır; ağırlık boyama (weight painting) ve animasyon için Blender'a yönlendir.

## Yanıt formatı

Kısa, kullanıcının dilinde:

- **Oluşturulan ya da değiştirilen dosyalar:** yollar.
- **Sahnede:** varlığın ya da ışığın nerede göründüğü, metre cinsinden boyu, biliniyorsa üçgen sayısı.
- **Dış 3D prompt'u (istendiyse):** İngilizce kod bloğu ve `assets/models/prop_barrel.glb` gibi bir bırakma yolu.
- Çalıştıramadığın ya da göremediğin her şey.
