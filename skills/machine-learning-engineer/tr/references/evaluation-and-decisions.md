# Değerlendirme ve kararlar

Metrik seçerken, kalibre ederken, eşik belirlerken, hata analizi yaparken, modeli açıklarken ya da model kartı yazarken oku.

## 1. Metriği karardan seç

| Puan ne için kullanılıyor | Optimize et | Ayrıca raporla |
|---|---|---|
| Günde ilk N vakayla ilgilenmek | N'de kesinlik, N'de duyarlılık | Bugünkü listeye göre kazanç (lift) |
| Eşiğin üstünde aksiyon almak | Beklenen maliyet | Kesinlik, duyarlılık, aksiyon hacmi |
| Bir hesaba girmek (fiyat, beklenen kayıp) | Log loss ya da Brier skoru | Kalibrasyon eğrisi |
| Öğeleri sıralamak | NDCG@k, MAP | Kapsam, çeşitlilik |
| Tutar tahmin etmek | MAE (tipik hata), RMSE (büyük hata daha çok acıtır) | Yanlılık (ortalama hata), büyüklük bandına göre hata |

- ROC-AUC nadir olaylarda fazla iyi görünür: %0,1 pozitifte küçücük bir yanlış pozitif oranı bile ekibi boş alarma boğar. Çalışma noktasındaki kesinliği göster.
- PR-AUC pozitif oranına bağlıdır. Oranı farklı veri setleri arasında karşılaştırma; temel çizgisi pozitif oranının kendisidir.
- **MAE medyana, karesel hata ortalamaya götürür.** Çarpık tutarlarda (gelir, hasar) MAE ile eğitilen modelin toplamları düşük kalır; log ölçeğinde yapılan tahminin `exp()` değeri de öyle. Toplam önemliyse tahminlerin toplamını gerçeklerin toplamıyla karşılaştır.
- Offline metrik ile iş metriği farklı şeylerdir. Varsaydığın bağı yaz ve canlıda kontrol et.

## 2. Kalibrasyon

Biri puanı parayla çarpıyorsa 0,2 gerçekten %20 demek olmalı.

- Tahmin edilen ile gözlenen oranı, sayılarıyla birlikte dilimler halinde çiz. Kalibrasyonu ve ayırmayı birlikte ödüllendiren log loss veya Brier skorunu raporla.
- Yeniden örnekleme ve sınıf ağırlığı olasılıkları sistematik kaydırır. Random forest ortaya doğru sıkıştırır, fazla uzun eğitilen boosting aşırı emin olur. Log loss ile eğitilip zamanında durdurulan modeller çoğu zaman makuldür, ama her modelde eğriye bak.
- Kalibratörü modelin görmediği veride öğret. Sigmoid az veriyle yetinir; isotonic daha esnektir ve az görülen sınıf küçükse ezberler. Kabaca bin kalibrasyon satırının ya da birkaç yüz pozitifin altında sigmoid kullan. `CalibratedClassifierCV` varsayılan olarak rastgele böler; zamana bağlı veride daha ileri tarihli, ayrılmış bir dönemde `CalibratedClassifierCV(FrozenEstimator(model))` ile kalibre et.
- Yayından sonra yeniden kontrol et. Temel oran değişince ilk bozulan kalibrasyondur.

## 3. Eşiği maliyetten bul

Olasılıklar kalibreyse önce şunu sor: doğru yerde alınan aksiyonun bedeli ne?

```text
aksiyon her seferinde c tutuyor, L kaybını önlüyor:   aksiyon al:  p  >=  c / L
yalnızca yanlış kararların bedeli var:                aksiyon al:  p  >=  maliyet_YP / (maliyet_YP + maliyet_YN)
```

Olağan durum ilk satırdır: inceleme, arama ya da indirim doğru pozitifte de para tutar. Örnek: her inceleme 5, kaçırılan dolandırıcılık 200 tutuyor. Eşik = 5 / 200 = 0,025; 0,5 değil. 100 kazandıran 50'lik bir indirimde ilk satır 0,50, ikincisi yanlış olarak 0,33 verir. Aksiyon her zaman işe yaramıyorsa L, kayıp ile başarı oranının çarpımıdır. Maliyet vakaya göre değişiyorsa (söz konusu tutar) vaka bazında karar ver: `p × kurtarılan_tutar > aksiyon_maliyeti` ise aksiyon al.

