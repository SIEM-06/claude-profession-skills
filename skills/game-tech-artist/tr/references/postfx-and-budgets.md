# Post-processing, kalite ayarları ve bütçeler

## Motor başına post-processing yığını

Sıra önemlidir. Tipik bir yığın, sırasıyla: (sahne) → ambient occlusion → bloom → alan derinliği (depth of field, oynanışta nadiren) → tone mapping → color grading / LUT → vinyet → film grain veya scanline → kenar yumuşatma (MSAA yoksa FXAA/SMAA) → üstte, dokunulmadan çizilen arayüz.

### Three.js

- **WebGLRenderer:** `three/addons/postprocessing/` içinden `EffectComposer` (`RenderPass`, `UnrealBloomPass`, tone mapping ve renk uzayı için en sonda `OutputPass`) ya da efektleri daha az geçişte birleştiren ve genelde daha hızlı olan pmndrs `postprocessing` kütüphanesi. Composer kullanırken tone mapping'i iki kez değil, output pass'te ayarla.
- **WebGPURenderer:** `three/addons/tsl/display/` içindeki `bloom()` gibi TSL efektleriyle node tabanlı `RenderPipeline` (r183'te `PostProcessing` adından yeniden adlandırıldı); tam import'lar için kurulu sürümün örneklerine bak.
- Seçici bloom: ayrı bir render yerine odak katmanındaki emissive nesneleri bir parlaklık eşiğinin üzerine çıkar (tone mapping ile 1'in üzerinde emissive yoğunluğu); en ucuz yol budur.

### Godot 4

- `WorldEnvironment` > `Environment`: tone map, glow (bloom; yalnızca emissive ve parlak şeyler parlasın diye HDR eşiğini ayarla), SSAO, SSIL, SDFGI (Forward+), sis ve hacimsel sis (Forward+), ayarlamalar (parlaklık, kontrast, doygunluk, renk düzeltme LUT'u).
- `CameraAttributes`: pozlama, alan derinliği.
- Özel tam ekran efektler: bir `CanvasLayer` üzerinde ekranı kaplayan, `hint_screen_texture` kullanan `canvas_item` shader'lı bir `ColorRect` (2D veya ucuz bir 3D katman) ya da Forward+ ve Mobile'da 3D için bir `CompositorEffect`.
- Compatibility renderer: kısıtlı bir set (SSAO, SSIL, SDFGI, hacimsel sis yok); söz vermeden önce kontrol et.

### Unity URP

- Volume Profile'lı bir Global Volume: Tonemapping (ACES veya Neutral), Color Adjustments, Bloom, Vignette, Film Grain, Depth of Field, Lift Gamma Gain, Color Lookup.
- Post-processing hem kamerada hem URP Renderer'da etkinleştirilmiş olmalı.
- Unity 6'da özel tam ekran efektler: Fullscreen Shader Graph ile Full Screen Pass Renderer Feature ya da Render Graph API kullanan bir ScriptableRenderPass (Unity 6, Render Graph'ı URP varsayılanı yaptı; eski `Execute` tabanlı geçişler yalnızca uyumluluk modunda çalışır).
- Bölgesel atmosferler için (collider'lı) Local Volume'lar: daha soğuk ve karanlık bir mağara, daha sıcak bir tapınak.

### 2D web

- PixiJS 8: sahne (stage) veya bir container üzerinde filtreler (`BlurFilter`, `ColorMatrixFilter`, `DisplacementFilter`, CRT, bloom, glow gibi topluluk `pixi-filters` paketleri). Her filtre ekran dışı bir geçiş render eder; mümkün olduğunda birleştir.
- Phaser 4: tam ekran efektler için kamera filtreleri ve nesne başına filtreler (Phaser 4, v3'ün post pipeline'larının yerine filtreleri getirdi).
- Canvas 2D: `globalCompositeOperation` (additive parlamalar için "lighter", gölgeler için "multiply") ve kare başına gradyan yerine önceden render edilmiş bir vinyet görseli.

## Kitapçığa hizmet eden color grading

- Kitapçığın atmosferine doğru grade et, sonra metnin ve toplanabilir nesnelerin hâlâ kontrast şartını karşıladığını kontrol et.
- Gölgeleri siyaha ezmek yerine gölge tonuna doğru kaldır.
- Doygunluğu genel olarak değil, yalnızca odak katmanında artır.
- Grade'i bir parametre yap (`grade_amount`); böylece 0'a çekilip grade'siz görüntü görülebilir.

## Kalite ayarları

Her efekte tek bir kalite anahtarında yer ver:

| Ayar | `fxQuality: low` | `fxQuality: high` |
|---|---|---|
| Parçacık sayısı çarpanı | 0.4 | 1.0 |
| Maks. canlı parçacık | 300 | 2000 |
| Bloom | kapalı veya yarım çözünürlük | açık |
| SSAO / SSIL | kapalı | açık |
| Gölgeler | 1024 harita, 1 kademe (cascade) | 2048 ila 4096, 2 ila 4 kademe |
| Outline post geçişi | kapalı (yalnızca kahramanlarda inverted hull) | açık |
| Render ölçeği | upscaling ile 0.75 | 1.0 |

Ve bir erişilebilirlik anahtarı:

| `reducedMotion: true` | |
|---|---|
| Screen shake | %25 ile sınırlı veya kapalı |
| Kamera sallanması ve salınımı | kapalı |
| Hit-stop | korunur (hareket değil, bir duraklamadır) |
| Tam ekran flaşlar | yerine kenar nabzı (border pulse) |
| Motion blur, chromatic aberration | kapalı |

İkisini de ayar dosyasında sakla; her karede değil, efekt oluşturulurken ve değiştiklerinde (sinyal veya event ile) oku.

## Bütçeler (başlangıç noktaları; hedef cihazda ölç)

| Kalem | Masaüstü 60 fps | Mobil ve web 60 fps |
|---|---|---|
| Toplam kare süresi | 16.6 ms | 16.6 ms (termal kısıtlamadan kaçınmak için 12 ms hedefle) |
| Post-processing payı | yaklaşık 2 ila 3 ms | 1.5 ms'nin altında |
| Tam ekran geçişler | 4 ila 8 | 1 ila 3 |
| Canlı parçacıklar | 2000 ila 10000 GPU | 200 ila 800 |
| Saydam overdraw | büyük saydam quad katmanlarından kaçın | büyük saydam efektleri seyrek tut |

Tahmin etme, ölç:

- **Web:** tarayıcının performans paneli; `renderer.info` (Three.js); Spector.js kare yakalama; yalnızca masaüstü GPU'da değil, orta segment bir telefonda test et.
- **Godot:** Debugger > Profiler ve Visual Profiler (geçiş başına GPU süresi), Monitors.
- **Unity:** Profiler (GPU modülü), Frame Debugger, Rendering Debugger.

## Kare hızı ve çözünürlük bağımsızlığı kontrol listesi

- Zamana bağlı her değer delta time kullanır; yaylar ve sönümler delta'yı sınırlar (0.1 s veya 1/30 s).
- Parçacık yayımı kareye göre değil, zamana göre (saniye başına).
- Ekran uzayı genişlikleri normalize birimlerle ya da `resolution.y / 1080` ile ölçeklenir.
- Arayüz ve hit-stop: arayüz ölçeklenmemiş zaman kullanır.
- Test: oyunu 30 fps'e ve 144 fps'e sabitle (ya da yavaşlatılmış ve hızlandırılmış bir saatle çalıştır) ve karşılaştır.
