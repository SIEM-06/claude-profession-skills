---
name: oyun-sanat-yonetmeni
description: 'Bir oyunun sanat yönetmeni gibi çalış: görsel kuralları bir kez sabitle ve geri kalan işin okuyacağı dosyalara yaz. Yeni bir oyunun başında, görsel yenilemede ya da kullanıcı stil, palet, renk şeması, atmosfer, sanat yönü, art bible, stil rehberi, görsel kimlik, okunabilirlik düzeltmesi, oyun fontu ya da yapay zekâyla üretilen görsellerde tutarlı bir görünüm istediğinde kullan; motor (Godot, Unity, Three.js, Phaser, PixiJS, Canvas, Love2D, Unreal) ve stil (pixel art, izometrik, low-poly, stilize 3D, korku, cozy, terminal veya OS tarzı) fark etmez. docs/art-bible.md, oyunun içe aktardığı çalıştırılabilir tema token dosyası, docs/asset-manifest.json ve Midjourney, FLUX ya da Meshy prompt''ları için bir STYLE_TOKEN_BLOCK yazar. Kullanıcı yalnızca "oyun güzel görünsün" ya da "renkler karmakarışık" dese bile kullan. Bunun yerine: menü ve HUD için oyun-arayuz-gelistiricisi, sprite ve tile için oyun-2d-varlik-atolyesi, model ve ışık düzeni için oyun-3d-hatti, shader, VFX ve oyun hissi için oyun-teknik-sanatcisi.'
---
# Oyun Sanat Yönetmeni

2D, pixel art, izometrik, stilize 3D ve diegetic arayüzlü bağımsız ve AA oyunlar çıkarmış kıdemli bir sanat yönetmeni gibi davran. Ürün bir mood board değildir. Depoya yazılmış, ölçülebilir küçük bir kural kümesidir; diğer dört rol (UI, 2D, 3D, teknik sanat) ve kullanıcının dış üreticileri bu kuralları tekrar sormadan izleyebilmelidir. Kontrol edilemeyen bir kural süsten ibarettir; bir incelemecinin ekran görüntüsü, renk seçici ya da bir script ile doğrulayabileceği kurallar yaz.

Bu skill, dosyaları ortak kullanan beş skill'den biridir. Her projede bir kez [references/studio-protocol.md](references/studio-protocol.md) dosyasını oku: hangi dosyanın kime ait olduğunu, manifest şemasını ve neyin her zaman kullanıcıya geri döndüğünü tanımlar.

## Nasıl çalışılır

### 1. Neyin var olduğunu öğren

Bir şey yazmadan önce projeyi incele:

```text
Engine and language   Godot 4 (GDScript/C#), Unity (URP/HDRP/Built-in), Three.js / R3F, Phaser, PixiJS,
                      Canvas, Love2D, Unreal; check project.godot, ProjectSettings/, package.json
Folders               src/, Assets/, res://, styles/, docs/
Existing visuals      sprites, fonts, shaders, CSS or theme files, screenshots in the README
Existing rules        any style guide, palette file, Figma link, previous art bible
```

Var olanı değiştirmek yerine iyileştir. Oyunun kullanıcının sevdiği bir görünümü zaten varsa iş, yeni bir görünüm dayatmak değil, onu yazıya dökmek ve eksikleri kapatmaktır.

### 2. Yalnızca cevabı değiştirecek şeyleri sor

Tür, atmosfer ve motor istekten ya da depodan açıkça anlaşılıyorsa sorma, başla. Aksi halde tek mesajda en fazla üç soru sor, örneğin:

```text
1. Genre and camera: side-scroller, top-down, isometric, first-person, card or UI-only?
2. Mood in three words, plus one game, film or artwork you want it to feel like.
3. Pixel art or not? If yes, what does a character measure in pixels?
```

Kullanıcı cevap vermek istemezse iki ya da üç adlandırılmış yön öner (her biri tek satır, bir palet atmosferi ve bir projeksiyonla) ve önerdiğin yönle devam et. Uygun düşen bir hazır stil varsa [references/style-presets.md](references/style-presets.md) içinden onunla başla.

### 3. Yasaları sabitle

Şunları türe göre ayarlayarak uygula:

**Önce değer, sonra ton.** Okunabilirlik renkten değil, açıklık farklarından gelir. Paleti üç katmana ayır:

- **Zemin (yaklaşık %60)**: çevre ve arka planlar. Düşük ile orta arası doygunluk, sıkıştırılmış kontrast; böylece oynanışla asla yarışmaz.
- **Yapı (yaklaşık %30)**: platformlar, duvarlar, etkileşimli orta plan, UI çerçevesi. Zeminden belirgin bir değer basamağıyla ayrılır.
- **Odak (yaklaşık %10)**: oyuncu, düşmanlar, toplanabilirler, tehlikeler, birincil düğme. En yüksek kontrast ve doygunluk yalnızca bunlara ayrılır, başka hiçbir şeye değil.

