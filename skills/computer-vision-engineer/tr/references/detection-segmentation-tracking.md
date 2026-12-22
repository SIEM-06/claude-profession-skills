# Tespit, bölütleme, takip

Bir görü görevi için model seçerken ya da eğitirken oku.

## 1. Sınıflandırma

Önceden eğitilmiş gövde, yeni başlık, sonra hepsine küçük oranla ince ayar (`derin-ogrenme-muhendisi` skill'ine bak). Az görüntüde öz denetimli ya da görüntü-metin modelinden donmuş özellikler ve doğrusal sınıflandırıcı güçlüdür, saniyeler içinde eğitilir. Nesne resimde küçükse önce tespit et ya da kırp. Isı haritalarına kuşkuyla bak; daha iyi test, arka planı kapatıp yanıtın değişip değişmediğini görmektir.

## 2. Tespit: seçim

| İhtiyaç | Yön |
|---|---|
| Küçük donanımda gerçek zamanlı | Küçük tek aşamalı ya da hafif transformer tespitçiler |
| Sunucuda en iyi doğruluk | Büyük transformer tespitçiler |
| Henüz etiket yok | Etiketlemek ve yapılabilirliği göstermek için metin prompt'lu açık sözlüklü tespitçi |
| Dönmüş nesneler (havadan, parçalar) | Yönlü kutu veren tespitçiler |

Adlar ve sıralamalar birkaç ayda bir değişir: güncel karşılaştırmalara bak, sonra ikisini üçünü **kendi** verinde ölç. **Önce lisans:** Ultralytics YOLO paketleri AGPL-3.0 ya da ücretlidir; RF-DETR ya da D-FINE ve RT-DETR türü modeller gibi başkaları, bazen tek tek model boyutları için istisnayla, Apache 2.0 altında yayımlandı. Ürüne koyacağın dosyanın kendisine bak: aynı mimari AGPL bir paketle yüklenirse o paketin lisansına girer.

**Eğitim sırası**

1. Veriyi çevir, çiz, ezberleyene kadar 20 görüntüde eğit.
2. Varsayılan ayarlar, önceden eğitilmiş ağırlık, en küçük nesnenin hesabından gelen girdi boyutu.
3. Ayar değiştirmeden **önce** kaçırılanları ve yanlış alarmları oku.
4. Sonra: veri, girdi boyutu, model boyutu. Kayıp ağırlıkları ve anchor'lar en son.

## 3. Küçük nesneler

Şu sırayla: optik ve mesafe; daha büyük girdi; **örtüşmeli karolar** (örtüşme, karoların bulması gereken en büyük nesneden geniş; büyük nesneler için görüntünün bütününü de çalıştır); ilgili bölgeyi kırpmak; yüksek çözünürlüklü çıktı katmanı olan model. Karolar hesap süresini sayıları kadar katlar.

Karolarda iki şey ters gider. Karo sınırında kesilen kutu, bütün kutuyla olağan birleştirme için çok az örtüşür ve çift kalır: komşu karo nesneyi kapsıyorsa iç sınıra değen kutuları at ya da sınıf bazında, kesişimin **küçük** kutuya oranına göre birleştir (bu, aynı sınıftan büyük nesnenin önündeki küçük nesneyi de yutabilir). Ayrıca küçültülmüş bütün görüntülerle eğitilen tespitçi başka bir ölçek görür: boşları da dahil, aynı boyuttaki karolarla eğit.

## 4. Kutuları birleştirmek

Birçok tespitçi non-maximum suppression ister, bazıları son sonucu verir. Eşik çok düşükse komşu nesneler silinir, çok yüksekse çiftler kalır. Varsayılan olarak **sınıf bazında** birleştir; böylece örtüşen farklı türde nesneler kalır. Model tek nesneye iki benzer etiket veriyor ve farklı nesneler o kadar örtüşmüyorsa sınıflar arasında birleştir. mAP için kullanılan güven eşiği (çok düşük) işletmede kullanılacak olan değildir.

```python
from torchvision.ops import batched_nms

def postprocess(boxes, scores, labels, conf=0.35, iou=0.6):
    keep = scores >= conf
    boxes, scores, labels = boxes[keep], scores[keep], labels[keep]
    keep = batched_nms(boxes, scores, labels, iou)      # separately for each class
    return boxes[keep], scores[keep], labels[keep]
```

## 5. Bölütleme

- **Anlamsal:** piksel başına sınıf (yol, gökyüzü). **Örnek (instance):** her nesne ayrı. **Panoptik:** ikisi.
- Prompt alan modeller (Segment Anything türü) etiketlemede ve kesip çıkarmada mükemmeldir. Senin sınıflarını bilmezler; bir tespitçiyle birleştir.
- İnce yapılar ve küçük alanlar: cross-entropy ile Dice, yüksek çözünürlük, sınır metriği.
- mm² olarak alan, kalibrasyon ve kalibre edilen düzlemde duran nesne ister.

## 6. Kusurlar ve anomaliler

- Örneği olan bilinen türler: sınıflandırma, tespit ya da bölütleme.
- Az kusur örneği, çok sağlam parça: "normali" öğrenen anomali tespiti (önceden eğitilmiş özelliklerin karşılaştırılması). Sabit ışık ve konum ister; toz dahil her değişiklik "anormaldir".
- Sınır örneğini kalite yönetimiyle tanımla: çizik hangi uzunluktan sonra kusurdur? Bu yoksa modelden insanlar arasındaki tartışmayı çözmesi istenir.
- Doğal oran düşüktür. %0,5 kusurda, %95 duyarlılık ve %2 yanlış alarmlı sistemin kesinliği yalnızca %19'dur: 0,475 ÷ (0,475 + 1,99). Ayrılan parçalar için ikinci kontrol planla.

## 7. Takip ve sayım

1. Yeterli görüntü hızında iyi bir tespitçi. Takip, zayıf tespitçiyi onarmaz.
2. Harekete dayalı atama (örtüşmeyle Kalman filtresi, ByteTrack türü). Nesneler kesişiyor ya da kayboluyorsa görünüş özellikleri ekle.
3. Ayarlar: kaybolan iz ne kadar yaşar, yeni izi kaç isabet onaylar, hangi örtüşme kabul edilir.

**İnsan ya da araç saymak:** kare başına kutuyu değil, yönüyle birlikte çizgiyi geçen izleri say. İz çizginin iki yanında da onaylanmış olmalı; bu, çizgideki titremeyi giderir. Aşağıdaki sayaç bunu ölü bölge ve art arda k kareyle yapar.

```python
import math

def side(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])

def crossed(prev, cur, a, b):
    """+1 or -1 when prev->cur crosses the segment a->b (ends included), else 0. A point on the line is no crossing."""
    s0, s1 = side(a, b, prev), side(a, b, cur)
    if s0 * s1 >= 0 or side(prev, cur, a) * side(prev, cur, b) > 0:
        return 0
    return 1 if s1 > 0 else -1

class LineCounter:
    """Counts a track once it has been k frames in a row beyond the dead zone (band, in pixels) on the other side."""
    def __init__(self, a, b, band=5.0, k=3):
        self.a, self.b, self.band, self.k = a, b, band, k
        self.state = {}                                  # track id -> [last confirmed point, its side, new side, hits]

    def update(self, track_id, point):
        d = side(self.a, self.b, point) / math.dist(self.a, self.b)
        now = 0 if abs(d) <= self.band else (1 if d > 0 else -1)
        st = self.state.setdefault(track_id, [None, 0, 0, 0])
        if now == 0 or now == st[1]:
            if now:
                st[0] = point
            st[2:] = [0, 0]
            return 0
        st[2:] = [now, st[3] + 1 if st[2] == now else 1]
        if st[3] < self.k:
            return 0
        result = crossed(st[0], point, self.a, self.b) if st[0] else 0
        st[:] = [point, now, 0, 0]
        return result
```

Biten izlerin durumunu sil. `band` değerini duran bir nesnenin titremesinden, `k` değerini görüntü hızından ve en hızlı nesneden belirle.

Yerde duran şeylerde kutunun alt orta noktasını kullan; o zemin düzlemindedir, merkez değildir. Yoğun kalabalıkta kutu yerine yoğunluk tahmini.

**Hız ve mesafe** kalibrasyon ister (en az dört bilinen zemin noktasından homografi) ve yalnızca o düzlemde geçerlidir. Bilinen mesafelerle ölçülmüş hatayı yaz.

## 8. Ölçüm ve poz

1. Dama tahtası ya da ChArUco ile **kalibre et:** bütün resmi dolduran, farklı eğimlerde 15-30 net görüntü. Yeniden izdüşüm hatasını kullanılmamış görüntülerde kontrol et, herhangi bir homografiden **önce** bozulmayı gider.
2. **Düz hedef:** homografi. **Bilinen 3B noktalar:** pozu çöz (PnP). **Bilinmeyen derinlik:** stereo ya da derinlik sensörü. Tek resimden derinlik tahmininin, görüntüde bilinen bir uzunluk yoksa güvenilir ölçeği yoktur.
3. Kalibre edilen düzlemden yüksek nesne daha büyük görünür. Hassas ölçümde büyütmesi mesafeyle değişmeyen telesentrik mercek kullan.
4. **Ölçü aletine karşı doğrula:** 10 parça, her biri 10 tekrar. Sistematik hatayı ve tekrarlanabilirliği ayrı ayrı, toleransla karşılaştırarak yaz.
5. **İnsan ya da hayvan pozu:** önceden eğitilmiş anahtar nokta modeli, insanlar küçükse kırpılmış görüntüde. Eklem bazında ölç (OKS ya da PCK); bilek ve ayak bileği omuzdan kötüdür. Zaman içinde yumuşat, tahmin yerine "görünmüyor" de.

## 9. Klasik yöntemler hâlâ kazanır

Sabit kamera ve ışık, net karşıtlık: eşikleme, kontur, şablon eşleştirme, piksel altı kenar ölçümü, HSV ya da Lab'da renk, kodlar ve işaretler. Eğitim yok, açıklanabilir, hızlı, kesin. Birleştir: parçayı ağ bulur, klasik kod ölçer.