scikit-learn ile eğitim verisinde çapraz doğrulamayla ayarla:

```python
import numpy as np
from sklearn.metrics import confusion_matrix, make_scorer
from sklearn.model_selection import TunedThresholdClassifierCV

def negative_cost(y_true, y_pred, cost_fp=5, cost_fn=200, cost_tp=5):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    return -(cost_fp * fp + cost_fn * fn + cost_tp * tp) / len(y_true)

tuned = TunedThresholdClassifierCV(
    model, scoring=make_scorer(negative_cost), cv=5,
    thresholds=np.geomspace(0.001, 0.99, 300),   # fine steps near 0, where rare events sit
).fit(X_train, y_train)
print(tuned.best_threshold_)
```

`cv=5` yalnızca bağımsız satırlar için doğrudur. Zamana bağlı ya da gruplu veride model seçiminde kullandığın bölmeleri ver, örneğin `cv=list(splitter.split(X_train, y_train, groups))`; yoksa eşik sızmış veride ayarlanır.

Sınır kapasiteyse formülü bırak: beklenen değere göre sırala, ekibin kaldırabildiği kadarını al. İki hata da pahalıysa ortada "insana gönder" bandı bırak.

## 4. Segmentler ve hata analizi

1. Segment bazında puanla: ürün, bölge, kanal, yeni ve eski, büyüklük bandı, ay. Her birinin sayısını göster. Ortalama, modelin hiç yoktan kötü olduğu segmenti saklar.
2. Modelin en emin olduğu 50 hatayı oku. Şu sırayla karşına çıkmasını bekle: yanlış etiket, bozuk join, eksik özellik.
3. Her birine neden yaz, nedenleri say, en büyüğünü düzelt.
4. Temel çizgiyle vaka vaka karşılaştır: model yeni olarak neyi doğru, neyi yanlış yapıyor? Paydaşların bulacağı, ikinci listedir.

## 5. Açıklama

- **Genel:** doğrulama verisinde permütasyon önemi ve kısmi bağımlılık.
- **Vaka bazında:** SHAP değerleri dünyayı değil **modeli** açıklar. "Yüksek bakiye puanı yükseltti" doğrudur; "yüksek bakiye kayba yol açar" desteklenmez.
- İlişkili özelliklerde tek tek atıflar kararsızdır. Grupları açıkla.
- Müşteriye verilen gerekçe doğru, belirli ve kararlı olmalı. Test: adı geçen etkeni değiştirince puan söylendiği gibi değişiyor mu?

## 6. Adalet

İnsanlar etkileniyorsa: alanı ve hukuku bilen biriyle önemli grupları listele; grup başına hata oranını, seçilme oranını ve kalibrasyonu sayılarla raporla; bu zarar için hangi farkın önemli olduğuna karar ver. Temel oranlar farklıysa eşit hata oranı ile gruplar içinde kalibrasyon genel olarak aynı anda sağlanamaz, dolayısıyla seçim sorumlu kişilerin vereceği bir politika kararıdır. Hassas sütunu çıkarmak onun dolaylı izlerini silmez.

## 7. Eski modeli değiştirmeden önce

Aynı güncel veride karşılaştır, sonra gölge modda çalıştır (puanla ama uygulama), sonra geri alma koşulu önceden yazılmış sınırlı yayın yap. Canlı test AUC'yi değil kararın sonucunu ölçmeli. Başlamadan örneklem büyüklüğünde anlaş; test tasarımı `veri-bilimci` skill'indedir.

## 8. Model kartı

```text
Ad, sürüm, tarih, sahip
Amaç ve desteklenen kararlar / uygun olmayan kullanımlar
Eğitim verisi: kaynak, dönem, satır, hariç tutulanlar, bilinen yanlılık
Hedef ve etiket gecikmesi
Başarı: yayılımla genel, segment bazında, temel çizgiye karşı
Çalışma noktası ve beklenen hacim
Hassas nitelikler: kullanılan, çıkarılan, test edilen
Sınırlar ve başarısızlık biçimleri
İzleme: ne izleniyor, geri alma koşulu, yeniden eğitim tetikleyicisi
```