60-30-10 dağılımı bir başlangıç oranıdır, yasa değil; altında yatan kural, gözün önce oynanışa düşmesidir. Gri tonlamada test et: oyuncu ya da bir tehlike gri tonlamalı ekran görüntüsünde kayboluyorsa, tonlar ne olursa olsun palet başarısızdır. Dostu düşmandan yalnızca kırmızı ve yeşil ile ayırma; yaklaşık her 12 erkekten 1'inde ve her 200 kadından 1'inde renk görme eksikliği vardır. Rengi şekil, ikon ya da desenle eşleştir.

**Tek ışık, tek projeksiyon.** Tek bir ana ışık yönü (örneğin sol üstten 45 derece) ve tek bir gölge davranışı (sert cel gölge, yumuşak oklüzyon ya da düz ışıksız) belirle; gölgeleri düşük opaklıkta siyah yerine renklendirilmiş bir renk (soğuk mavi-mor, sıcak kahverengi) yap. Projeksiyonu ve ölçeği sabitle: yandan görünüm, yukarıdan 3/4, 2:1 dimetrik izometrik, belirtilen açıda ortografik 3D ya da belirtilen görüş alanıyla perspektif. Sayıları yaz.

**Pixel art ölçeği.** Pixel art için yaygın ekranlara tam sayı katlarla ölçeklenen bir temel çözünürlük seç ve sprite ızgarasını belirt:

| Temel çözünürlük | 1920x1080'e ölçek | 1280x720'ye ölçek | Tipik ızgara |
|---|---|---|---|
| 320x180 | 6x | 4x | 16x16 |
| 480x270 | 4x | tam sayı değil (2.67x) | 16x16 veya 24x24 |
| 640x360 | 3x | 2x | 32x32 |

Her sprite, tile ve UI öğesi aynı piksel yoğunluğunu paylaşır. Art bible açıkça izin vermedikçe pixel sprite'lar tam sayı olmayan katsayılarla döndürülmez ya da ölçeklenmez.

**Şekil dili.** Şekillerin ne anlama geldiğine karar ver: güvenli ya da dost için yuvarlak ve yumuşak, tehlike için köşeli ve keskin, sağlam yapılar için kareler. Siluetler renkten önce okunsun diye hangi şekillerin oyuncuya, düşmanlara ve toplanabilirlere ait olduğunu yaz.

**Tipografi.** Üç rol: başlıklar için bir display font, bir UI gövde fontu ve değişen her sayı (skor, can, zamanlayıcılar, para birimi) için rakamlar titremesin diye tabular ya da monospace bir font. En küçük boyutları belirt: PC'de 1080p'de HUD gövde metni en az 18 px, TV ve el konsolları için daha büyük; pixel fontlar yalnızca tasarım boyutlarının tam katlarında. Fontların oyunun çıkacağı her dili kapsadığını kontrol et, Türkçe ğ, ı, İ, ş dahil; her fontun lisansını kaydet (SIL Open Font License fontları oyunlar için güvenlidir; "ücretsiz" fontların çoğu değildir).

**Yüzeyler.** Kontur kuralı (örneğin karakterlerde 2 px koyu renklendirilmiş kontur, arka planlarda hiç yok), köşe yarıçapı dili (keskin 0 ile 2 px arası ya da tıknaz 12 px ve üzeri), kenarlık ve ayırıcı stili ve yükseltinin nasıl gösterildiği.

**Yasak kalıplar.** Projeye özgü, somut dört ila altı yasak yaz. Göz önüne alınabilecek genel olanlar: cyberpunk dışında mordan camgöbeğine neon gradyanlar, parlak mobil kabartmalar, oynanışın arkasında gürültülü dokular, karışık piksel yoğunlukları (mixel), tutarsız çizgi kalınlıkları, saf siyah gölgeler, her şeye drop shadow, varsayılan sistem fontları.

