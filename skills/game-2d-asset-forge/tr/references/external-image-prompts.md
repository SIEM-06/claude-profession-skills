# Harici görsel üretici prompt'ları (Mod B)

Görsel üreticilerden kullanılabilir oyun varlıkları nasıl alınır ve ne isteneceği nasıl tarif edilir. Üreticilerin özellikleri birkaç ayda bir değişir; aşağıdaki araç notları Aralık 2026'da kontrol edildi ve bir parametreye güvenmeden önce aracın belgelerine karşı yeniden kontrol edilmeli.

## Üreticiler neyde iyi, neyde kötü

| İyi | Kötü |
|---|---|
| tek, izole bir konu, net görünüm | aynı karakterin birçok pozda birebir aynı kalması |
| konsept sanat, ana görsel (key art), arka planlar, açılış ekranları | gerçek piksel gridleri (piksellerin boyutu kayar) |
| tek bir stil referansı yeniden kullanıldığında set halinde ikonlar | sabit hücre boyutlu ve sabit taban çizgili sprite sheet'ler |
| objeler, eşyalar, tile dokuları | kesin paletler (renklere yaklaşırlar) |
| 3D için doku fikirleri | şeffaf arka planlar (çoğu bunu dama deseniyle taklit eder) |

Dolayısıyla üretim hattı şudur: ana görseli üret, temizle, sonra oyuna hazır türevleri kendin çıkar (grid'e küçült, kes, rig'le, dilimle).

## Prompt yapısı

```text
[asset category and view] [subject, silhouette and key props] [pose or layout]
[isolation and cleanliness] [STYLE_TOKEN_BLOCK] [lighting] [negatives]
```

- **Kategori ve görünüm:** "2D game sprite, side view", "isometric 2:1 game tile", "top-down three-quarter game prop", "inventory icon, front view".
- **Konu:** ne olduğu ve siluetini ne oluşturduğu: "stocky dwarf blacksmith with an oversized hammer resting on one shoulder, leather apron, braided beard".
- **Poz ya da yerleşim:** "standing idle, full body, centered", "character turnaround: front, three-quarter, side, back, evenly spaced in one row".
- **İzolasyon:** "isolated on a plain flat white background, no cast floor shadow, full body in frame, nothing cropped". Beyaz ya da çok açık renkli konular için bunun yerine "plain flat chroma green #00FF00 background" kullan.
- **Stil:** sanat kılavuzunun `STYLE_TOKEN_BLOCK` bloğunu aynen yapıştır.
- **Işık:** kılavuzun ana ışığı, "lit from the top-left".
- **Negatifler:** "no text, no watermark, no signature, no border, no frame, no extra characters".

Kullanma: yaşayan sanatçı adları, stüdyo adları, telif hakkıyla korunan karakterler ya da seriler, "in the style of <game>". Hukuki riski artırırlar ve oyunu taklit gibi gösterirler.

## Araç notları

### Midjourney (V9, 9 Aralık 2026'dan beri varsayılan)

- Parametreler prompt'un sonunda: `--ar 1:1` (tam sayılar), `--raw` (Midjourney'nin kendi güzelleştirmesinden daha az; varlık işinde kullan), `--s 50` ila `--s 150` (düşük stylize prompt'a daha yakın kalır), `--no text, watermark, shadow`, `--seed <n>` (V9 seed'leri birebir değil ama neredeyse aynı sonuç verir), dikişsiz dokular için `--tile` (V9 ayrıca yönlü `--tile x` / `--tile y` seçeneklerini de listeler), tutarlı setler için `--chaos 0`.
- Tutarlılık: bir seriyi tek bir görünüme kilitlemek için `--sw` (stil ağırlığı) ile birlikte `--sref <image URL or style code>`. Omni Reference (`--oref`, `--ow`) bir V7 özelliğidir ve V9'da çalışmaz; V9, referans görselden değişiklikler için kendi Edit modelini kullanır.
- V9'da olmayanlar: `--q`, `::` çoklu prompt ağırlıkları, Turbo.
- Gerçek şeffaflık yok: düz beyaz ya da yeşil üzerinde üret ve arka planı sonradan kaldır.

Örnek:

```text
2D game sprite, side view, stocky dwarf blacksmith with an oversized hammer resting on one shoulder, leather apron, braided beard, standing idle, full body, centered, isolated on a plain flat white background, no cast floor shadow, <STYLE_TOKEN_BLOCK>, lit from the top-left --ar 1:1 --raw --s 75 --no text, watermark, frame, extra characters
```

