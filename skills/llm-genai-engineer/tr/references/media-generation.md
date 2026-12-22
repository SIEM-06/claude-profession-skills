# Görsel, video ve ses üretimi

Medya üreten ya da düzenleyen bir hat kurarken oku. Sanat yönetimi ve prompt üslubu için kuruluysa `ai-designer` skill'ini kullan.

## 1. Model seçmeden önce

```text
Kullanım ve kitle, günlük hacim, her içeriği kimin onayladığı
Birebir olması gereken: ürün şekli, logo, yazı, yüz, renkler
Haklar: çıktının ticari kullanımı, ağırlık ve adaptör lisansı, görünen kişilerin rızası
Biçim: boyut, en boy oranı, süre, örnekleme hızı
Sınırlar: içerik başına saniye, kabul edilen içerik başına maliyet
```

Bir şey birebir olmalıysa onu üretme. Arka planı üret; gerçek ürün fotoğrafını, logoyu ve yazıyı normal görüntü koduyla yerleştir.

## 2. Görseller

| İhtiyaç | Teknik |
|---|---|
| Yeni görsel | Metinden görsele |
| Düzeni ya da pozu koru | Yapısal kontrol (kenar, derinlik, poz) |
| Aynı karakter, ürün ya da üslup | Referans görseller; yetmezse eğitilmiş adaptör (LoRA) |
| Tek bölgeyi değiştir | Maskele ve inpaint yap, sonra maske dışına dokunulmamış aslını geri yerleştir |
| Daha büyük | Büyütücü; bir şey uydurmadığını kontrol et |

- Önemli difüzyon ayarları: adım, guidance (fazlası yanık görünür), eğitim çözünürlüğüne yakın boyut, seed. Prompt karşılaştırırken seed'i sabitle.
- Adaptör eğitmek: 10-30 çeşitli, net, açıklamalı görsel. Değişken kalması gerekeni açıklamaya yaz. Aşırı eğitilmişse her çıktıda aynı poz ya da arka plan olur. Yalnızca görselleri kullanma hakkın varsa.
- Her içerikle birlikte sakla: model ve sürüm, prompt, seed, ayarlar, referanslar, tarih. Yoksa müşterinin sevdiği görsel yeniden yapılamaz.

## 3. Video

Onaylanmış bir kareden yola çık (görselden videoya), kısa planlar kullan; plan başına tek eylem ve tek kamera hareketi, sonra kurgu. Her klipte değişen yüz, el, yazı ve fizik ara. Çoğunu eleyeceğini bil: bütçeyi üretilen değil **kabul edilen** saniyeye göre yap.

## 4. Konuşma ve sesli asistanlar

- **Tanıma:** kendi mikrofonların, şivelerin, gürültün ve kelimelerinle dene. Kelime hata oranını, ayrıca daha önemli olan ad, sayı ve ilaç hatalarını izle. Sessizlikte uydurulan metne dikkat et.
- **Sentez:** adları, sayıları, tarihleri, kısaltmaları ve karışık dili dinle. Sentezden önce metni normalleştir.
- **Sesli ajan:** canlı hissettiren, konuşmanın bitişinden ilk sese kadar geçen süredir. Her aşamayı akıt, söz kesmeye izin ver, sıranın bittiğini dikkatle algıla, kritik veriyi geri okuyarak onaylat.
- Başta otomatik ses olduğunu söyle. Kayıt ve bildirim kuralları ülkeye göre değişir.

## 5. Kalite kontrolü

- Otomatik: boyut, süre, siyah kare, ses kırpılması, okunur yazı (OCR), referansa benzerlik, güvenlik filtresi.
- Gözle: sabit kontrol listesi ve sürümler arasında kör karşılaştırma.
- Toplu skorlar (FID, CLIP skoru) modelleri topluca karşılaştırır; **bu** görselin kullanılabilir olduğunu söylemez.
- Asıl iş metriği: **kabul oranı** ve kabul edilen içerik başına maliyet = (üretim maliyeti + bir denemeyi inceleme maliyeti) ÷ kabul oranı + son işleme. Reddedilenler de incelenir; %10-30 kabul oranında inceleme çoğu zaman büyük kalemdir.

## 6. Haklar ve dürüstlük

- Belgelenmiş rıza olmadan gerçek kişinin sesi ya da görünüşü yok. Yaşayan bir sanatçıyı taklit satış vaadi olamaz.
- Kaynak bilgisini (C2PA içerik kimliği gibi) ve filigranı koru, silme.
- Sentetik medyayı etiketleme yükümlülüğü, AB Yapay Zeka Yasası dahil birkaç yerde var ya da geliyor. İçeriğin gösterileceği yerde neyin geçerli olduğuna bak.
- Üretilmiş çıktının telif koruması ülkeye göre değişir. Müşteri münhasır hak bekliyorsa bunu söyle.
- Üretilmiş görsel; kanıt, haber fotoğrafı, ürün sonucu ya da müşteri yorumu gibi sunulamaz.