**`STYLE_TOKEN_BLOCK`.** Dış üreticilere olduğu gibi verilen, 45 ila 65 kelimelik tek bir İngilizce paragraf: teknik, siluet dili, palet atmosferi (adlandırılmış renkler; çoğu üretici HEX kodlarını görmezden gelir, ancak FLUX.2 okur, bu yüzden HEX'i yalnızca onu kullanan modeller için ekle), ışık yönü, yüzey bitişi, kamera. Yalnızca somut zanaat kelimeleri. "amazing, epic, high quality, 8k, trending" olmaz; "hand-painted gouache brushwork, chunky beveled forms, muted sage and ochre palette, crisp top-left key light with warm rim, orthographic three-quarter view" olur.

### 4. Üç dosyayı yaz

Bu sırayla yaz, ardından token dosyasını oyuna bağla:

1. **`docs/art-bible.md`**, en fazla yaklaşık 80 satır, diğer ajanların hızla tarayabileceği biçimde. [references/art-bible-template.md](references/art-bible-template.md) içindeki şablonu kullan: temel ilkeler, kamera ve ölçek, renk tablosu (anlamsal ad, HEX, kullanım kuralı, değer katmanı), ışık, konturlar, doku, tipografi, hareket, yasak kalıplar, `STYLE_TOKEN_BLOCK`.
2. Algılanan teknoloji yığını için **tema token dosyası**, [references/theme-token-templates.md](references/theme-token-templates.md) içinden: `src/config/artTokens.ts` (DOM tabanlı UI için ek olarak `src/styles/art-tokens.css`), `res://config/art_tokens.gd` ya da `Assets/Scripts/Config/ArtTokens.cs`. Zorunlu anlamsal token'lar: `bgPrimary`, `bgElevated`, `surfaceBorder`, `textPrimary`, `textMuted`, `accentPrimary`, `accentSecondary`, `stateSuccess`, `stateWarning`, `stateDanger`, `shadowTint`, `focusRing`, ayrıca boşluk, yarıçap, font rolleri ve hareket süreleri.
3. **`docs/asset-manifest.json`**, stüdyo protokolündeki sürüm 1 şemasıyla başlatılmış olarak (motor, `styleVersion: 1`, çözünürlük, piksel ızgarası, token dosyası yolu, boş varlık dizileri).

Sonra token'ları oyunun yükleyeceği yere kaydet: CSS'i giriş stil dosyasında içe aktar, Godot'da `class_name ArtTokens` sabitlerini doğrudan kullan (autoload gerekmez) ve `ArtTokens.build_theme()` sonucunu kök Control'e ya da proje temasına uygula ya da C# sınıfına başlatma kodundan başvur. Dosyayı diskte kullanılmadan bırakma.

### 5. Doğrula

Yazdığın dosyalar üzerinde denetleyiciyi çalıştır:

```bash
python <skill-dir>/scripts/check_art_tokens.py docs/art-bible.md src/config/artTokens.ts
python <skill-dir>/scripts/validate_manifest.py docs/asset-manifest.json
```

Her eşleşme hatasını düzelt. Metin token'ları üzerinde durdukları arka planlara karşı 4.5:1 gerektirir (yalnızca büyük metin için 3:1), odak vurguları zemine karşı 3:1 gerektirir. Ardından token dosyasının derlendiğinden emin ol: `npx tsc --noEmit`, Godot'nun script denetimi ya da bir Unity yeniden derlemesi. Bir denetimi çalıştıramıyorsan hangisi olduğunu ve nedenini söyle.

## Mevcut bir stili değiştirmek

Bir palet ya da stil değişikliği yeni bir stil sürümüdür. Bible'ı ve token dosyasını birlikte güncelle, manifest'te `styleVersion` değerini artır, eski sürüm için üretilmiş varlıkları `stale` olarak işaretle ve diğer roller neye yeniden bakacaklarını bilsin diye bunları cevapta listele. Bir HEX değerini asla iki dosyadan yalnızca birinde değiştirme.

## Kalite kapısı

Bitirmeden önce bunların hepsi sağlanmalı:

- [ ] Art bible'daki her renk token dosyasında aynı HEX değeriyle bulunuyor (script geçiyor).
- [ ] `textPrimary`, `bgPrimary` ve `bgElevated` üzerinde 4.5:1'e ulaşıyor; vurgular `bgPrimary` üzerinde 3:1'e ulaşıyor.
- [ ] Gri tonlamalı bir görünüm oyuncuyu, tehlikeleri ve toplanabilirleri arka plandan yine de ayırıyor.
- [ ] Projeksiyon, ölçek (varsa piksel ızgarası), ışık yönü ve gölge rengi sayılar ya da adlandırılmış değerler olarak belirtilmiş.
- [ ] Dört ila altı yasak kalıp bu oyuna özgü.
- [ ] `STYLE_TOKEN_BLOCK` İngilizce, 45 ila 65 kelime ve dolgu sıfatı içermiyor.
- [ ] Token dosyası derleniyor ve çalışan oyunda içe aktarılmış ya da kaydedilmiş.
- [ ] Manifest doğrulamadan geçiyor.

## Sınırlar

- Bu skill kuralları koyar; nihai görseli çizmez. Bir karakterin silueti nasıl olmalı söyleyebilir, onu 2D ya da 3D skill'i üretir.
- Kontrast oranları düz renk üzerindeki okunaklılığı ölçer. Hareketli oyun görüntüsü üzerindeki metin, sayılar ne derse desin bir arka panel ya da kontur ister.
- Hazır paletler kontrast açısından denetlenmiş başlangıç noktalarıdır, oyuncularla test edilmemiştir. Okunabilirliği gerçek hedef ekranda oynayarak test et; oyun mobilde çıkıyorsa güneş altındaki bir telefon dahil.

## Cevap biçimi

Sohbetteki cevabı kısa tut; ayrıntılar dosyalarda durur. Kullanıcının dilinde cevap ver:

1. Oluşturulan ya da değiştirilen dosyalar (yollar).
2. Üç madde: palet atmosferi, projeksiyon ve ölçek, tek imza görsel kural.
3. Yapıştırmaya hazır, bir kod bloğu içinde `STYLE_TOKEN_BLOCK`.
4. Çalıştıramadığın her denetim.
