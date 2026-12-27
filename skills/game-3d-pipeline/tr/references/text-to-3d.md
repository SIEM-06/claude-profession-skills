# Text-to-3D ve image-to-3D prompt'ları

Üreticilerden içe aktarmaya dayanabilen modelleri nasıl isteyeceğin ve onlardan ne bekleyeceğin. Araç ayrıntıları Aralık 2026'da (Meshy API dokümantasyonu) kontrol edildi; bu servisler birkaç ayda bir model değiştirdiği için parametrelere güvenmeden önce yeniden kontrol et.

## Üretilen bir modeli kullanılabilir yapan şey

Her seferinde şunları iste:

- **Tek nesne:** yalıtılmış, ortalanmış, eksiksiz, hiçbir yeri kırpılmamış; taban, kaide ya da zemin düzlemi yok, havada uçuşan parçalar yok.
- **Simetrik A-pozunda karakterler** (kollar yaklaşık 45 derece aşağıda) ya da T-pozu: temiz otomatik rig'leme için dik duran, ayakları hafif açık, elleri açık. A-pozu omuzlarda daha iyi deformasyon verir.
- **Dokuda düz, eşit ışık:** "flat diffuse albedo, evenly lit, no baked shadows, no baked highlights, no ambient occlusion in the colour texture". Pişmiş ışık, motorun gerçek ışık ve gölgeleriyle çatışır.
- **Tıknaz, okunaklı geometri:** "solid watertight mesh, clean low-to-mid poly silhouette, no paper-thin parts". İnce kumaş, saç telleri, zincirler ve yaprak kartları bozuk çıkar.
- **Sanat kitabının `STYLE_TOKEN_BLOCK` bloğu**, uyarlanmış hâliyle: yalnızca 2D'ye ait sözcükleri (pixel, sprite, brushwork on paper) çıkar; paleti, şekil dilini ve yüzey bitişini koru.

Kaçın: sahnelerden (üreticiler tek nesne yapar), model üzerinde yazı ve logolardan, saydam ya da cam parçalardan, ayrı ayrı hareket etmesi gereken iç içe geçmiş parçalardan (bunları ayrı üret).

## Image-to-3D genellikle text-to-3D'yi geçer

2D sanatla ve varlıklar arasında tutarlılık için daha güçlü yol şudur: 2D skill'inin yalıtım kurallarıyla temiz bir önden görünüm (ya da ön, yan ve arka görünümler) üret veya çiz, sonra bunu image-to-3D aracına ver. Görsel tasarımı sabitler; 3D araca yalnızca derinlik eklemek kalır. Desteklendiği yerde çok görünümlü (multi-view) girdi, uydurulmuş arka yüzleri azaltır.

## Meshy (API v2, Aralık 2026)

Text-to-3D, `POST /openapi/v2/text-to-3d` üzerinde iki adımdır:

1. `mode: "preview"`: dokusuz mesh. Önemli alanlar:
   - `prompt`: en fazla 800 karakter (daha uzunu hata döndürür)
   - `ai_model`: en iyi kalite için `meshy-7.1` ya da `latest` (= 7.1); `meshy-6` ve `meshy-6-lite` daha ucuz; `meshy-7` 3D üretim için kullanımdan kaldırıldı (deprecated) ve 31 Aralık 2026'da tamamen emekliye ayrılıyor
   - Belirlenen bir bütçede oyuna hazır üçgen topolojisi için `ai_model: "meshy-t2.5"` ile `model_type: "smart-topology"` (`target_polycount` 100 ile 30000 arası, varsayılan 15000); eski `lowpoly` model tipi Ekim 2026'da emekliye ayrıldı
   - `topology`: `triangle` (varsayılan) ya da `quad` (quad, smart topology ile kullanılamaz)
   - Standart modeller için `target_polycount` (100 ile 300000 arası) ile birlikte `should_remesh`
   - `pose_mode`: `a-pose`, `t-pose` ya da boş
   - `geometry_resolution`: `standard`, `2k` ya da `4k` (yüksek olanlar 7.1 gerektirir)
