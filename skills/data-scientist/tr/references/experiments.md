# Deneyler

A/B testi planlarken, kontrol ederken ya da yorumlarken oku.

## 1. Başlamadan yazılan plan

```text
Hipotez        [Kanıt] nedeniyle [değişikliğin] [kimde] [metriği] oynatacağına inanıyoruz
Birim          Kullanıcı (sayfa görüntüleme değil), kararlı kimliğin hash'iyle atanır
Varyantlar     A: bugünkü. B: tam olarak tek değişiklik
Ana metrik     Tek, tanımı ve penceresiyle
Koruyucular    Ne, ne kadar kötüleşmemeli
Elde etmeye değer en küçük etki
Büyüklük, süre Aşağıdaki hesaptan, tam hafta olarak
Analiz         Yöntem, hariç tutulanlar, önceden seçilmiş segmentler
Karar kuralı   ... ise yayınla / ... ise durdur / belirsizse ...
```

Karar kuralını belirsiz sonuç için de doldur. En sık çıkan sonuç odur.

## 2. Kaç kişi?

```python
from math import ceil
from scipy.stats import norm

def n_per_group(p: float, lift_abs: float, alpha=0.05, power=0.80) -> int:
    """Two-sided test of two proportions, equal groups."""
    q = p + lift_abs
    z = norm.ppf(1 - alpha / 2) + norm.ppf(power)
    return ceil(z**2 * (p * (1 - p) + q * (1 - q)) / lift_abs**2)

n_per_group(0.05, 0.005)     # 5.0% to 5.5%: 31,231 per group
```

- Yakalamak istediğin etkiyi yarıya indirmek yaklaşık **dört kat** örneklem ister.
- Ortalamalar için: grup başına n ≈ 16 × varyans ÷ fark² (%80 güç, iki yönlü %5).
- **Trafik sabit mi?** Tersine çevir: yakalanabilir en küçük fark ≈ 4 × √(varyans ÷ grup başına n); oranda varyans p(1 − p).
- **Grup bazında atama** (şube, okul, bölge): n'yi tasarım etkisi 1 + (m − 1) × ICC ile çarp; m küme boyutu, ICC küme içi benzerlik. m = 50 ve ICC = 0,05 için 3,45 kat gerekir. Boyutları çok farklı kümeler daha fazlasını ister: m yerine m × (1 + CV²) kullan; CV, boyutların standart sapması ÷ ortalaması. Yaklaşık 40 kümenin altında t değerleriyle ya da simülasyonla planla.
- **Kullanıcı bazında atama, oturum ya da sipariş bazında ölçüm:** o formülü kullanma. Y ve X kullanıcının pay ve paydası, R = ort(Y) ÷ ort(X) olsun; varyans = (var(Y) + R² var(X) − 2R kov(X, Y)) ÷ ort(X)² değerini ortalamalar formülüne koy; çıkan n **kullanıcı** sayısıdır.
- **Süre:** gereken kullanıcı = grup başına n × grup sayısı. Günlük kullanıcıya bölme, çünkü aynı insanlar geri gelir: geçmişte 1, 2, 3 ve 4 haftada kaç **farklı** uygun kullanıcıya ulaşıldığına bak. Tam haftalar çalıştır, genelde iki ya da daha çok; sonra okumadan önce metriğin kendi penceresini bekle (7 günlük dönüşüm için 7 gün).
- **Trafik yetmiyor mu?** Daha cesur değişiklik dene, değişikliğe daha yakın metrik seç, varyansı azalt, daha büyük en küçük etkiyi kabul et ya da test etme: başka kanıtla karar ver, öncesini ve sonrasını alçakgönüllülükle ölç. Güçsüz test yapıp fal bakma. Onun "kazançları" ortalamada abartılıdır.

**Varyans azaltma (CUPED):** aynı kullanıcının test öncesi davranışıyla açıklanan kısmı çıkar. Kazanç ρ korelasyonuna bağlıdır: varyans (1 − ρ²) katına iner. Yalnızca atamadan **önceki** veriyi kullan.

## 3. Sonucu okumadan önce

1. **Örneklem oranı kontrolü.** 50/50 planlandı, 50.000 ve 51.500 mü geldi? Ki-kare p değeri milyonda 2,5 civarıdır: atamada, kayıtta ya da yönlendirmede bir şey bozuk. Testi yorumlama, nedenini bul. Burada p < 0,001 gibi katı bir sınır olağandır.
2. Kullanıcılar gerçekten gördü mü? Atanan herkesi analiz et (ya da iki grupta aynı biçimde kaydediliyorsa farkın başladığı noktaya ulaşan herkesi), asla yalnızca "özelliği kullananları" değil.
3. A/A testi ya da önceki dönem fark göstermiyor muydu?
4. Kayıt iki grupta eşit mi? Botlar, çalışanlar ve kesintiler aynı biçimde mi çıkarıldı?

