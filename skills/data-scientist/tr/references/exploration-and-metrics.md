# Keşif ve metrikler

Veri setine ilk kez bakarken, metrik tanımlarken ya da bir sayının neden oynadığı sorulduğunda oku.

## 1. Veri setiyle ilk saat

1. **Tane:** bir satır nedir? Kanıtla: sözde anahtar tekil mi?
2. **Dönem ve eksiksizlik:** gün başına satır. Boşluklar, sıçramalar, yarım kalmış son gün.
3. **Sütunlar:** tip, eksik payı, farklı değer, en küçük, en büyük, en sık. Yer tutucu değerleri ara (0, -1, 999, 1970-01-01, "N/A").
4. **Rastgele 30 satır oku,** sonra en büyük ve en küçük 10'u.
5. **Bilinen toplam:** işin güvendiği bir sayıyı yeniden üret.
6. **Kim eksik?** Yalnızca kalan müşteriler, yalnızca yanıtlanan anketler, yalnızca başarılı istekler.
7. **Ortalamadan önce dağılım.** Çarpık tutarlarda medyanı, yüzdelikleri ve en üst %1'in payını ver.
8. Sonuçla **ilişkiler,** zamana ve ana segmente göre bölünmüş.

```python
from collections.abc import Hashable
import pandas as pd

def overview(df: pd.DataFrame, key: list[str]) -> pd.DataFrame:
    nested = [c for c in df.select_dtypes("object") if df[c].map(lambda v: not isinstance(v, Hashable)).any()]
    df = df.assign(**{c: df[c].astype(str).where(df[c].notna()) for c in nested})     # lists, dicts, arrays: count as text
    print(f"{len(df):,} rows, {df.duplicated().sum():,} full duplicates, "
          f"{df.duplicated(key).sum():,} repeated keys {key}, {df[key].isna().any(axis=1).sum():,} null keys")
    out = pd.DataFrame({"dtype": df.dtypes.astype(str), "missing_%": (df.isna().mean() * 100).round(1),
                        "distinct": df.nunique()})
    out["top"] = [s.value_counts().index[0] if s.notna().any() else None for _, s in df.items()]
    num = df.select_dtypes("number")
    return out.join(num.quantile([0, .01, .5, .99, 1]).T.add_prefix("q"))
```

**Eksik değerler:** önce nedenini bul. Rastgele eksik olması gerçek değil varsayımdır. Analizin kaç satır attığını yaz, atılanları kalanlarla karşılaştır.

**Aykırı değerler:** yanlış kayıt notla düzeltilir ya da çıkarılır. Gerçek uç değer kalır; medyan, kırpılmış ortalama ya da log ölçek kullan ve sonucu onunla ve onsuz göster.

## 2. Metrik bir sözleşmedir

```text
Ad                 Etkinleşme oranı
Neye karar verir   Karşılama akışındaki değişiklik kalsın mı
Tanım              Kayıttan sonraki 7 günde ilk projesini açan / kaydolan kullanıcı
Hariç              Test hesapları, çalışanlar, geri dönen kullanıcılar
Birim, pencere     Kullanıcı; kayıt haftası; hafta bittikten 7 gün sonra kesinleşir
Neyle oynar        Karşılama akışı, ama kanal karışımıyla da
Nasıl kandırılır   Kendiliğinden boş proje açarak
Koruyucu           4. haftada hâlâ etkin olanların payı
Sahip, kaynak      Büyüme ekibi; mart_activation
```

- Hedef başına bir ana metrik, bir de kötüleşmemesi gereken koruyucu metrikler.
- Oran hangi parçanın oynadığını gizler: pay ve paydayı her zaman göster.
- İyi metrik, karar süresi içinde tepki verir. Asıl hedef yavaşsa bağlantılı olduğu gösterilmiş erken bir metrik kullan ve bağı ara sıra yeniden kontrol et.

## 3. Huni, kohort, elde tutma

- **Huni:** bütün adımlarda aynı kişiler, zaman penceresi ve sıra. Kullanıcı mı, oturum mu, olay mı saydığını yaz; yanıtları farklıdır.
- **Kohort:** başlangıç dönemine göre grupla, yaşa göre izle. Kohortları **aynı yaşta** karşılaştır. En yeni kohortlar eksiktir: son hücreleri sıfır değil boş bırak.
- **Elde tutma:** "N. haftada etkin", "N. hafta ya da sonrasında etkin" ve "her hafta etkin" üç ayrı metriktir.
- Elde tutma eğrisinde aradığın düzleşen kuyruktur. Bütün kullanıcıların ortalaması onu gizler.
- **Yaşam boyu değer:** yalnızca gözlediğin ufuk için tahmin et ya da varsayımı göster. İlk müşteriler çoğunlukla sonrakilerden farklıdır.

## 4. "Neden düştü?"

1. **Gerçek mi?** Veri tamam mı, takip ya da tanım değişti mi, aynı haftanın günleri mi, tatil mi?
2. **Olağandışı mı?** Son haftaların normal yayılımıyla ve geçen yılla karşılaştır.
3. **Tam ne zaman?** Basamak mı, eğim mi? Yayınları, fiyatları, kampanyaları, kesintileri, rakipleri, havayı üst üste koy.
4. **Metriği çarpanlarına ayır:** ciro = ziyaretçi × dönüşüm × sipariş tutarı. Hangisi oynadı?
5. **Boyuta göre böl** ve iki etkiyi ayır:
   - **karışım (mix):** segmentlerin payı değişti, her biri eskisi gibi davranıyor;
   - **oran (rate):** segmentlerin içindeki davranış değişti.
6. Her parçanın, toplamı veren **katkısını** yaz.

```python
def mix_and_rate(before, after):
    """DataFrames indexed by segment with columns `share` (sums to 1) and `rate`. Contributions per segment."""
    b, a = (x.fillna(0) for x in before.align(after))
    overall = ((b["share"] * b["rate"]).sum() + (a["share"] * a["rate"]).sum()) / 2
    old, new = b["share"] > 0, a["share"] > 0
    out = pd.DataFrame({
        "mix": (a["share"] - b["share"]) * ((b["rate"] + a["rate"]) / 2 - overall),
        "rate": (a["rate"] - b["rate"]) * (b["share"] + a["share"]) / 2}).where(old & new, 0.0)
    out["new"] = (a["share"] * (a["rate"] - overall)).where(new & ~old, 0.0)
    out["gone"] = (-b["share"] * (b["rate"] - overall)).where(old & ~new, 0.0)
    return out        # the sum of all cells equals the change of the overall rate
```

Genel oranı çıkarmak önemlidir: çıkarmazsan büyüyen zayıf segment, toplamı aşağı çektiği halde **pozitif** katkı gibi görünür.

Yalnızca bir dönemde olan segmentin öbür dönemde oranı yoktur, dolayısıyla karışım ve oran ayrımı keyfidir; "yeni" ya da "gitti" diye raporla.

**Simpson paradoksu:** toplam, yalnızca karışım yüzünden her segmentin tersine oynayabilir. Toplam ile parçalar uyuşmadığında ikisini de göster ve hangisinin önemli olduğuna eldeki soruya göre karar ver.

## 5. Segmentlere ayırma

İnsanların anladığı kurallarla başla (yeni, etkin, uyuyan; yakınlık, sıklık, tutar). Bunlar yetmezse kümeleme kullan, değişkenleri ölçekle, birkaç küme sayısı dene, yeniden örneklenmiş veride kararlılığı kontrol et. Kümeleme gürültüde bile **her zaman** küme bulur. Segment, ancak birisi ona farklı davranacaksa yararlıdır.
