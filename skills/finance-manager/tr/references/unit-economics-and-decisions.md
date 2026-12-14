# Birim ekonomisi ve karar analizi

Marj, başa baş ya da müşteri ekonomisi hesaplarken, bir fiyat değişikliğini ya da indirimi değerlendirirken, bir yatırımı, işe alımı ya da üret ya da satın al tercihini tartarken ya da abonelik metriklerini okurken bu dosyayı oku.

Burada anılan kıyas değerleri, tarihleriyle birlikte yayımlanmış anketlerden gelen yön bilgisidir. Sektöre, büyüklüğe ve yıla göre değişir. Birini standart olarak kullanmadan önce güncel rakamlara bak ve işletmenin kendi geçmişini tercih et.

## İçindekiler

1. Marj sözlüğü
2. Katkı payı ve başa baş
3. Fiyat ve indirim aritmetiği
4. Müşteri ekonomisi: CAC, LTV, geri ödeme
5. Abonelik metrikleri
6. Kohortlar
7. Karar kuralları: ilgili maliyetler
8. Yatırım değerlendirme: geri ödeme, NPV, IRR
9. Örnek kararlar
10. Ürün ve müşteri bazında kârlılık

## 1. Marj sözlüğü

```text
Gelir
- Satılan malın maliyeti (satılanın doğrudan maliyetleri)
= Brüt kâr                              Brüt marj % = Brüt kâr / Gelir
- Faaliyet giderleri (satış, pazarlama, yönetim, Ar-Ge)
= Faaliyet kârı (FVÖK)                  Faaliyet marjı % = FVÖK / Gelir
+ Amortisman ve itfa payları
= FAVÖK
- Faiz, - Vergi
= Net kâr                               Net marj % = Net kâr / Gelir
```

**Marj, kâr ekleme oranı (markup) değildir.**

```text
Marj %           = (Fiyat - Maliyet) / Fiyat
Kâr ekleme %     = (Fiyat - Maliyet) / Maliyet
Hedef marjdan fiyat = Maliyet / (1 - Marj %)
```

Maliyet 60, fiyat 100: marj yüzde 40, kâr ekleme yüzde 66,7. 60 maliyet üzerinden yüzde 40 marj için fiyat 60 / 0,6 = 100'dür; 60 x 1,4 = 84 değil. İkisini karıştırmak en yaygın fiyatlama hatalarındandır.

Satılan malın maliyetine neyin girdiğine karar verilmeli ve bu sabit tutulmalıdır: malzeme, doğrudan işçilik, müşteriye kargo, ödeme komisyonları, yazılımda barındırma ve üçüncü taraf kullanım maliyetleri, müşteriye hizmet teslimatın parçasıysa destek personeli. Brüt marj söylerken tanımı da söyle.

FAVÖK nakit akışı değildir: işletme sermayesini, yatırım harcamasını, vergiyi ve borç servisini yok sayar. Nakit diye sunma.

## 2. Katkı payı ve başa baş

```text
Birim katkı payı          = Fiyat - Birim değişken maliyet
Katkı payı oranı          = Birim katkı payı / Fiyat
Başa baş adedi            = Sabit giderler / Birim katkı payı
Başa baş geliri           = Sabit giderler / Katkı payı oranı
Hedef kâr için adet       = (Sabit giderler + Hedef kâr) / Birim katkı payı
Güvenlik marjı %          = (Gerçekleşen ya da planlanan gelir - Başa baş geliri) / Gerçekleşen ya da planlanan gelir
Faaliyet kaldıracı        = Toplam katkı payı / Faaliyet kârı
```

Örnek: fiyat 80, değişken maliyet 32, aylık sabit gider 24.000.

```text
Birim katkı payı     = 80 - 32 = 48
Katkı payı oranı     = 48 / 80 = %60
Başa baş adedi       = 24.000 / 48 = ayda 500 adet
Başa baş geliri      = 24.000 / 0,60 = 40.000
650 adette kâr       = 650 x 48 - 24.000 = 7.200
Güvenlik marjı       = (52.000 - 40.000) / 52.000 = %23,1
Faaliyet kaldıracı   = 31.200 / 7.200 = 4,3 (hacimdeki %10'luk değişim kârı yaklaşık %43 oynatır)
```

Birden çok ürün varsa beklenen karışımdaki ağırlıklı ortalama katkı payını kullan ve karışım değişirse başa başın da değişeceğini söyle.

