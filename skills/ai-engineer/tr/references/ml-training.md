# Klasik ML ve model eğitimi

Tablo verisi tahmini, zaman serisi tahmini, etiketli veriyle sınıflandırma veya model eğitimi içeren herhangi bir iş için bunu oku.

## Eğitimden önce

- **Tahmini kesin tanımla:** ne tahmin ediliyor, hangi anda, yalnızca o anda mevcut olan bilgiyle. Sızıntıların çoğu bu adım atlandığı için olur.
- **Baseline:** basit bir kural (çoğunluk sınıfı, son değer, basit bir sezgisel kural). Model bunu açıkça geçmiyorsa ortada henüz bir model yoktur.
- **Veriyi keşfet:** boyut, eksik değerler, kopyalar, sınıf dengesi, etiket kalitesi, zaman içinde nasıl değiştiği. Yalnızca özet istatistikleri değil ham satırları oku.

## Veriyi bölmek

- Eğitim, doğrulama ve test. Doğrulamada ayar yap, testte raporla, teste nadiren dokun.
- Zamana bağlı veri: modelin gelecekte test edilmesi için zamana göre böl.
- Gruplu veri (müşteri veya hasta başına birden çok satır): her grubu tek bir bölmede tut.
- Ön işlemeyi (ölçekleme, kodlama, eksik doldurma) yalnızca eğitim bölmesinde öğren; sızmaması için tercihen bir pipeline nesnesi içinde.

## Model seçmek

| Veri | Güçlü ilk tercih |
|---|---|
| Tablo | Gradient boosted ağaçlar (XGBoost, LightGBM, CatBoost); yorumlanabilir baseline olarak lojistik veya doğrusal regresyon |
| Metin sınıflandırma | Embedding artı doğrusal model veya prompt'lu LLM; hacim ya da maliyet gerektirirse küçük bir transformer'ı fine-tune et |
| Görüntü, ses | Önceden eğitilmiş model, fine-tune edilmiş; sıfırdan eğitim nadiren haklı çıkar |
| Zaman serisi | Önce naif ve mevsimsel baseline'lar, sonra gecikme (lag) özellikleriyle boosted ağaçlar, sonra özel modeller |

Eşiği karşılayan en basit modeli tercih et: daha hızlı eğitilir, hataları daha görünürdür ve açıklaması daha kolaydır.

## Eğitim disiplini

- Çalıştırmaları tekrarlanabilir yap: sabit seed'ler, sabitlenmiş kütüphane sürümleri, dosyalarda yapılandırma, kayıtlı veri sürümü.
- Deneyleri (parametreler, metrikler, çıktılar) bir araçta ya da en azından bir tabloda takip et.
- Eğitim ve doğrulama eğrilerini birlikte izle. Eğitim iyileşirken doğrulama kötüleşiyorsa: aşırı öğrenme (daha fazla veri, düzenlileştirme, daha basit model, erken durdurma). İkisi de kötüyse: eksik öğrenme veya veri sorunu.
- Derin öğrenmede: önce hattın çalıştığını kanıtlamak için tek bir küçük batch'i ezberlet, sonra ölçeği büyüt. Egzotik şeylerden önce öğrenme oranını kontrol et.
- Dengesiz sınıflar: uygun metrikler (precision/recall, PR-AUC), sınıf ağırlıkları veya yeniden örnekleme kullan ve karar eşiğini her hata türünün iş maliyetine göre seç.

## Sonuçlar yanlış göründüğünde

- **Fazla iyi:** sızıntıdan şüphelen. Etiketten türetilmiş özellikleri, bölmeler arası kopyaları ve gelecek bilgisini kontrol et.
- **Çevrimdışı iyi, canlıda kötü:** eğitim verisi canlıyla uyuşmuyor (farklı dağılım, farklı ön işleme, bayat özellikler). İkisi arasındaki özellik dağılımlarını karşılaştır.
- **Çalıştırmalar arasında kararsız:** veri seti bu sonuç için fazla küçük veya gürültülü; çapraz doğrulama kullan ve yayılımı raporla.

## Sorumlu kullanım

Performansı yalnızca genelde değil ilgili alt gruplar bazında da kontrol et. Modelin neyle eğitildiğini, ne için kullanılmaması gerektiğini ve bilinen sınırlarını belgele (kısa bir model kartı). İşe alım, kredi veya sağlık gibi insanları etkileyen kararlarda adalet, açıklanabilirlik ve yasal gereklilikleri erkenden gündeme getir; bunlar ülkeye göre değişir ve yetkin bir incelemeye ihtiyaç duyar.