## 4. Analiz

```python
import numpy as np
from scipy.stats import norm

def diff_in_proportions(x_a, n_a, x_b, n_b, level=0.95):
    pa, pb = x_a / n_a, x_b / n_b
    se = np.sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    z = norm.ppf(0.5 + level / 2)
    d = pb - pa
    return d, (d - z * se, d + z * se)
```

- **Atama biriminde analiz et.** Kullanıcıya atanmış ama oturum ya da sipariş başına ölçülüyorsa delta yöntemini ya da **kullanıcı** bootstrap'ini kullan. Oturumları bağımsız saymak aralığı fazla daraltır.
- Çarpık ciro: ortalama üzerinde Welch t-testi büyük örnekte çalışır; bootstrap ile kontrol et. Uç değerleri sınırlamak önceden kararlaştırıldıysa olur. Sıra testi "ortalama ciro artıyor mu?"dan başka bir soruyu yanıtlar.
- **Az olay** (bir grupta yaklaşık 10'un altında başarı ya da başarısızlık): yukarıdaki formül çöker, 20'de 0'a karşı 20'de 0 için kesinlik bile iddia eder. statsmodels'tan `confint_proportions_2indep(x_b, n_b, x_a, n_a, method="newcomb", compare="diff")` kullan; orada ±0,16 verir.
- Mutlak ve göreli değişimi, ikisini de aralığıyla ver. Göreli aralığı, mutlak sınırları A'nın oranına bölerek bulma; o oran da belirsizdir. Oranlarda `confint_proportions_2indep(x_b, n_b, x_a, n_a, compare="ratio", method="score")` çağır ve 1 çıkar (`newcomb` yalnızca `diff` için var). A'da hiç olay yoksa oran anlamsızdır. Diğer metriklerde kullanıcı bootstrap'i yap.
- **Koruyucu metrikler:** "anlamlı değil" geçti demek değildir. Koruyucu, aralığı planda kararlaştırılan zararı dışladığında geçer (non-inferiority).

| Aralık | Yorum |
|---|---|
| Tamamı yararlı en küçük etkinin üstünde | Yayınla |
| Sıfırın üstünde ama önemsiz etkileri de içeriyor | Gerçek. Tahmin yararlıysa ve değişikliği tutmak ucuzsa yayınla; değilse maliyeti tart |
| Sıfırı ve yararlı etkileri içeriyor | Belirsiz: test söyleyemeyecek kadar küçüktü |
| Sıfırı içeriyor, yararlı etkileri dışlıyor | Yararlı etki olası değil: bırak |
| Sıfırın altında | Zararlı: durdur |

Olağan başarı ikinci satırdır. `n_per_group` **sıfırı** dışlamak için %80 şans verir; gerçek kazanç yararlı en küçük etkiye eşitse aralığın tamamı yalnızca %2,5 olasılıkla bu etkinin üstünde kalır. Karar, aralığın tamamının bir eşiğin üstünde olmasını istiyorsa testi beklenen kazanç eksi eşik için boyutlandır.

## 5. Kendini kandırmanın yaygın yolları

- **Gözetleyip** ilk p < 0,05'te durmak: çok bakışta yanlış alarm oranı %5'in çok üstüne çıkar. Süreyi sabitle ya da bakmak için tasarlanmış sıralı yöntem kullan.
- **Çok metrik ve segment.** 20 bağımsız karşılaştırmada gerçek etki yokken en az bir "anlamlı" çıkma olasılığı %64'tür. Düzelt (azsa Holm, çoksa Benjamini-Hochberg) ya da keşif de.
- Genel sonuç sıfırken **segment kazançları:** etkileşimi test et, sonra yeni veride tekrarla.
- **Yenilik ve öğrenme etkisi:** etkiyi ilk görmeden bu yana geçen güne göre çiz.
- **Karışma:** pazaryerleri, sosyal özellikler, ortak stok. Bir grubun kazancı öbürünün kaybıdır. Bölgeye, zaman dilimine ya da kümeye göre ata ve o düzeyde analiz et.
- **Kazananın laneti:** kazandığı için seçilen testlerin ölçülen etkisi ortalamada fazla yüksektir. Toplamı denetlemek için değişikliği almayan küçük bir grup tut.
- **B'de birkaç değişiklik:** paketin işe yaradığını öğrenirsin, nedenini değil.

## 6. Rastgele atama mümkün değilse

Bölge bölge aç (mümkünse rastgele seçilmiş), zaman dilimlerinde açıp kapat, teşvik tasarımı kullan ya da `causal-and-statistics.md` içindeki yöntemlere geç. Erken sor; yayın planındaki küçük bir değişiklik çoğu zaman ölçümü mümkün kılar.