Yüksek faaliyet kaldıracı, kârın başa başın üstünde hızla büyümesi, altında hızla düşmesi demektir. İşletmenin sabit giderleri yüksekse bunu adıyla söyle.

## 3. Fiyat ve indirim aritmetiği

**Bir fiyat indirimi ne kadar ek hacim ister** (toplam katkı payını aynı tutmak için):

```text
Gereken hacim artışı % = İndirim % / (Katkı payı oranı % - İndirim %)
```

**Bir fiyat artışı ne kadar hacim kaybını kaldırır:**

```text
Katlanılabilir hacim kaybı % = Fiyat artışı % / (Katkı payı oranı % + Fiyat artışı %)
```

Hızlı bakış tablosu (fiyat indiriminden sonra gereken ek hacim):

| Katkı payı oranı | %5 indirim | %10 indirim | %15 indirim | %20 indirim |
|---|---|---|---|---|
| %30 | +%20 | +%50 | +%100 | +%200 |
| %40 | +%14 | +%33 | +%60 | +%100 |
| %50 | +%11 | +%25 | +%43 | +%67 |
| %60 | +%9 | +%20 | +%33 | +%50 |

Fiyat artışından sonra kaybedilebilecek hacim:

| Katkı payı oranı | %5 artış | %10 artış | %15 artış |
|---|---|---|---|
| %30 | -%14 | -%25 | -%33 |
| %40 | -%11 | -%20 | -%27 |
| %50 | -%9 | -%17 | -%23 |
| %60 | -%8 | -%14 | -%20 |

Fiyat çoğu işletmede en güçlü kâr kaldıracıdır, çünkü değişiklik doğrudan kâra düşer. Bir indirim önerildiğinde bu hesabı göster. Gündeme getirilecek diğer noktalar:

- İndirim müşteriyi bir sonrakini beklemeye alıştırır ve adil fiyat algısını yeniden kurar.
- Mümkünse fiyat dışında bir şey sun: daha uzun süre, daha hızlı ödeme, ek kapsam, daha küçük paket.
- Bir nedene dayanan (yıllık peşin ödeme, hacim taahhüdü, referans çalışması) ve bitiş tarihi olan indirim savunulabilir; bu ayı kapatmak için yapılan indirim bir alışkanlıktır.
- Mevcut müşterilere fiyat artışı: riske göre gruplandır, önceden bildir, son fiyattan beri eklenen değeri anlat ve kaybı bir aralık olarak modelle.
- Fiyat testleri temiz karşılaştırma grupları ve yeterli hacim ister; yoksa sonucun yalnızca fikir verici olduğunu söyle.
- Fiyat değişikliklerinin sözleşme koşullarına ve fiyat beyanlarına ilişkin tüketici mevzuatına uygunluğunu kontrol et: yerelde doğrulanacak.

## 4. Müşteri ekonomisi: CAC, LTV, geri ödeme

```text
CAC (müşteri edinme maliyeti) = Bir dönemdeki satış ve pazarlama gideri / O dönemde kazanılan yeni müşteri
        Tam yüklü: maaşlar, komisyonlar, araçlar, ajanslar, reklam harcaması, etkinlikler dahil.
        Harmanlanmış mı (tüm yeni müşteriler) yoksa ücretli mi (yalnızca ücretli kanallardan gelenler) olduğunu belirt.

Müşteri başına aylık brüt kâr = Müşteri başına aylık ortalama gelir x Brüt marj %

LTV (yaşam boyu değer, basit biçim) = Müşteri başına aylık brüt kâr / Aylık kayıp oranı
        Beklenen ömür (ay) = 1 / aylık kayıp oranı

CAC geri ödeme süresi (ay) = CAC / Müşteri başına aylık brüt kâr

LTV / CAC oranı = LTV / CAC
```

Örnek: bir çeyrekte satış ve pazarlamaya 30.000 harcandı, 60 yeni müşteri kazanıldı; her biri yüzde 80 brüt marjla ayda 50 ödüyor; aylık kayıp yüzde 2,5.

```text
CAC              = 30.000 / 60 = 500
Aylık brüt kâr   = 50 x 0,80 = 40
Ömür             = 1 / 0,025 = 40 ay
LTV              = 40 / 0,025 = 1.600
Geri ödeme       = 500 / 40 = 12,5 ay
LTV / CAC        = 1.600 / 500 = 3,2
```

Bu rakamlarla birlikte gitmesi gereken uyarılar:

