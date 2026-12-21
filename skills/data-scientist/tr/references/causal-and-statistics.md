# Nedensel sorular ve istatistik modelleri

Deney yokken, regresyon açıklamak için kullanılırken ya da test seçerken oku.

## 1. Önce çiz

Müdahaleyi ve sonucu neyin etkilediğini küçük bir diyagramla yaz. Sonra neye göre düzeltme yapılacağına karar ver.

| Rol | Örnek (arama, ayrılmayı azaltıyor mu?) | Düzelt? |
|---|---|---|
| Karıştırıcı: ikisini de etkiler | Önceki şikayetler | Evet |
| Aracı: yolun üstünde | Aramadan sonraki memnuniyet | Toplam etki için hayır |
| Çarpıştırıcı: ikisinden de doğar | "Çıkış anketini yanıtladı" | Hayır, yanlılık yaratır |
| Yalnızca müdahaleyi etkiler | Hangi temsilcinin nöbette olduğu | Hayır; belki araç değişken |
| Yalnızca sonucu etkiler | Sözleşme türü | Evet, hassasiyeti artırır |

Bu yüzden "eldeki her şeyi kontrol et" yanlıştır. Yalnızca müdahaleden **önce** ölçülen değişkenleri kullan.

## 2. Tasarımlar ve inanmanı istedikleri

| Tasarım | Ne zaman | Neye inanmalısın | Kontrol |
|---|---|---|---|
| Regresyon, eşleştirme, ağırlıklandırma | Birimlerin neden müdahale aldığına dair iyi veri | Ölçülmemiş karıştırıcı yok | Örtüşme, ağırlıktan sonra denge, gizli etkene duyarlılık |
| Farkların farkı | Bir grup bilinen anda değişti | Değişiklik olmasa ikisi paralel giderdi | Önceki eğilimler, sahte tarihler, başka gruplar |
| Sentetik kontrol | Tek büyük birim, uzun geçmiş | Başkalarının birleşimi onu yansıtıyor | Önceki uyum, sahte birimler |
| Regresyon süreksizliği | Kesim puanına göre müdahale | Birimler sınırın çevresinde ince ayar yapamıyor | Kesimde yoğunluk, diğer değişkenler düzgün |
| Kesintili zaman serisi | Herkes için ani değişiklik | O sırada başka bir şey olmadı | Karşılaştırma serisi, mevsim, otokorelasyon |
| Araç değişken | Rastgele bir şey müdahaleyi itiyor | Sonucu yalnızca müdahale yoluyla etkiliyor | Gücü; gerisi gerekçe ister |

- **Başlangıç tarihleri farklı** farkların farkında, alışılmış iki yönlü sabit etkiler regresyonu, etkiler değişkense çok yanlı olabilir. Kademeli başlangıç için geliştirilmiş tahminci kullan.
- Benzer geçmiş eğilimler varsayımı destekler, kanıtlamaz.
- Standart hataları müdahalenin atandığı düzeyde kümele. Az kümede (yaklaşık 30-40'ın altı) olağan hatalar fazla küçüktür; wild cluster bootstrap ya da CR2 gibi küçük örnek düzeltmesi kullan.
- Duyarlılık cümlesi yaz: gizli bir etken bu etkiyi silmek için ne kadar güçlü olmalıydı?

**Tek başına öncesi ve sonrası** en zayıf tasarımdır: mevsim, eğilim ve **ortalamaya dönüş** (en kötü şubeler zaten düzelir) başarı gibi görünür.

**Şöyle söyle:** "[İnanç] varsayımıyla kampanya satışları yaklaşık X artırdı (aralık). Başlıca tehdit [tehdit]; [kontrol] bunun lehine ya da aleyhine."

## 3. Açıklamak için regresyon

- Değişkenleri adım adım seçimle değil diyagramdan seç. p değerine göre seçim, sonraki bütün p değerlerini geçersiz kılar.
- Katsayının anlamı: **modeldeki** diğer değişkenlerde benzer vakalar arasında, X'in bir birimi için sonuçtaki fark. Tablodaki diğer katsayılar genelde nedensel etki değildir.
- Artıkları tahmin değerlerine karşı çiz, tek noktaların etkisine ve eğriliğe bak. Varsayılan olarak dayanıklı standart hata, satırlar birbirine aitse kümelenmiş hata kullan.
- Lojistik regresyon: odds oranını olasılık değişimine çevir. 2'lik odds oranı, olay nadir değilse "iki kat olası" demek değildir.
- İlişkili değişkenler tahmini değil tek tek katsayıları belirsizleştirir. Birleştir ya da bunu söyle.
- Etkileşim terimleri: ham katsayıyı değil anlamlı değerlerdeki etkiyi göster.

```python
import statsmodels.formula.api as smf

fit = smf.ols("spend ~ treated + tenure + C(region)", data=df).fit(
    cov_type="cluster", cov_kwds={"groups": df["store_id"]})     # no missing values in these columns
print(fit.params["treated"], fit.conf_int().loc["treated"].tolist())
```

## 4. Hangi test?

| Karşılaştırma | Olağan seçim | Varsayım tutmuyorsa |
|---|---|---|
| İki bağımsız ortalama | Welch t-testi | Bootstrap; permütasyon testi |
| İki eşli ortalama | Farklarda eşli t-testi | Wilcoxon işaretli sıra |
| İki oran | Fark için aralık | Küçük sayılarda Fisher ya da Barnard |
| Birkaç ortalama | ANOVA, sonra düzeltmeli planlı karşılaştırmalar | Kruskal-Wallis |
| Kategoriler | Ki-kare | Fisher; nadir hücreleri birleştir |
| İki sayının ilişkisi | Grafikle Pearson | Spearman |
| Zaman başına sayım | Poisson; varyans ortalamayı aşıyorsa negatif binom | |
| Olaya kadar süre | Kaplan-Meier, Cox | |

Karar vermek için normallik testi yapma; büyük örnekte her şeyi, küçükte hiçbir şeyi reddeder. Grafiğe bak. Bağımsızlık normallikten çok daha önemlidir.

**Bootstrap** neredeyse her istatistik için aralık verir: bağımsız birimleri yeniden örnekle, hesapla, yüzdelikleri al. En büyük değer gibi uçlarda ve çok az birimde çalışmaz.

## 5. Sık yanlış kullanılan sözler

- **p değeri:** etki yokken (ve model geçerliyken) en az bu kadar uç veri görme olasılığı. Hipotezin doğru olma olasılığı değil.
- **%95 aralık:** yöntem, tekrarların %95'inde gerçek değeri kapsar. Günlük raporda "veriyle uyumlu değerler" iyi bir anlatımdır.
- Testten sonra gözlenen etkiden hesaplanan **güç** hiçbir şey katmaz. Aralığa bak.
- **Bayesçi** sonuç, önsel verildiğinde "B'nin daha iyi olma olasılığı" demeye izin verir. Önseli yaz, bir başkasını da göster.
- **İki sonucu karşılaştırmak:** "erkeklerde anlamlı, kadınlarda değil", ikisi arasında fark olduğunu göstermez. Farkı test et.

## 6. Küçük sayılar

Yaklaşık 30 birimin altında: her noktayı göster, kesin yöntem ya da bootstrap kullan, alt gruplardan kaçın, yüzdeden kaçın ("%43" değil "7'de 3"). n vakada sıfır olay: %95 üst sınır yaklaşık 3/n.
