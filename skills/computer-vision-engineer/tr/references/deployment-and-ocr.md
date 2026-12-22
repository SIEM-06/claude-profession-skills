# Yayına alma, video ve OCR

Görü sistemini cihazına taşırken, video akışlarıyla çalışırken ya da yazı okurken oku.

## 1. Süre bütçesi

Saniyede 25 görüntüde **her şey** için 40 ms vardır: alma ve çözme, boyutlandırma, ağ, son işleme, mantık, çıktı. Her parçayı ölç. CPU'da çözme ve boyutlandırma çoğu zaman ağdan uzun sürer.

- Her kare gerekli mi? Yürüyen insanlarda saniyede 5-10 çoğu zaman yeter.
- **Eski kareleri kuyruğa alma, at.** Büyüyen tampon, canlı sistemin geçmişi göstermesine yol açar.
- 1 ya da 2 uzunluğunda kuyrukla paralel aşamalar (alma, çıkarım, çıktı).
- Donanımda çöz, birkaç kameradan batch yap, 16 ya da 8 bit çıkarım kullan (kuantizasyondan sonra küçük nesnelerde kaliteyi yeniden kontrol et).

```python
import threading, time
import cv2

class LatestFrame:
    """Newest frame of a stream, each frame handed out once. Reconnects when it breaks. One consumer."""
    def __init__(self, url: str, retry_s: float = 2.0):
        self.url, self.retry_s = url, retry_s
        self._cond, self._item = threading.Condition(), None      # item: (frame, time) not yet read
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True); self._thread.start()

    def _run(self):
        while not self._stop.is_set():
            cap = cv2.VideoCapture(self.url, cv2.CAP_FFMPEG, [       # or a stalled camera blocks read() for long
                cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 5000, cv2.CAP_PROP_READ_TIMEOUT_MSEC, 5000])
            while not self._stop.is_set():
                ok, frame = cap.read()
                if not ok:
                    break
                with self._cond:
                    self._item = (frame, time.monotonic())
                    self._cond.notify()
            cap.release()
            with self._cond:
                self._item = None                                # a dead camera's last picture is not live
            self._stop.wait(self.retry_s)

    def read(self, timeout_s: float = 1.0, max_age_s: float = 1.0):
        """Waits for a frame not seen yet: (BGR frame, arrival time), or None: treat None as a fault."""
        fresh = lambda: self._item is not None and time.monotonic() - self._item[1] <= max_age_s
        with self._cond:
            if not self._cond.wait_for(fresh, timeout=timeout_s):
                return None
            item, self._item = self._item, None
            return item

    def close(self):
        self._stop.set(); self._thread.join(timeout=5)
```

Aynı kareyi iki kez vermek donmuş kamera izlenimi yaratır, tek yanlış alarmı k isabete çevirir ve takipçiye yerinde duran nesneler verir. Hız ve gecikme için geliş zamanlarını kullan; kameranın kendi gecikmesi buna eklenir.

OpenCV **BGR** verir, çoğu ağ RGB bekler. Bunu unutmak "yayından sonra kötüleşti"nin sık nedenidir. RTSP'de TCP ile taşıma, biraz gecikme karşılığında bozuk görüntüleri önler.

**Dışa aktarma** (ONNX, sonra TensorRT, OpenVINO, Core ML ve benzeri): girdi şeklini sabitle ya da hangi boyutların değiştiğini bildir; kutu birleştirmenin aktarılan grafın içinde olup olmadığına karar ver; 8 biti **sahadan** birkaç yüz görüntüyle kalibre et; doğruluğu ölçmeden önce ham çıktıları aynı tensörlerde eğitim çatısıyla karşılaştır. Kalan fark genelde boyutlandırmadandır: PIL, OpenCV ve cihaz farklı ara değerler hesaplar.

## 2. Nerede çalışsın

| Yer | Artısı | Eksisi |
|---|---|---|
| Cihazda | Mahremiyet, gecikme, ağ gerekmez | Sınırlı hesap, güncelleme, ısı |
| Yerel sunucu | Birkaç kamera, denetim | Sahada donanım |
| Bulut | Değişken yük, büyük model | Bant genişliği, gecikme, veri koruma |

Çoğu zaman iyi olan: tespit cihazda, yalnızca olaylar ya da kesitler gönderilir.

## 3. Kamera sistemin parçasıdır

İzle: görüntü yok, donmuş görüntü (ekrandaki saat maskelenmişken yeni kareler arasında birkaç saniye boyunca neredeyse hiç fark olmaması: saat donmuş görüntünün üzerinde işlemeye devam edebilir), fazla karanlık ya da parlak, bulanık (sahnenin sabit ve karşıtlığı yüksek bir bölümünde Laplacian varyansı, gündüz ya da gece için normal değerle karşılaştırılır: boş sahne onu düşürür, gece gürültüsü yükseltir), kaymış (kenarları ya da özellikleri referans resimle hizala), örtülü, kirli. Her birinin alarmı ve tanımlı davranışı vardır. Hiçbir şey görmeyen sistem "kusur yok" dememelidir.

