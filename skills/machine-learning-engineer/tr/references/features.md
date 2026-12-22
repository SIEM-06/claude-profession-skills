# Özellikler

Özellik üretirken, kodlarken veya seçerken ya da eğitim ile canlı uyuşmadığında oku.

## 1. İyi özellikler nereden gelir

Bugün kararı veren kişiyle konuş: önce neye bakıyor? İlk özellikler bunlardır. Sonra hataları oku: doğru yanıtı sana ne söylerdi? Uzmanın her gün kullandığı oranı algoritma nadiren kendiliğinden bulur.

| Veri | Çoğu zaman işe yarayan özellikler |
|---|---|
| Varlık başına olaylar | Yakınlık, sıklık, tutar; birkaç pencerede sayım (7, 30, 90 gün); eğilim = kısa pencere bölü uzun pencere; son X'ten beri geçen süre |
| Tutarlar | Varlığın kendi geçmişine, benzer gruba, limite oranı; doğrusal modelde uzun kuyruk için logaritma |
| Tarihler | Haftanın günü, ay, tatil, bir olaya kalan veya geçen gün, hesap yaşı. Doğrusal ve sinir ağı modellerinde döngüsel kodlama (sinüs ve kosinüs); ağaçlara tam sayı yeter |
| Kategoriler | Sıklık, hedef kodlama, hiyerarşinin üst düzeyi |
| Metin alanları | Uzunluk, anahtar terimlerin varlığı, birkaç bileşene indirilmiş TF-IDF, embedding |
| Konum | İlgili noktalara uzaklık, yoğunluk, bölge toplamları; ağaçlar için ham koordinat |
| İlişkiler | Ortak cihaz, kart ya da adres sayısı; komşunun geçmiş sonucu (sızıntıya dikkat) |

Farklar ve oranlar açıkça özellik olmayı hak eder. Ağaç `a / b`'yi yaklaşık bulabilir ama çok sayıda dallanmayla.

## 2. Zamana doğruluk (point-in-time)

Her eğitim satırı, canlı sistemin o anda göreceği şeyi aynen görmeli. "Offline harika, canlıda kötü" sorununun en yaygın nedeni budur.

- **Olay zamanını** (ne zaman oldu) ve **erişim zamanını** (sistemin ne zaman öğrendi) sakla. Erişim zamanına göre birleştir.
- Toplamlar o anki olayı ve sonrasını dışarıda bırakmalı.
- Güncel değerler tablosuna düz join değil, as-of join yap.

```python
import pandas as pd

# labels: customer_id, prediction_time, y
# facts:  customer_id, available_at, balance   (append-only history)
train = pd.merge_asof(
    labels.sort_values("prediction_time"),
    facts.sort_values("available_at"),
    left_on="prediction_time", right_on="available_at",
    by="customer_id",
    direction="backward",
    allow_exact_matches=False,          # strictly before the prediction
    tolerance=pd.Timedelta(days=90),    # older than this counts as missing
)
```

O anki satırı dışarıda bırakan kayan toplam:

```python
tx = tx.sort_values(["customer_id", "ts"])
tx["spend_30d"] = (
    tx.set_index("ts").groupby("customer_id")["amount"]
      .rolling("30D", closed="left").sum()   # closed="left" leaves out the current event
      .to_numpy()
)
```

Konuma göre atama yalnızca tablo önce aynı anahtarlarla sıralandığı için güvenlidir. Üç müşteride elle dene. Üç tuzak daha:

