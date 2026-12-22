# Görü sistemlerini değerlendirmek

Metrik okurken ya da seçerken, eşik belirlerken veya hata analizi yaparken oku.

## 1. Terimler

- **IoU:** kesişim bölü birleşim. Küçük nesnede acımasızdır: iki yönde 2 piksel kaymış 10×10 kutunun IoU'su 0,47'dir.
- Tek IoU ve tek güven sınırında **kesinlik ve duyarlılık:** işletmenin hissettiği budur.
- **AP:** tek sınıfın kesinlik-duyarlılık eğrisi altındaki alan. **mAP50:** IoU 0,5'te sınıf ortalaması. **mAP50-95:** 0,5'ten 0,95'e on IoU sınırının ortalaması, konumda daha katı.
- **Maskelerde Dice (F1) ve IoU:** Dice = 2 IoU ÷ (1 + IoU). Birini ötekiyle karşılaştırma.
- Takipte **MOTA, IDF1, HOTA:** MOTA çoğunlukla tespiti, IDF1 kimliğin korunmasını yansıtır, HOTA ikisini dengeler.

mAP modelleri karşılaştırmaya yarar. Sistemin nasıl davrandığını söylemez: bütün eşiklerin ortalamasını alır, nadir sınıfa eşit ağırlık verir. Çalışma noktasında duyarlılığı, kesinliği ve saat ya da 1.000 görüntü başına yanlış alarmı **her zaman ekle.**

Konum önemli değilse (alarm, sayım) mAP50-95 kimsenin ihtiyaç duymadığını cezalandırır. Kararın kullandığı metriği seç.

## 2. Kodla eşleştirme

```python
import numpy as np

def iou_matrix(a, b):
    """a: N×4, b: M×4, xyxy."""
    a, b = np.asarray(a, float).reshape(-1, 4), np.asarray(b, float).reshape(-1, 4)
    lt = np.maximum(a[:, None, :2], b[None, :, :2])
    rb = np.minimum(a[:, None, 2:], b[None, :, 2:])
    inter = np.clip(rb - lt, 0, None).prod(-1)
    area = lambda x: (x[:, 2] - x[:, 0]) * (x[:, 3] - x[:, 1])
    return inter / np.maximum(area(a)[:, None] + area(b)[None] - inter, 1e-9)

def match(pred, scores, truth, iou_min=0.5):
    """One image, one class. Greedy by score. Returns (tp, fp, fn) index lists."""
    ious, free = iou_matrix(pred, truth), set(range(len(truth)))
    tp, fp = [], []
    for i in np.argsort(-np.asarray(scores, float), kind="stable"):
        j = max(free, key=lambda t: ious[i, t], default=None)
        if j is not None and ious[i, j] >= iou_min:
            tp.append((int(i), j)); free.discard(j)
        else:
            fp.append(int(i))
    return tp, fp, sorted(free)
```

Yayımlanacak sayılar için yerleşik araç kullan (COCO değerlendirmesi); görüntü başına 100 tespit sınırı ve "kalabalık" bölgeler gibi ayrıntılar sonucu değiştirir.

## 3. Eşik

Duyarlılığı saat (ya da 1.000 parça) başına yanlış alarma karşı çiz ve noktayı, sonuçlarını kendi kelimeleriyle anlatarak kullanıcıya seçtir: "Bu ayarda 100 kusurun 97'sini buluyor, 1.000 parçadan 12 sağlam olanı ayırıyoruz." Sınıf başına ayrı eşik olağandır. Doğrulama verisinde seç, test setinde doğrula.

**Olaylar:** başlangıcı, bitişi ve hangi gecikmenin tespit sayılacağını tanımla. Son n karede k isabet iste: titremeyi giderir, ilk isabetten sonra gecikme ekler: isabetler art ardaysa (k - 1) ÷ görüntü hızı, değilse en çok (n - 1) ÷ görüntü hızı. En çok bir kare aralığı ve hesap süresi buna eklenir. Bulunan olayı, günlük yanlış alarmı ve gecikmeyi (medyan ve 95. yüzdelik) yaz.

**Sayım:** aralık başına hata, yanlılık (sistematik olarak az mı?) ve toplam hata. Gün içinde birbirini götüren hatalar saat bazında önemli olabilir.

## 4. Sınıflanmış hatalar

| Tür | İşaret | Olağan çare |
|---|---|---|
| Kaçırılmış, küçük | Duyarlılık yalnızca küçüklerde düşük | Optik, girdi boyutu, karolar |
| Kaçırılmış, gizli ya da kesik | Kalabalık, kenarlar | Böyle örnekler, takip, ikinci kamera |
| Kaçırılmış, yeni görünüş | Tür ya da açı eğitimde yok | Topla |
| Arka plan nesne sanılmış | Hep aynı yer | O yerin boş görüntüleri, bölgeyi maskele |
| Yanlış sınıf | Benzer türler | Sınıfları birleştir ya da kırpılmışta ikinci aşama |
| Kötü konum | IoU 0,5'te iyi, 0,75'te kötü | Etiket kuralları, çözünürlük |
| Çift | Bir nesnede iki kutu | Birleştirme eşiği |
| Etiket yanlış | Model haklı | Eğitim ve doğrulama etiketlerini düzelt; test etiketlerini ayrıca denetle (aşağıda) |

**Doğrulama setinde** en emin 50 yanlış alarma ve rastgele 50 kaçırılana bak. Birçok projede azımsanmayacak bir kısmı yanlış etiket çıkar. Test etiketlerini bu yolla düzeltme: yalnızca bu modelin karşı çıktığı yerleri düzeltmek puanını yükseltir, modelin de paylaştığı hataları bırakır. Test setinin tamamını ya da rastgele bir bölümünü, hiçbir model çıktısını görmeyen kişilere yeniden etiketlet, sonra bütün modelleri yeniden hesapla.

## 5. Koşula göre

Gündüz ve gece, yağmur, her saha, boyut ve örtülme için, her biri sayısıyla bir tablo. Boyutu **özgün görüntünün** pikseliyle (ya da mm ile) ölç; böylece girdi boyutu farklı modeller karşılaştırılırken gruplar aynı kalır. COCO sınırları (alan 32² altı, 96² altı, üstü) yaklaşık 640 piksellik resimlere uygundur; yüksek çözünürlüklü kamera ya da küçük kusur için kendi sınırlarını seç. Tek şeyin bilerek değiştirildiği testler ekle: daha karanlık, bulanık, sıkıştırılmış, 5 derece dönmüş, kaymış. Sınırın ne kadar yakın olduğunu gösterirler.

## 6. Ne kadar kesin?

Aralık için kareleri değil **sahaları ya da videoları** yeniden örnekle. Üç test sahasıyla üç sahadaki başarıyı bilirsin. Bunu söyle.

## 7. Sahada kabul

```text
Önceden kararlaştırılmış süre ve olay sayısı (örneğin iki hafta, en az 100 gerçek olay)
Gerçeği, sistemin sonucunu görmeyen ikinci bir kişi belirler
Yalnızca genel değil koşul başına çıta
İki tarafın imzaladığı, kapsam dışı durumlar listesi
Tutmazsa ne olacağı: daha çok veri, değişen kurulum ya da durdurma
```