- **LTV brüt kâr üzerinden hesaplanır, asla gelir üzerinden değil.** Gelir bazlı LTV, müşterinin değerini ona hizmet etmenin maliyeti kadar şişirir.
- **Basit formül kaybın sonsuza kadar sabit olduğunu varsayar.** Gerçek kayıp genellikle başta en yüksektir ve düşer. Geçmişi kısa genç işletmelerde LTV bir tahmindir; ömrü sınırla (örneğin üç ile beş yıl) ve aralığı göster.
- **Geri ödeme süresi daha sağlam ölçüdür,** çünkü uzak gelecek hakkında varsayım gerektirmez ve nakdi belirleyen odur.
- **Zaman gecikmesi:** bu çeyrekte kazanılan müşteriler önceki dönemlerin harcamasından geldi. Uzun satış döngülerinde harcamayı müşterileri üreten dönemle eşleştir.
- **Harmanlanmış rakamlar gerçeği gizler.** Kanal ve müşteri segmenti bazında hesapla. Çoğu zaman bir kanal diğerini taşır.
- Plan o iş için birini işe almaksa **kurucuların ücretsiz emeğini sıfır sayma.**
- Abonelik yazılımı için sıkça anılan pratik kurallar (LTV / CAC oranının üç ve üstü olması, geri ödemenin kabaca 12 ile 18 ay içinde olması gibi) yasa değil, teamüldür. Nakit kısıtı olan bir işletme, oran ne olursa olsun daha kısa geri ödemeye ihtiyaç duyar.

Abonelik dışı işletmeler için:

```text
LTV = Ortalama sipariş tutarı x Brüt marj % x Müşterinin ömrü boyunca beklenen sipariş sayısı
İlk sipariş katkısı = Ortalama sipariş tutarı x Brüt marj % - Değişken teslimat maliyetleri - CAC
```

İlk sipariş CAC'yi karşılamıyorsa işletme tekrar alımlara bağımlıdır. Gereken tekrar alım oranını ve geri ödemeye kadar geçen ayı yaz.

## 5. Abonelik metrikleri

```text
MRR  = aktif müşterilerin aylık yinelenen ücretlerinin toplamı (yıllık sözleşmeler / 12)
ARR  = MRR x 12
Hariç: tek seferlik ücretler, hizmetler, sözleşmeyle yinelenmeyen kullanım (politikayı belirt)

MRR hareketi:
  Açılış MRR + Yeni + Genişleme - Daralma - Kaybedilen = Kapanış MRR

Müşteri (logo) kayıp oranı       = Dönemde kaybedilen müşteri / Dönem başı müşteri
Brüt gelir kayıp oranı           = (Kaybedilen MRR + Daralma MRR) / Açılış MRR
Brüt gelir elde tutma (GRR)      = (Açılış MRR - Kaybedilen - Daralma) / Açılış MRR      (%100'ü aşamaz)
Net gelir elde tutma (NRR)       = (Açılış MRR - Kaybedilen - Daralma + Genişleme) / Açılış MRR
        Aynı müşteri grubu üzerinde, genellikle 12 ay için ölçülür.

Aylıktan yıllık kayıp            = 1 - (1 - aylık kayıp)^12       (aylık %2, yıllık %24 değil, yaklaşık %21,5 eder)

Yakma çarpanı (burn multiple)    = Net yakılan nakit / Net yeni ARR        (düşük olan iyidir)
40 kuralı                        = Gelir büyümesi % + Kâr marjı %          (hangi marj olduğunu belirt: FAVÖK ya da serbest nakit akışı)
Sihirli sayı (magic number)      = Çeyrekteki net yeni ARR x 4 / Önceki çeyreğin satış ve pazarlama harcaması
Çalışan başına ARR               = ARR / Kadro
```

Nasıl okunur:

- %100'ün üstünde NRR, mevcut tabanın yeni müşteri olmadan büyüdüğü anlamına gelir; altındaysa yeni satış önce sızıntıyı doldurmak zorundadır.
- GRR sızıntıyı hiçbir şeyle süslemeden gösterir. Her zaman NRR'nin yanında göster.
- Kaybı gönüllü (müşteri ayrılmayı seçti) ve gönülsüz (başarısız ödemeler) diye ayır. Gönülsüz kayıp çoğu zaman ödeme tekrar denemeleri ve kart güncelleme hatırlatmalarıyla ucuza çözülür.
- Sipariş, faturalama, gelir ve nakit aynı sözleşme için dört ayrı rakamdır. Hangisinin gösterildiğini etiketle.

