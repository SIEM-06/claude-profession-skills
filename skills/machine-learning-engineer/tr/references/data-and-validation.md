# Veri, etiket ve doğrulama

Hedef tanımlarken, veri seti kurarken, bölerken ya da skor fazla iyi göründüğünde veya canlıda tutmadığında oku.

## 1. Etiketler

- **Etiketi içinde tarih olan bir sorgu gibi yaz.** "Ayrıldı" bir kanıdır. "`prediction_time` sonrasındaki 60 günde ödenmiş fatura yok, dolandırıcılıktan kapatılan hesaplar hariç" bir etikettir.
- **Aksiyon zaman istiyorsa boşluk bırak.** Müşteri ekibine bir hafta gerekiyorsa, tahminden en az 7 gün sonra başlayan kaybı tahmin et. Yoksa model çoktan gitmiş müşterileri tanımayı öğrenir.
- **Etiketin olgunlaşmasını bekle.** 60 günlük pencerede son 60 günün satırlarının kesin etiketi yoktur. Onları çıkar, negatif sayma.
- **Seçilimi kontrol et.** Yalnızca verilmiş kredilerin geri ödemesini, yalnızca birinin incelediği işlemlerin dolandırıcılık etiketini görürsün. Model görmediklerinde kullanılacak. Bunu belirt ve ölçmek için seçilmemiş vakalardan küçük bir rastgele örnek almayı düşün.
- **Elle denetle.** 50-100 etiketli satırı oku. Bilgili iki kişi bunların %10'unda anlaşamıyorsa, %10 "kaçıran" model zaten tavanda olabilir.

## 2. Sızıntı: olağan şüpheliler

| Tür | Örnek | Nasıl bulunur |
|---|---|---|
| Kılık değiştirmiş hedef | `closure_reason`, `refund_amount`, olaydan sonra güncellenen durum | Modeli her özellikle tek başına eğit; tek başına neredeyse kusursuz olan, aksi kanıtlanana kadar suçludur |
| Gelecek bilgisi | Tahmin anından sonrasını da içeren, tüm geçmiş üzerinden hesaplanmış toplam | Özelliği tahmin anındaki haliyle yeniden kur, karşılaştır |
| Üzerine yazılan kayıt | O günkü değil bugünkü değeri tutan CRM alanı | Tablo geçmiş tutuyor mu diye sor, bir anlık kopyayla karşılaştır |
| Ortak varlık | Aynı hasta, cihaz ya da hane hem eğitimde hem testte | Ortak kimlikleri say, gruplu bölme kullan |
| Neredeyse aynı kayıt | Yeniden ilan edilen ürün, tekrar gönderilen mesaj | Normalleştirilmiş satırın hash'ini al ya da en yakın komşuyu ara |
| Ön işleme | Bütün satırlarda öğrenilen ölçekleyici, doldurucu, hedef kodlayıcı ya da özellik seçimi | Pipeline içine al, yeniden çalıştır, skorları karşılaştır |
| Toplama izi | Pozitifler bir sistemden, negatifler başka sistemden geliyor | Kaynağı tahmin etmeyi dene, onu ele veren özellikleri çıkar |

**Yararlı test:** eğitim satırlarını yakın tarihli canlı satırlardan ayıran bir sınıflandırıcı eğit (adversarial validation). 0,5'e yakın AUC ikisinin benzediğini gösterir. Yüksek AUC, farklılaşan özellikleri ele verir.

## 3. Bölmeyi seçmek

Tek bir soru sor: **canlıda yeni olan ne olacak?** Onu ayır.

| Canlıda yeni olan | Bölme |
|---|---|
| Daha ileri zaman (neredeyse her zaman) | Geçmişle eğit, sonraki dönemle doğrula, son dönemle test et |
| Yeni varlıklar (müşteri, şube, cihaz) | Varlığa göre gruplu bölme |
| İkisi birden | Grup ve zaman: sonraki dönemdeki yeni varlıklarda test et, eski varlıkları ayrı raporla |
| Hiçbiri, satırlar gerçekten bağımsız | Katmanlı rastgele bölme |