- `groupby` anahtarı boş olan satırları atar, atama da uzunluk hatası verir. Önce boş anahtarları hallet.
- Boş pencere 0 değil NaN verir. Yalnızca geçmişin eksiksiz olduğunu bildiğin yerde 0 yaz; yoksa "bilinmiyor", "harcama yok"a dönüşür.
- Sabit takvimde (her pazartesi) tahmin yapıyorsan bu olay başına değeri as-of join ile çekme: son olayı dışarıda bırakır ve o olayın tarihinde donar, yani 45 gündür sessiz müşteri eski 30 günlük toplamını taşır. Tahmin anlarını tabloya tutarı 0 olan satırlar olarak ekle, birleşik tabloda kaydır ve o satırları al.
- Örnek olay zamanını kullanır. Olaylar sana geç ulaşıyorsa erişim ve yakınlık iki ayrı koşuldur: `available_at` değeri tahminden önce olan **ve** `event_time` değeri pencereye düşen olayları aralık join'i ile say. Erişim zamanına göre kaydırmak, geciken bir yığını sahte bir hareketlilik gibi gösterir.

## 3. Kategorileri kodlamak

| Farklı değer sayısı | Ağaçlar | Doğrusal modeller |
|---|---|---|
| Az (yaklaşık 15'e kadar) | Yerleşik kategori desteği ya da one-hot | One-hot |
| Orta | Yerleşik destek ya da hedef kodlama | Hedef kodlama |
| Çok (kimlik, posta kodu) | Hedef kodlama, sıklık, hiyerarşi | Hedef kodlama, hashing |

- Hedef kodlama çapraz katlarla öğrenilmeli, yoksa etiketi sızdırır. scikit-learn `TargetEncoder` bunu `fit_transform` içinde yapar; `Pipeline` eğitimde zaten bunu çağırır. Eğitim verisinde `fit(X, y).transform(X)` çağırmak çapraz katlama **yapmaz**. Varsayılan katlar zamandan ve gruptan habersizdir: zamana bağlı veride istatistiği yalnızca geçmişteki, sonucu artık bilinen etiketlerden hesapla; gruplu veride katları gruba göre kur.
- Görülmemiş kategorinin neye dönüşeceğine karar ver. İlk hafta başına gelecek.
- Ham kimlik özelliği varlıkları ezberler. Aynı varlıklar geri geliyorsa olur, yenilerde işe yaramaz.

## 4. Eksik değerler

Önce **neden** eksik olduğunu sor. "Hiç kredi almamış" ile "veri akışı koptu" farklı ele alınır. Ağaç modelleri NaN'ı doğrudan kabul eder. Doğrusal modelde pipeline içinde doldur ve gösterge ekle. Eksik oranı eğitimle canlı arasında değişiyorsa özellik eksik değil, bozuktur.

## 5. Eğitim ve servis için aynı kod

İki kez yazılan yol (eğitim için SQL, servis için Python) her zaman birbirinden uzaklaşır. Tercih sırası:

1. İkisinin de kullandığı tek fonksiyon ya da tek dönüşüm tanımı.
2. Bir kez hesaplanıp tabloya yazılan, ikisinin de okuduğu özellikler.
3. **Servis anında özellikleri kaydet**, eğitimi bu kayıtla yap. Farkı kökten yok eder ama önce haftalarca kayıt ister.

Hangisini seçersen seç, 1.000 canlı isteği al, özelliklerini eğitim yolundan yeniden hesapla, değer değer karşılaştır. Bunu yayından önce yap.

## 6. Özellik seçmek

- Az özellikle başla. Her biri gece bozulabilecek bir bağımlılıktır.
- Permütasyon önemini **doğrulama verisinde** hesapla. Safsızlığa dayalı önem çok değerli sütunları kayırır; eğitim verisindeki önem ezberleneni gösterir.
- İlişkili özellikler önemi paylaşır: her biri zayıf görünür, ikisini birden atmak zarar verir. Grup halinde karıştır ya da çıkar.
- En iyi test: grubu çıkar, yeniden eğit, kat başına farka bak. Zararı yoksa sil.
- Rastgele gürültüden bir sütun ekle. Onun altında kalan her şey çıkarılmaya adaydır.
- Özelliği tutmadan önce kazancı bedeliyle tart: gecikme, yeni kaynak, mahremiyet, birinin onu ne kadar kolay kandırabileceği.