### FLUX.2 (Black Forest Labs)

- Varyantlar: [pro] ve [flex] (API), [max], [dev] (açık ağırlıklar, ticari olmayan kullanım), [klein] (küçük; 4B açık ağırlıkları Apache 2.0, 9B ağırlıkları ticari olmayan). Ticari kullanımdan önce varyantın lisansını kontrol et.
- Referans görseller: [pro], [flex] ve [max] için API üzerinden 8'e kadar ([dev] için yaklaşık 6, [klein] için 4 önerilir). Bir seti tutarlı tutmak için ana görseli ve stil referanslarını ver.
- Prompt'taki HEX renk kodlarını okur, böylece kılavuzun paleti tam olarak verilebilir: "palette strictly #2B2A3A, #F2B544, #7FC8A9".
- Doğal, betimleyici cümleler yaz; [klein] prompt genişletme (upsampling) yapmaz, o yüzden açık ol.
- Midjourney'deki gibi parametre sözdizimi yok; en-boy oranı ve seed API ya da arayüz alanlarıdır.

### Google görsel modelleri (Imagen, Gemini görsel modelleri)

- Doğal dilde prompt'lar; verilen bir görsel üzerindeki düzenlemeleri izlemede iyiler ("same character, now holding a torch, same style"), bu da poz varyasyonlarında işe yarar.
- Aynı izolasyon ve negatif ifadelerini cümle biçiminde kullan ("The background is plain flat white. There is no text.").

### Stable Diffusion ve ComfyUI

- Tam kontrol: sabit seed, oyunun kendi sanatıyla eğitilmiş bir stil LoRA'sı, pozları ve siluetleri zorlamak için ControlNet (poz ya da çizgi sanat), karakter tutarlılığı için IP-Adapter.
- Pixel art: hedef grid'in 8 katında üret, sonra en yakın komşu ile küçült ve kılavuzun paletine indirge (quantise).
- Her modelin ve LoRA'nın lisansını kontrol et; birçoğu ticari olmayan kullanım içindir.

## Çıktıyı temizlemek

1. **Arka plan kaldırma:** şeffaflık isteğine güvenmek yerine özel bir araç kullan (rembg, bir editörün konu seçimi ya da üreticinin kendi kaldırıcısı). Hale (halo) için kenarları koyu ve açık arka planlarda kontrol et.
2. **Pixel art:** en yakın komşu ile grid boyutuna küçült, kılavuzun paletine indir (indexed color), sonra başıboş pikselleri, double'ları ve outline'ı elle düzelt.
3. **Boyama sanat:** hücreye kırp, ayakları taban çizgisine hizala, gösterim boyutunda dışa aktar (ya da mipmap'li 2x).
4. **Tutarlılık geçişi:** bir sahnenin tüm varlıklarını oyun boyutunda yan yana koy; değerler kılavuzun kademeleriyle eşleşsin diye seviyeleri ayarla.
5. **Kaydet:** prompt'u, aracı, seed'i ve lisansı manifest girdisine (`prompt`, `source`, `license`) yaz.

## Bunun yerine bir sanatçıdan istekler

Varlığı kullanıcı ya da bir sanatçı çizecekse, ona prompt yerine bir özellik sayfası ver:

```text
Asset: hero_walk            Drop path: assets/sprites/hero/hero_walk.png
Cell: 32x32 px              Frames: 8, one horizontal strip, 256x32 total
Pivot: bottom-center (16, 31)   Baseline: y = 31 in every frame
Palette: art bible ramps only (attached swatch)   Outline: 1 px sel-out
Light: top-left             Facing: right (the game flips for left)
Timing: 100 ms per frame, contact frames 0 and 4
```

## Beyan ve haklar

- Platformlar, oyuncuların gördüğü yapay zeka üretimi içerik hakkında soru sorar. Steam'in içerik anketi oyunda yayınlanan üretilmiş sanatı kapsar (Ocak 2026'daki yeniden ifadesi, perde arkasında kullanılan yapay zeka araçlarına değil, oyuncuların tükettiği içeriğe odaklanır). Neyin beyan edileceğine kullanıcı karar verir; cevap kolay olsun diye `source` alanını manifeste kaydet.
- Tamamen yapay zeka ile üretilmiş görsellerin telif koruması birçok hukuk düzeninde sınırlıdır ya da hiç yoktur; bu, marka ve logolar için önemlidir: kullanıcı logoları ve ana karakterleri korumak istiyorsa, bunların özünde insan emeği olsun.
