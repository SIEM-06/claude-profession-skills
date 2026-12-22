# Modeller, ayar ve hatlar

Model seçerken veya ayarlarken, zaman serisi tahmini yaparken, öneri sistemi kurarken ya da notebook'u koda çevirirken oku.

## 1. Eksiksiz ve sızıntısız bir başlangıç

scikit-learn 1.10 ile denendi. Önce kurulu sürüme bak; örneğin yeni `LogisticRegression` sürümleri düzenlileştirmeyi eskilerden farklı yönetir.

```python
from sklearn.compose import make_column_selector, make_column_transformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

num = make_column_selector(dtype_include=["number", "bool"])
cat = make_column_selector(dtype_include=["category"])
assert set(num(X)) | set(cat(X)) == set(X.columns), "unselected columns would be dropped silently"

linear = make_pipeline(
    make_column_transformer(
        (make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), num),
        (OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20), cat),
    ),
    LogisticRegression(max_iter=2000),
)
boosted = HistGradientBoostingClassifier(
    learning_rate=0.05, max_iter=2000, early_stopping=True,
    categorical_features="from_dtype", random_state=0,
)

cv = StratifiedKFold(5, shuffle=True, random_state=0)   # or a time or group split; for groups also pass groups= below
for name, model in {"dummy": DummyClassifier(), "linear": linear, "boosted": boosted}.items():
    r = cross_validate(model, X, y, cv=cv, scoring=["average_precision", "roc_auc", "neg_log_loss"])
    print(f"{name:8s}", "  ".join(f"{k[5:]} {v.mean():.3f} ± {v.std():.3f}"
                                   for k, v in r.items() if k.startswith("test_")))
```

İki not. `X` içindeki kategoriler pandas `category` sütunu olmalı; bu boosting modeli sütun başına en çok 255 değer kabul eder. Fazlası için seyrek değerleri birleştir, sütunu kodla (`features.md`) ya da LightGBM veya CatBoost kullan. Ayrıca buradaki `early_stopping=True` eğitim katından **rastgele** bir doğrulama parçası ayırır; zamana bağlı ya da gruplu veride bu iyimserdir. O durumda daha ileri tarihli ya da ayrılmış gruplardan oluşan kendi setini `fit(X, y, X_val=..., y_val=...)` ile ver (yeni scikit-learn sürümleri kabul eder) ya da iterasyon sayısını kendi katlarında bul.

## 2. Gradient boosting ayarı

Sıra, arama aracından daha önemlidir:

1. Öğrenme oranı 0,05-0,1, çok iterasyon, bölmeye uygun doğrulama setinde erken durdurma.
2. Ağaç karmaşıklığı: yaprak sayısı (15-255) ve yaprak başına en az örnek (20 ile birkaç yüz). Kazancın çoğu buradadır.
3. Satır ve sütun alt örneklemesi (0,6-1,0).
4. L1 ve L2 düzenlileştirme.
5. En sonda öğrenme oranını yarıya indir, iterasyonu artır.

- 30-100 denemelik rastgele ya da Bayesçi arama, ızgara aramasını geçer. Öğrenme oranını ve düzenlileştirmeyi logaritmik ölçekte örnekle.
- Ayarı yalnızca geliştirme verisinde yap. 100 denemenin en iyisi yukarı yanlıdır; hiçbir denemenin görmediği veride doğrula.
- Getiriyi aynı katlarda, ayarlı ve ayarsız model arasındaki kat bazlı farklarla ölç. Ortalama fark, bu farkların yayılımı yanında küçükse ya da kararı değiştirmeyecek kadar azsa dur. Özelliklere ve etiketlere bak.
- Seçtikten sonra bütün geliştirme verisiyle, yaklaşık bulunan iterasyon sayısında yeniden eğit.

## 3. Boosting dışında bir şey ne zaman

| Durum | Düşün |
|---|---|
| Eğitim aralığının dışına çıkmak gerekiyor (yıllarca artan fiyat) | Doğrusal model ya da fark veya oran üzerinde boosting. Ağaçlar gördüğünün ötesinde değer tahmin edemez |
| Etkinin yönü biliniyor | Boosting kütüphanesinde monotonluk kısıtı |
| Sayım, hasar tutarı, çok sayıda sıfır | Poisson ya da Tweedie amaç fonksiyonu |
| Nokta değil aralık gerekiyor | Kantil kaybı ya da ayrılmış veride konformal tahmin |
| Olaya kadar geçen süre, henüz bitmemiş vakalar | Sağkalım modelleri; bitmemiş vakayı negatif etiketleme |
| Küçük tablo verisi | Doğrusal model ya da lisansı kullanımına izin veriyorsa önceden eğitilmiş tablo modeli |
| Çok büyük veri, çok küçük gecikme | Hash'lenmiş ve çaprazlanmış özelliklerle doğrusal model |

