# Hazır stiller

Altı başlangıç noktası. Her biri bitmiş bir bible değil, bir yöndür: temel ilkeleri ve paleti gerçek oyuna uyarla, sonra sonucu `docs/art-bible.md` dosyasına yaz. Her hazır stilin UI renkleri `scripts/check_art_tokens.py` ile denetlendi (metin token'ları iki arka planda da en az 5.3:1'e, vurgular ve durumlar `bgPrimary` üzerinde en az 3.5:1'e ulaşıyor). `env*` renkleri dünya renkleridir, uzaktan (düşük kontrast) yakına (daha yüksek kontrast) doğru sıralanır ve hiçbir zaman metin taşımadıkları için kontrast açısından denetlenmedi.

Ticari bir oyunda hazır bir stili değiştirmeden kullanma. Görevi ilk saati kazandırmaktır, bir kararın yerini almak değil.

## Hazır bir stil nasıl uyarlanır

1. Değer yapısını (hangi token'ların koyu, orta, açık olduğunu) koru ve tonları oyunun atmosferine doğru kaydır.
2. Her değişiklikten sonra denetleyiciyi yeniden çalıştır.
3. Genel yasak kalıpları bu oyuna özgü olanlarla değiştir.
4. `STYLE_TOKEN_BLOCK` metnini oyunun gerçek konuları ve malzemeleri etrafında yeniden yaz.

---

## 1. Cozy pixel (çiftçilik, yaşam simülasyonu, küçük macera)

- **Temel ilkeler:** sıcak ve bir bakışta okunabilir; yumuşak, yuvarlak siluetler; dünya yaşanmış hissettirir.
- **Projeksiyon:** yukarıdan üç çeyrek, 320x180 temel, 16x16 ızgara, yalnızca tam sayı ölçekleme, nearest filtreleme.
- **Işık:** sol üstten, yumuşak; gölgeler doygunluğu azaltılmış bir mor (`shadowTint`), asla siyah değil.
- **Kontur:** karakterlerde ve toplanabilirlerde 1 px seçici kontur (sel-out), zemin tile'larında yok.

| Token | HEX | Kullanım |
|---|---|---|
| bgPrimary | #2B2A3A | UI panelleri, gece gökyüzü |
| bgElevated | #3A3850 | yükseltilmiş paneller, araç ipuçları |
| surfaceBorder | #5C5874 | panel kenarlıkları, ayırıcılar |
| textPrimary | #F4EBD9 | gövde metni |
| textMuted | #B8AFC4 | ikincil etiketler |
| accentPrimary | #F2B544 | birincil düğme, paralar, seçim |
| accentSecondary | #7FC8A9 | ikincil vurgular, su ayrıntıları |
| stateSuccess | #8BD46E | hasat hazır, başarı |
| stateWarning | #F2B544 | düşük enerji |
| stateDanger | #F0705A | hasar, bozulmuş ürünler |
| shadowTint | #1C1B2E | tüm düşen gölgeler |
| focusRing | #FFE08A | klavye ve gamepad odağı |
| envFar | #6E8F7A | uzak ağaçlar, tepeler |
| envMid | #8FB07A | çimen, yeşillik kütlesi |
| envNear | #C9A66B | patikalar, ahşap objeler |

`STYLE_TOKEN_BLOCK`: `cozy 16-bit pixel art, 16x16 tile grid, soft rounded silhouettes, warm sage green and honey ochre palette with dusty lavender shadows, gentle top-left light, 1-pixel selective dark outline on characters, flat color clusters with hue-shifted shading, no dithering noise, top-down three-quarter view, clean readable shapes, game sprite`

Göz önüne alınabilecek yasaklar: tile'larda saf siyah konturlar, geniş alanlarda dithering gradyanları, farklı piksel boyutunda çizilmiş sprite'lar, tehlike dışında doygun kırmızı.

## 2. Gotik korku (2D ya da 3D, keşif, hayatta kalma)

- **Temel ilkeler:** karanlık gizler, ışık açığa çıkarır; soğuk bir dünyada tek bir sıcak ışık; önce siluetler, sonra ayrıntı.
- **Projeksiyon:** yandan görünüm ya da yakın üçüncü şahıs; tek bir gerekçeli kaynakla (fener, pencere) düşük anahtarlı aydınlatma.
- **Işık:** oyuncunun ışığından gelen alçak ve sıcak ışık; ortam neredeyse siyah ama mavi-yeşile çalan bir tonda, böylece şekiller gri tonlamada da okunur.
- **Kontur:** yok; ayrım kenar ışığı ve değerle sağlanır.

| Token | HEX | Kullanım |
|---|---|---|
| bgPrimary | #0F1012 | UI zemini, boşluk |
| bgElevated | #1B1C20 | paneller, envanter slotları |
| surfaceBorder | #3A3B40 | kenarlıklar |
| textPrimary | #E6E1D6 | gövde metni (kemik beyazı) |
| textMuted | #9C978C | ikincil metin |
| accentPrimary | #C23B2E | kan, tek doygun renk |
| accentSecondary | #8C9A7A | hastalıklı yeşil, güvenli oda işaretleri |
| stateSuccess | #7FA36B | iyileşti |
| stateWarning | #D9A441 | fener yağı azaldı, mum ışığı |
| stateDanger | #E04A3A | kritik can |
| shadowTint | #07080A | gölgeler |
| focusRing | #E6E1D6 | odak |
| envFar | #1A2226 | sis, uzak duvarlar |
| envMid | #2C3336 | taş, ahşap |
| envNear | #4A4640 | ön plan objeleri |

`STYLE_TOKEN_BLOCK`: `gothic horror illustration, heavy chiaroscuro, single warm lantern light from low left, cold blue-green ambient shadows, desaturated bone, rust and moss palette with one deep blood-red accent, weathered stone and wet wood surfaces, strong readable silhouettes, subtle film grain, no neon, side view, painterly but clean edges`

Göz önüne alınabilecek yasaklar: metnin üzerinde jump-scare kırmızı flaşları, toplanabilirleri gizleyecek kadar güçlü film greni, oyuncunun içinde yol bulması gereken saf siyah alanlar, birden fazla doygun vurgu.

## 3. Stilize low-poly 3D (macera, keşif)

- **Temel ilkeler:** büyük, okunabilir şekiller; malzemeyi dokular değil renk taşır; güneşli bir iyimserlik.
- **Projeksiyon:** perspektif, 60 derece dikey görüş alanı ya da diorama görünümü için 35 derecede ortografik.
- **Işık:** sol üstten 45 derecede sıcak güneş; gökyüzü-zemin hemisfer dolgu ışığı; mavi tonlu gölgeler (`shadowTint`).
- **Gölgelendirme:** düz gölgelendirme ya da vertex renkleri veya küçük bir palet dokusuyla yumuşak gradyanlar; fotoğrafik dokular yok.

| Token | HEX | Kullanım |
|---|---|---|
| bgPrimary | #1E2B33 | UI zemini |
| bgElevated | #2A3B45 | paneller |
| surfaceBorder | #4A6170 | kenarlıklar |
| textPrimary | #F5F1E8 | metin |
| textMuted | #AEB9BF | ikincil metin |
| accentPrimary | #FF9F43 | oyuncu vurguları, etkileşimli nesneler |
| accentSecondary | #5EC4D9 | su, büyü |
| stateSuccess | #6CCB7A | başarı |
| stateWarning | #FFC857 | uyarı |
| stateDanger | #FF6B5B | tehlike |
| shadowTint | #3B4A6B | gölge rengi (dolgu ışığı tonu) |
| focusRing | #FFD48A | odak |
| envFar | #9DB8C7 | gökyüzü pusu, uzak dağlar |
| envMid | #6FA36A | çimen, ağaçlar |
| envNear | #C98B5B | kayalar, patikalar |

`STYLE_TOKEN_BLOCK`: `stylized low-poly 3D, faceted flat-shaded geometry, chunky readable silhouettes, warm orange and teal palette with sage greens and terracotta, soft blue-tinted shadows, warm sun key light from top-left, gentle atmospheric haze, clean solid colors without photo textures, diorama-like composition, soft ambient occlusion in creases, gentle cool rim light, three-quarter view`

Göz önüne alınabilecek yasaklar: low-poly mesh'lerde fotoğrafik dokular, tek bir nesnede düz ve yumuşak gölgelendirmeyi karıştırmak, gri varsayılan materyaller, ışık yaymayan yüzeylerde bloom.

## 4. İzometrik strateji ya da şehir kurma

- **Temel ilkeler:** oyun alanı tek bakışta okunmalı; atmosferden önce bilgi; tile'lar oyuncak gibi hissettirir.
- **Projeksiyon:** 2:1 dimetrik (tile genişliği yüksekliğinin iki katı, örneğin 64x32), kamera açısı yaklaşık 30 derece; 3D için 45 derece döndürülmüş ve yaklaşık 30 derece eğilmiş ortografik kamera.
- **Işık:** sol üstten; her sprite aynı taraftan aydınlatılır; gölgeler sabit uzunlukta sağ alta düşer.
- **Kontur:** ayrım için tile üst yüzeylerinde 1 px daha koyu kenar; binalarda biraz daha açık bir üst yüz.

| Token | HEX | Kullanım |
|---|---|---|
| bgPrimary | #20262E | UI zemini |
| bgElevated | #2C343E | paneller |
| surfaceBorder | #4B5664 | kenarlıklar |
| textPrimary | #EEF2F5 | metin |
| textMuted | #A9B3BE | ikincil |
| accentPrimary | #3FB8AF | seçim, birincil eylem |
| accentSecondary | #E8C15A | kaynaklar, altın |
| stateSuccess | #7BC96F | büyüme, olumlu |
| stateWarning | #E8C15A | kıtlık |
| stateDanger | #E76F51 | yangın, saldırı, olumsuz |
| shadowTint | #2E3550 | gölgeler |
| focusRing | #9EE6DF | odak |
| envFar | #7FA88A | çimen tile'ları |
| envMid | #B9A27C | toprak, yollar |
| envNear | #D8D2C4 | bina üstleri |

`STYLE_TOKEN_BLOCK`: `isometric 2:1 dimetric game tile, clean toy-like miniature buildings, soft rounded bevels, muted sage, sand and slate palette with teal and gold accents, consistent top-left lighting, short soft shadows to the bottom-right, crisp edges, flat clean surfaces with subtle texture, centered on tile, warm late-afternoon light, orthographic camera`

Göz önüne alınabilecek yasaklar: tile'larda perspektif bozulması, farklı binalarda farklı yönlerden aydınlatma, yalnızca tonla ayrılan takım renkleri, bina sprite'larına gömülmüş metin.

## 5. Terminal ya da işletim sistemi tarzı diegetic UI (hacking, bulmaca, anlatı)

- **Temel ilkeler:** ekran dünyadaki bir makinedir; her öğe o makine tarafından render edilmiş gibi görünür; ölçülülük stilin kendisidir.
- **Projeksiyon:** düz 2D, her yerde tek bir monospace font, karakter ızgarası (örneğin 8x16 px hücreler).
- **Işık:** yok; parıltı ve tarama çizgileri teknik sanatçının post efektinden gelir ve ince tutulur.
- **Not:** burada amber fosfor seçildi, çünkü siyah üzerine yeşil klişedir. Uzun okuma metinlerini saf doygun rengin dışında tut ya da yüksek okunaklılık modu sun.

| Token | HEX | Kullanım |
|---|---|---|
| bgPrimary | #0D0B08 | ekran |
| bgElevated | #17130D | pencereler |
| surfaceBorder | #4A3A1E | pencere çerçeveleri |
| textPrimary | #FFB547 | metin (amber fosfor) |
| textMuted | #B8833A | ikincil |
| accentPrimary | #FFD27A | imleç, vurgular |
| accentSecondary | #7FD1C7 | bağlantılar, sistem mesajları |
| stateSuccess | #A8D672 | erişim verildi |
| stateWarning | #FFD27A | uyarı |
| stateDanger | #FF6A4D | hatalar, izinsiz giriş |
| shadowTint | #000000 | gölgeler (siyahın doğru olduğu tek yer) |
| focusRing | #FFE3A8 | odak (ters çevrilmiş blok) |

`STYLE_TOKEN_BLOCK`: `retro computer terminal interface, amber phosphor monochrome on warm black, monospaced bitmap font on a strict character grid, thin box-drawing borders, subtle scanlines and soft phosphor glow, minimal flat layout, no gradients, no 3D bevels, diegetic in-world screen, high legibility, generous line spacing, solid amber cursor block, front-on flat view`

Göz önüne alınabilecek yasaklar: yuvarlak köşeli SaaS kartları, emoji ikonlar, orantılı fontlar, metinde kromatik aberasyon, harfleri bulanıklaştıracak kadar güçlü parıltı.

## 6. Neon arcade ya da cyberpunk (neona izin verilen tek yer)

- **Temel ilkeler:** karanlık şehir, malzeme olarak ışık; her grup için tek bir kahraman rengi; hareket iz bırakır.
- **Projeksiyon:** herhangi biri; arcade için çoğunlukla yukarıdan ya da yandan görünüm, 3D için perspektif.
- **Işık:** yalnızca ışık yayan kaynaklar; ortam koyu mavi-siyah; bloom odak katmanına ayrılmış.
- **Kontur:** yalnızca etkileşimli nesnelerde parlayan ince çizgi.

| Token | HEX | Kullanım |
|---|---|---|
| bgPrimary | #0B0D1A | UI zemini |
| bgElevated | #151933 | paneller |
| surfaceBorder | #2E3566 | kenarlıklar |
| textPrimary | #EAF0FF | metin |
| textMuted | #9AA3C7 | ikincil |
| accentPrimary | #FF3EA5 | oyuncu, birincil eylem |
| accentSecondary | #2DE2E6 | müttefikler, bilgi |
| stateSuccess | #3CF29C | başarı |
| stateWarning | #FFD23F | uyarı |
| stateDanger | #FF4D4D | tehlike |
| shadowTint | #05060D | gölgeler |
| focusRing | #2DE2E6 | odak |
| envFar | #1A1F3D | uzak binalar |
| envMid | #262C57 | orta plan binalar |
| envNear | #3A3170 | sokak seviyesi |

`STYLE_TOKEN_BLOCK`: `neon arcade cyberpunk, deep blue-black night city, hot magenta and electric cyan emissive light as the main color source, wet reflective surfaces, clean geometric silhouettes, thin glowing edge lines on interactive objects, controlled bloom, sharp readable shapes, light rain haze, deep shadows tinted indigo, no clutter, top-down view`

Göz önüne alınabilecek yasaklar: metinde bloom, ekranda aynı anda ikiden fazla neon tonu (uyarı ve tehlikeye ek olarak), oynanışın arkasında mor gradyan arka planlar, hem oyuncu hem düşmanlar için kullanılan magenta.