2. `preview_task_id` ile `mode: "refine"`: dokuları ekler. `texture_prompt` (o da en fazla 800 karakter) yüzeyleri ayrıca tarif edebilir; `texture_resolution` `2k` (varsayılan), `4k` ya da `8k`; sunuluyorsa PBR haritaları iste.
3. `target_formats`: `glb` iste (ayrıca `fbx`, `obj`, `usdz`, `stl`, `3mf`).

Gönderilmemesi gereken kullanımdan kalkmış alanlar: `art_style`, `symmetry_mode`, `is_a_t_pose`, `ultra_mode`, `hd_texture`. Meshy ayrıca image-to-3D, otomatik rig'leme ve insansı karakterler için bir animasyon kütüphanesi de sunar.

Doku boyutu: oyun prop'larının çoğu için 2k fazlasıyla yeterli; 8k dokular bellek ve indirme boyutu israfıdır. Gerekirse indirdikten sonra küçült.

## Tripo ve Rodin

İkisi de oyun odaklı seçeneklerle (poligon bütçeleri, quad ya da üçgen topoloji, PBR dokular, bazı planlarda rig'leme) text-to-3D ve image-to-3D sunar. Aynı prompt kurallarını kullan. Güncel model adlarını, sınırları ve lisans koşullarını kendi dokümantasyonlarından kontrol et; bu dosya için doğrulanmadılar.

## Prompt şablonu

```text
[object type], [key shape description: proportions, silhouette, main parts], [materials named simply],
[pose for characters: symmetrical A-pose, standing straight], single isolated object, centered,
no base, no ground plane, solid watertight mesh, chunky readable forms, no thin parts,
flat diffuse albedo, evenly lit, no baked shadows or highlights, [adapted STYLE_TOKEN_BLOCK]
```

Örnek, prop:

```text
stylized wooden barrel with three thick iron bands, slightly bulging middle, chunky planks with
softly beveled edges, single isolated object, centered, no base, no ground plane, solid watertight
mesh, chunky readable forms, flat diffuse albedo, evenly lit, no baked shadows or highlights,
stylized low-poly, faceted forms, warm terracotta and muted teal palette, clean solid colors
```

Örnek, rig'lenecek karakter:

```text
stocky dwarf blacksmith, broad shoulders, short legs, large hands, leather apron over a simple
tunic, thick braided beard kept close to the chest, symmetrical A-pose, standing straight, feet
apart, hands open, single isolated character, centered, no base, solid watertight mesh, no thin
strands, flat diffuse albedo, evenly lit, no baked shadows, stylized low-poly, chunky readable
silhouette, warm ochre and slate palette
```

Notlar: sakal için "kept close to the chest" ve "no thin strands", rig'lendiğinde kırılan geometriyi önler; "hands open" parmak rig'lemesine yardımcı olur.

## Üretimden sonra: kontrol listesi

1. İncele: `npx @gltf-transform/cli inspect model.glb` (üçgenler, doku boyutları).
2. Ölçek, pivot, ileri yön: yükleyici sarmalayıcı halleder ([glb-pipeline.md](glb-pipeline.md)).
3. Bütçeyi aşan üçgenler: smart topology ya da daha düşük bir `target_polycount` ile yeniden üret, ya da sadeleştir ve silueti kontrol et.
4. Renk dokusunda görünen pişmiş ışık: düz ışığı daha güçlü vurgulayan ifadelerle yeniden üret ya da boyayarak temizle.
5. Karakterler: rig'le (Meshy, Mixamo ya da Blender), aşırı pozlarda (kollar yukarıda, çömelme) yırtılma olup olmadığını test et.
6. Prompt'u, aracı, model sürümünü, poligon sayısını ve lisansı manifest girdisine yaz.

## Haklar ve beyan

Ticari kullanım için üreticinin koşullarını oku (ücretsiz katmanlar çoğu zaman bunu kısıtlar ya da atıf ister). Steam'in içerik anketi, oyuncuların gördüğü yapay zekâ ile üretilmiş içerikleri sorar; neyin beyan edileceğine kullanıcı karar verir. Asla tescilli markalı bir karakterin, aracın ya da ürün tasarımının modelini üretme.
