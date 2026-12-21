# Mimariler, kayıplar ve yayına alma

Model veya kayıp seçerken ya da eğitilmiş ağı çalışacağı yere taşırken oku.

## 1. Başlangıç noktası seçmek

Göreve, veri boyutuna ve hedef ortamın sınırına göre seç. Model adları çabuk eskir: model merkezlerinde ve güncel sıralamalarda ara, sonra lisansı, girdi boyutunu ve gerçek gecikmeyi kendin kontrol et.

| Veri | Makul aile |
|---|---|
| Görüntü, az veri ya da uç cihaz | Modern konvolüsyonel ağlar (ConvNeXt, EfficientNet türü, MobileNet türü) |
| Görüntü, daha çok veri ya da güçlü öz denetimli ağırlıklar | Vision transformer |
| Metin | Sınıflandırma ve etiketlemede önceden eğitilmiş transformer kodlayıcı, üretimde kod çözücü |
| Ses | Önceden eğitilmiş konuşma veya ses kodlayıcı; basit temel çizgi olarak spektrogram ve görüntü ağı |
| Sensör ya da zaman serisi | 1B konvolüsyon ya da küçük transformer; pencere istatistikleri üzerinde boosting ile karşılaştır |
| Graf | Graf ağları; elle yapılmış komşuluk özellikli boosting ile karşılaştır |
| Birden çok kip | Önce önceden eğitilmiş kodlayıcılar ve geç birleştirme; ortak eğitim sonra |

Daha büyük modeli kabul etmeden önce üç boyut için kaliteyi gecikmeye karşı çiz. Yanıt genelde eğrinin dirseğidir.

## 2. Kayıplar

| Görev | Kayıp | Dikkat |
|---|---|---|
| C sınıftan biri | Logit üzerinde cross-entropy | Sınıf ağırlığı kalibrasyonu kaydırır |
| Aynı anda birkaç etiket | Logit üzerinde binary cross-entropy | Etiket başına eşik, nadirler için `pos_weight` |
| Regresyon | MSE; aykırı değer varsa Huber ya da L1 | Hedefi normalize et, metrik için geri çevir |
| Nadir pozitif, yoğun tahmin | Focal ya da Dice artı cross-entropy | Focal skorları olasılık değildir |
| Benzerlik ve arama | Karşıtlamalı (InfoNCE), triplet | Çok sayıda ya da zor negatif ister; yanlış negatif zarar verir |
| Hizalaması olmayan diziler | CTC | Küçültmeden sonra girdi uzunluğu ≥ hedef uzunluğu + yan yana tekrar sayısı ("aa" 3 kare ister), yoksa kayıp sonsuzdur |

Birden çok kayıpta her birini ayrı kaydet. Biri 100 kat büyükse yalnızca o eğitiliyordur.

## 3. Dışa aktarma

1. Referansı dondur: birkaç yüz gerçek girdiyi ve asıl çıktıları sakla.
2. Hedef biçime aktar: taşınabilir çalışma ortamları için ONNX, PyTorch graf biçimi olarak `torch.export` ya da üreticinin aracı. TorchScript eskidir, yeni işte kullanma.
3. Çıktıları sayısal olarak, sonra **görev metriğini** bütün değerlendirme setinde karşılaştır.
4. Ön ve son işlemeyi de teste al. "Aktarılan model daha kötü" şikayetinin en sık nedeni farklı boyutlandırma ya da çözme kütüphanesidir.

```python
import numpy as np, onnxruntime as ort, torch

model.eval()
example = torch.randn(2, 3, 224, 224)
batch = torch.export.Dim("batch", min=1, max=64)
torch.onnx.export(model, (example,), "model.onnx", dynamo=True,
                  input_names=["image"], output_names=["logits"],
                  dynamic_shapes=({0: batch},))

sess = ort.InferenceSession("model.onnx", providers=["CPUExecutionProvider"])
x = torch.randn(5, 3, 224, 224)                    # a different batch size on purpose
with torch.inference_mode():
    ref = model(x).numpy()
out = sess.run(None, {sess.get_inputs()[0].name: x.numpy()})[0]
np.testing.assert_allclose(ref, out, rtol=1e-3, atol=1e-4)
```

## 4. Küçültmek ve hızlandırmak

Zahmete göre sıra: girdi boyutunu doğru seç, küçük mimari seç, hassasiyeti düşür, damıt, buda.

- GPU'da **16 bit** çıkarım: neredeyse bedava, yine de kaliteyi kontrol et.
- **Eğitim sonrası 8 bit kuantizasyon:** birkaç yüz temsili örnekten kalibrasyon seti ister. Ağırlıkları kanal bazında kuantize et. Kalite düşerse ilk ve son katmanı yüksek hassasiyette bırak.
- Eğitim sonrası yöntem çok kaybettiriyorsa **kuantizasyon farkındalıklı eğitim.**
- **Damıtma:** küçük modeli büyük modelin yumuşak çıktıları ve gerçek etiketlerle, tercihen ek etiketsiz veriyle eğit. Öğretmenin lisansının izin verdiğini kontrol et.
- **Budama** yalnızca bütün kanallar ya da başlıklar gidince ya da çalışma ortamı seyrekliği destekleyince hızlandırır.
- Sıkıştırmadan sonra kaliteyi **segment bazında** karşılaştır. Ortalama korunurken nadir sınıf çökebilir.

## 5. Gecikme ölçmek

Hedef cihazda, gerçek girdi boyutu ve gerçek ön işlemeyle, ısınmadan sonra, canlıdaki batch boyutuyla ölç. Medyanı, 95. ve 99. yüzdeliği, hızı ve en yüksek belleği yaz. Soğuk değil ısınmış telefonda dene: ısı kısıtlaması hızı yarıya indirebilir.

## 6. Devir belgesi

```text
Model adı, sürümü, eğitim ayarları ve kod sürümü
Girdi: şekil, dtype, aralık, kanal sırası, normalizasyon, boyutlandırma yöntemi
Çıktı: anlamı, sınıf sırası, eşik
Uyum testi için referans girdiler ve çıktılar
Kalite: genel ve segment bazında, asıl ve aktarılmış model
Gecikme ve bellek: cihaz, batch, yüzdelikler
Lisanslar: ağırlıklar, veri, kod
Bilinen başarısızlık durumları
```