Düz tablo verisinde derin öğrenme, aynı katlarda ayarlanmış boosting'e karşı bedelini hak etmelidir.

## 4. Zaman serisi tahmini

- **Temel çizgiler:** son değer, geçen sezonun aynı dönemi, hareketli ortalama. Kısa ve gürültülü serilerde mevsimsel naif tahmini geçmek zordur; ilk hedef odur.
- **Geriye dönük test:** birkaç tahmin başlangıcı al, her birinde yalnızca o gün bilineni kullan, iş hangi ufku kullanıyorsa o ufukta ölç.
- **Ufuk disiplini:** 14 gün sonrasını tek seferde tahmin ediyorsan kullanabileceğin en yeni gecikme 14 gündür. Lag 1 kullanmak sızıntıdır; özyinelemeli tahmin yapıyorsan testi de özyinelemeli yap.
- **Önceden bilinen girdiler** (takvim, planlı kampanya, fiyat) gelecekteki değerlerini kullanabilir. Hava durumunda yalnızca o gün elde olan *tahmin* kullanılabilir.
- **Metrikler:** hacim için MAE ya da WAPE, seriler arası karşılaştırma için MASE (1'in üstü naif tahminden kötü), kantiller için pinball kaybı. MAPE sıfıra yakın patlar ve düşük tahmini kayırır.
- **Stok ve personel kantil ister.** Yok satmanın bedeli fazla stokun dört katıysa %80 kantilinde sipariş ver: 4 / (4 + 1).
- Satış talep değildir. Rafın boşaldığı günde, biraz satış olmuş olsa bile, talep **en az** satılan kadardır. Bu günleri işaretle. Atmak tahmini aşağı çeker, çünkü stok en yoğun günlerde biter; kaçan talebi saatlik satıştan ya da benzer şubelerden tahmin et ya da sansürlü değer kabul eden bir kayıp kullan.

## 5. Sıralama ve öneri

1. Genel ve segment bazında popülerlik temel çizgidir. Pek çok sistem onu çok az geçer.
2. Ölçek büyüyünce iki aşama: **aday getirme** (birlikte görülme, matris ayrıştırma ya da embedding ile yüzlerce aday), sonra **sıralama** (kullanıcı, ürün ve bağlam özellikli boosting), sonra iş kuralları (stok, çeşitlilik, zaten alınmış).
3. Zamana göre böl. Aday getirmeyi recall@k, sıralamayı NDCG@k ile ölç.
4. Kayıtlı tıklamalar, konuma ve neyin gösterildiğine göre yanlıdır. Yalnızca tıklamayı değil konumu ve gösterilen bütün ürünleri kaydet. Offline kazanç çoğu zaman canlıda tutmaz; A/B testi planla.
5. Yeni ürünlere gösterim payı ayır, yoksa hiç veri toplayamazlar.
6. Soğuk başlangıç: yeni kullanıcı ve ürünlerde içerik özellikleri ve popülerlik.

## 6. Notebook'tan hatta

```text
project/
  config.yaml         veri tarihleri, özellikler, parametreler, eşikler
  src/features.py     saf fonksiyonlar, eğitimde ve serviste ortak
  src/train.py        yükle -> doğrula -> böl -> eğit -> değerlendir -> kaydet
  src/predict.py      modeli yükle -> girdiyi doğrula -> puanla
  tests/              özellik birim testleri, uçtan uca küçük çalıştırma
  model_card.md
```

Gerçek hataları yakalayan testler:

- Elle hesaplanmış beş satırda özellik fonksiyonu; boş değerler ve tam zaman sınırına denk gelen bir satır dahil.
- 200 satırla eğitim saniyeler içinde uçtan uca çalışıyor.
- Kaydedilip yeniden yüklenen model aynı tahminleri veriyor.
- Karıştırılmış etiketler temel çizgi düzeyinde skor veriyor. Vermiyorsa bir şey sızıyor.
- Önemsiz olması gereken bir girdiyi (satır sırası, kimlik) değiştirmek tahmini değiştirmiyor.

**Model dosyası güvenliği:** pickle ve joblib dosyaları yüklenirken kod çalıştırır. Yalnızca güvendiğin dosyaları yükle; dosya güven sınırını aşıyorsa çalıştırılamayan bir biçim seç (boosting kütüphanesinin kendi JSON veya metin biçimi, ONNX ya da skops). Kütüphane sürümlerini modelle birlikte kaydet.