Yayımlanmış bir anketten yön bilgisi: Benchmarkit'in 2026 SaaS ve yapay zeka metrikleri raporu (342 B2B yazılım şirketiyle anket, 2025 verisi, bir satıcının özetine göre) medyan CAC geri ödemesini yaklaşık 16 ay, medyan brüt gelir elde tutmayı yaklaşık yüzde 84, medyan net gelir elde tutmayı kullanıma dayalı şirketlerde yaklaşık yüzde 108 ve kullanıcı lisansına dayalı şirketlerde yaklaşık yüzde 98, medyan büyümeyi yaklaşık yüzde 20 ve medyan 40 kuralı puanını yaklaşık 25 olarak bildirdi. Bunlar tek bir yıla ait, kendi kendini seçmiş bir örneklemin medyanlarıdır. Dayanmadan önce özgün rapordan ve güncel baskıdan doğrula.

## 6. Kohortlar

Kohort, aynı dönemde başlayan müşteri grubudur. Tüm müşterilerin ortalaması eski sadık müşterileri yenilerle karıştırır ve değişimi gizler. Kohort tablosu bunu gösterir:

```text
Başlangıç ayı   Müşteri   1. ay   2. ay   3. ay   6. ay   12. ay
Ocak             100      %92     %87     %84     %76     %65
Şubat            120      %90     %84     %80     %71
Mart             150      %85     %77     %72
```

Bir sütunu aşağı doğru oku: yeni kohortlar aynı yaşta eskilerden daha iyi mi yoksa daha kötü mü tutunuyor (burada: daha kötü; toplam müşteri sayısı artıyor olsa bile bu bir uyarıdır). Bir satırı yana doğru oku: eğri nerede düzleşiyor; düz kısım sadık tabandır. Kohortları müşteri sayısı kadar gelir için de kur; örneklem elverdiğinde edinme kanalı bazında da. Küçük kohortlar gürültülüdür: bunu söyle.

## 7. Karar kuralları: ilgili maliyetler

Yalnızca **seçenekler arasında farklılaşan ve gelecekte olan** maliyetler ve gelirler önemlidir.

- **Batık maliyetler yok sayılır.** Harcanmış olan, hangi seçenek seçilirse seçilsin aynıdır.
- **Fırsat maliyeti sayılır.** Bir kişiyi, makineyi ya da nakdi bir şey için kullanmak, bir sonraki en iyi şey için kullanmamak demektir.
- **Dağıtılmış genel gider,** gerçekten ortadan kalkmıyorsa bir ürünü bırakmakla tasarruf edilmez. Değişken maliyetini ve sabit giderlerin bir kısmını karşılayan bir ürünü bırakmak toplamı kötüleştirir.
- **Kapasite cevabı değiştirir.** Boş kapasite varken değişken maliyetin üstündeki her sipariş kâr ekler. Tam kapasitede sipariş, yerinden ettiğinden iyi olmalıdır: kıt kaynağın birimi başına katkıya göre sırala (makine saati başına, danışman günü başına).
- **Nakit ve zaman olarak düşün.** Para ne zaman çıkıyor, ne zaman geri geliyor?
- **Rakama dökülemeyeni ayrı adlandır** (risk, stratejik uyum, ekibe etki, müşteri tepkisi); rakamların içine gizlice sokma.

## 8. Yatırım değerlendirme: geri ödeme, NPV, IRR

```text
Geri ödeme süresi = kümülatif nakit girişlerinin ilk yatırıma eşitlendiği süre
NPV (net bugünkü değer) = t üzerinden toplam [ t dönemindeki nakit akışı / (1 + r)^t ] - İlk yatırım
IRR (iç verim oranı)    = NPV'yi sıfır yapan iskonto oranı
Kârlılık endeksi        = Girişlerin bugünkü değeri / İlk yatırım
```

- **İskonto oranı r,** paranın maliyetini ve riski yansıtır: en az borçlanma faizi ya da başka yerde elde edilebilecek getiri, riskli projelerde daha yüksek. Oranı belirt ve sonucu birkaç puan üstünde ve altında da göster.
- Seçilen oranda **NPV pozitifse kabul et.** Birbirini dışlayan seçenekler arasında NPV'si yüksek olan kazanır.
- **Geri ödeme süresi** basittir ve nakdin ne kadar süre riskte kaldığını ölçer; geri ödemeden sonrasını yok sayar. Özellikle nakit darken NPV ile birlikte kullan.
- **IRR** sezgiseldir, ama farklı büyüklükte ya da zamanlamada projeleri karşılaştırırken yanıltır ve nakit akışları birden çok kez işaret değiştirdiğinde birden fazla değer alabilir. IRR ile NPV çeliştiğinde NPV'yi izle.
- **Vergi sonrası ek nakit akışlarını** kullan; gereken ve serbest kalan işletme sermayesini dahil et; ekibin zamanı başka türlü bir şey üretecekse maliyetini dahil et; batık maliyetleri dışarıda bırak.