Şunları da izle: geçen haftanın aynı saatine göre saatlik tespit, düşük güven payı, işleme süresi, sıcaklık. Veri koruma kuralları içinde rastgele bir örneği ve kuşkulu vakaları sonraki eğitim için sakla.

**Cihaz güncelleme:** imzalı paketler, önce birkaç cihaz, eski sürüme otomatik dönüş, saha ayarları sürüm kontrolünde.

## 4. İnsana ya da makineye devretmek

Resmi kutusuyla ve nedeniyle göster. "Yanlış" demek tek tık olsun; bu senin sonraki eğitim verin. Makinelerde: zaman aşımında ya da kuşkuda ne olur (kontrol için ayır), kim geçersiz kılabilir. Acil durdurma ve güvenlik işlevleri belgeli ekipmana aittir.

## 5. OCR ve belgeler

1. **Türüne sayfa sayfa karar ver:** dijital PDF, tarayıcının gizli metin katmanı eklediği tarama, temiz tarama, telefon fotoğrafı, sahnedeki yazı, el yazısı; tek PDF bunları karıştırabilir. Metni yalnızca gerçek dijital metin içeren sayfadan doğrudan al: sayfayı kaplayan resim yok, bozuk karakter yok (hatalı yazı tipi tablosu), resim ya da kaşe içinde önemli bilgi yok. O zaman bile okuma sırasını ve tabloları koordinatlardan kur.
2. **Hazırla:** döndür, düzelt, perspektifi gider, yaklaşık 300 dpi ya da en az 20-30 piksel yüksekliğinde karakter, karşıtlık. Sert siyah beyaz çevirme eski motorlara yardım eder, modernlere zarar verir.
3. **Seç:** temiz baskıya klasik motor; fotoğrafa ve birçok yazıya sinirsel OCR; tablo, form ve ilişkilere belge ya da çok kipli model. Kendi dilinde, kendi 50 belgende dene.
4. **Çıkar:** konumuyla anahtar kelimeler ya da şemalı düzen modeli veya çok kipli model.
5. **Kodda kontrol et:** toplamlar (net + vergi = toplam), kontrol haneleri, tarihler, bilinen müşteriler. Uyuşan iki bağımsız okuma güçlü işarettir.
6. Kuşkulu alanlar, kesilmiş resmiyle insana gider.

- Çok kipli modeller, özellikle bulanık sayılarda, **orada olmayan akla yatkın metin** üretebilir. Tutar ve kimliklerde konum ya da ikinci okuma iste.
- Karakter hata oranının yanında **alan bazında** birebir eşleşmeyi ölç. Karakter başına %99, 10 karakterlik alanda yaklaşık %90'dır.
- Sayaç, ekran, plaka: bölgeyi bul, düzelt, oku, biçimi kontrol et, birkaç kareyi çoğunlukla birleştir.
- Türkçe ve diğerleri: ı, İ, ş ve ğ'yi dene, motorda dilin kurulu olduğunu kontrol et.

## 6. Lisanslar ve haklar

| Kontrol | Tipik tuzak |
|---|---|
| Kod | AGPL: cihazın içinde ya da müşterinin sunucusunda dahil dağıtmak veya değiştirilmiş sürümü ağ üzerinden sunmak, kaynak kodu aynı lisansla açmayı gerektirebilir. Üreticiler, paketleriyle eğitilen modeller üzerinde de hak iddia edebilir. Eğitimden **önce** hukuki görüş al, ticari lisans satın al ya da izin veren bir tespitçi seç |
| Ağırlıklar | Koddan farklı lisans; yalnızca araştırma |
| Veri seti | Ticari olmayan ya da görünen kişilerin izni olmayan görüntüler |
| Video codec'i, SDK | Ücret, cihaz başına sınır |

Her parça için sürüm ve lisans listesi yaz. Yayından sonra tespitçi değiştirmek pahalıdır.

## 7. Canlıya geçmeden önce

- [ ] 100 görüntüde geliştirme makinesi ve cihaz aynı sonucu veriyor
- [ ] 72 saat kesintisiz çalışma, bellek ve sıcaklık kararlı
- [ ] Elektrik, ağ ve kamera arızası denendi
- [ ] Saat eşitlenmiş; zaman damgaları saat dilimiyle
- [ ] Görüntüdeki insanlar için tabela, bildirim ve saklama süreleri belirlendi
- [ ] Sahada biri temizlemeyi, hizalamayı, kapatmayı ve kimi arayacağını biliyor