- Eğitim ile doğrulama arasında ve son test döneminden önce en az toplam etiket gecikmesi kadar boşluk bırak: aksiyon boşluğu, etiket penceresi ve bildirim gecikmesi (ters ibraz aylar sürebilir). Yoksa son eğitim etiketleri sonraki dönemle çakışır ya da modelin eğitileceği gün henüz bilinmiyordur.
- Son test dönemini kapalı tut. Her bakış değerinden biraz harcar.
- Seçenekleri karşılaştırırken geliştirme bölümünde çapraz doğrulama yap. Tek bir bölme, yarım puanlık iyileşmeyi şanstan ayıramaz.

```python
from sklearn.model_selection import TimeSeriesSplit, StratifiedGroupKFold

# Rows sorted by time, one row per time step. `gap` counts ROWS, not days.
time_cv = TimeSeriesSplit(n_splits=5, gap=30)

# The same customer never appears in two folds; class balance is kept where possible.
group_cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=0)
```

Aynı tarihte çok sayıda satır varsa (panel veri) satır üzerinde `TimeSeriesSplit` bir günü ortadan keser. Onun yerine tarihlere göre böl:

```python
import numpy as np

def panel_time_splits(dates, n_splits=4, valid_days=28, gap_days=7):
    """List of (train_idx, valid_idx) for a panel: whole days only, with a gap."""
    dates = np.asarray(dates, dtype="datetime64[D]")
    if np.isnat(dates).any():
        raise ValueError("missing dates")
    end, splits = dates.max() + np.timedelta64(1, "D"), []
    for k in range(n_splits, 0, -1):
        valid_end = end - np.timedelta64((k - 1) * valid_days, "D")
        valid_start = valid_end - np.timedelta64(valid_days, "D")
        train_end = valid_start - np.timedelta64(gap_days, "D")
        train = np.flatnonzero(dates < train_end)
        valid = np.flatnonzero((dates >= valid_start) & (dates < valid_end))
        if not len(train) or not len(valid):
            raise ValueError(f"empty fold before {valid_end}: too little history")
        splits.append((train, valid))
    return splits   # a list, so several models can reuse it
```

## 4. Fark gerçek mi?

- Katlardaki ortalamayı ve yayılımı yaz, modelleri **aynı katlarda** karşılaştır: iki ayrı ortalamaya değil, kat başına farklara bak.
- Eğitim setleri örtüştüğü için kat skorları bağımsız değildir. Katlar üzerindeki standart t-testini iyimser say.
- Son test seti için bootstrap ile güven aralığı çıkar. Satırlar gruplanmışsa satırı değil **varlığı** yeniden örnekle.
- Test setinde 40 pozitif varsa, tek bir vaka duyarlılığı (recall) 2,5 puan oynatır. Metriğin yanına sayıyı yaz.

## 5. Dengesiz sınıflar

1. Doğrulukla (accuracy) yargılama. PR-AUC, katlanabildiğin kesinlikteki (precision) duyarlılık ya da beklenen maliyeti kullan.
2. Doğrulama ve testi doğal oranda tut. Yeniden örnekleme yalnızca eğitim katlarının işidir.
3. Önce hiçbir şey yapmamayı dene: doğal dağılımda boosting artı seçilmiş eşik, çoğu zaman yeniden örnekleme kadar iyidir.
4. Sınıf ağırlığı, az örnekleme ve çok örnekleme, tahmin edilen olasılıkları bozar. Puan olasılık olarak kullanılacaksa doğal veride yeniden kalibre et.
5. Pozitif çok azsa (onlarla) problemi yeniden düşün: kural, elle inceleme için sıralama ya da anomali tespiti daha uygun olabilir.

## 6. Küçük veri

- Daha az aday özellik, daha güçlü düzenlileştirme, basit modeller.
- Tekrarlı çapraz doğrulama (örneğin 5 kat, 10 tekrar) ve dürüst aralıklar.
- Aynı küçük veride hem ayar yapıp hem başarı ölçüyorsan iç içe çapraz doğrulama.
- Daha çok etiketin daha çok modellemeden ucuz olup olmadığını sor. Öğrenme eğrisi (eğitim boyutuna göre skor) bunu yanıtlar: hâlâ yükseliyorsa veri topla, düzleştiyse daha iyi özellik bul.

## 7. Otomatikleştirmeye değer veri kontrolleri

Geçen döneme göre satır sayısı, sütun başına boş oranı, görülmemiş kategoriler, değer aralıkları, tekrar eden anahtarlar, verinin tarihi, dönem başına etiket oranı. Kontrol başarısızsa eğitimi durdur; yarım günlük veriyle eğitilen model kayıtlarda gayet sağlıklı görünür.