Örnek: ekipman 50.000 tutuyor ve 5 yıl boyunca yılda 15.000 nakit tasarruf sağlıyor; iskonto oranı yüzde 10.

```text
Yıl    Nakit akışı   İskonto faktörü (1/1,1^t)   Bugünkü değer
0      -50.000       1,0000                      -50.000
1       15.000       0,9091                       13.636
2       15.000       0,8264                       12.397
3       15.000       0,7513                       11.270
4       15.000       0,6830                       10.245
5       15.000       0,6209                        9.314
NPV                                                6.862
Geri ödeme = 50.000 / 15.000 = 3,3 yıl.  IRR yaklaşık %15,2.
%15 oranda NPV yaklaşık +280; %16'da negatif. Karar, orana ve tasarruf tahminine duyarlıdır.
```

## 9. Örnek kararlar

**Bu işe alımı kaldırabilir miyiz?**

```text
Tam yüklü yıllık maliyet (maaş + işveren maliyetleri + yan haklar + ekipman + işe alım)   = C
İşe alımın ürettiği: ek katkı payı (satış rolü), kaçınılan maliyet (dış hizmetin yerine),
   serbest kalan kapasite (boşalan zaman ne kazandırır?) ya da azalan risk
Başa baş: gereken ek gelir = C / Katkı payı oranı %
Verime ulaşma: kaç ayda verimli olur; o zamana kadar tüketilen nakit
Nakit testi: 13 haftalık ve yıllık nakit tahmini, kötü senaryoda bu işe alımla ayakta kalıyor mu?
Geri alınabilirlik: ihbar süresi ve geri almanın maliyeti
```

Sun: maliyet, kendini ödemesi için nelerin doğru olması gerektiği, ne zaman kendini göstermesi gerektiği ve neyin ölçüleceği.

**Üret ya da satın al / işe al ya da dışarıya ver**

Kaçınılabilir iç maliyeti (dağıtılmış maliyeti değil) dış fiyat artı tedarikçi yönetimi, geçiş ve kalite riski maliyetiyle karşılaştır. Kapasiteyi dahil et: içeride yapmak insanlar boştaysa ucuz, ücretli işi yerinden ediyorsa pahalıdır.

**Bu ürünü ya da müşteriyi bırakmalı mıyız?**

Gerçekten ortadan kalkacak maliyetlerden sonraki katkısını hesapla. Pozitifse, serbest kalan kapasite başka yerde daha fazlasını kazanmıyorsa bırakmak kârı düşürür. Negatifse bırakmadan önce yeniden fiyatlamayı ya da hizmet maliyetini düşürmeyi dene.

**Normal fiyatın altında özel sipariş**

Boş kapasite varsa ve düzenli müşterilere etkisi yoksa, fiyat değişken maliyeti aşıyorsa kabul et. Önce etkileri kontrol et: düzenli müşteriler duyup aynısını bekler mi, ileride kapasiteyi kilitler mi?

**Kirala ya da satın al**

Her birinin nakit akışlarının bugünkü değerini vergi etkilerinden sonra (danışmana sor) karşılaştır; esnekliği, bakımı ve eskimeyi tart.

## 10. Ürün ve müşteri bazında kârlılık

- Ürün grubu ve müşteri segmenti bazında katkı tablosu kur: gelir, doğrudan maliyetler, sonra hizmet maliyetleri (destek süresi, iadeler, özel koşullar, ödeme gecikmesi, indirimler, teslimat).
- Müşterileri katkıya göre kümülatif sırala. Müşterilerin azınlığının kârın tamamından fazlasını ürettiği ve kuyruğun bir kısmını yok ettiği sık görülür. Söylemeden önce veriyle doğrula.
- Kârsız müşterilerde harekete geçmeden önce: yeniden fiyatla, asgari sipariş tutarı koy, ekstraları ücretlendir, self servise taşı. Bırakmak son seçenektir.
- Ortak giderlerin dağıtımında dikkatli ol. Nedeni yansıtan bir anahtar kullan (destek gideri için destek talepleri, teslimat için siparişler), belirt ve sonuçları dağıtımdan önce ve sonra göster.
