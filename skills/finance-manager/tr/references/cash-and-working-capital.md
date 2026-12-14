# Nakit ve işletme sermayesi

Nakit tahmini yaparken, nakit ömrünü hesaplarken, tahsilatları ve ödemeleri yönetirken, işletmeye bağlanan nakdi azaltırken ya da bir nakit sıkışıklığıyla uğraşırken bu dosyayı oku.

## İçindekiler

1. Kâr ile nakit neden farklıdır
2. 13 haftalık nakit tahmini
3. Nakit ömrü ve nakit yakma
4. İşletme sermayesi ve nakit dönüş süresi
5. Alacaklar: parayı tahsil etmek
6. Borçlar: iyi ödemek
7. Stok
8. Nakit rezervi, bankacılık ve finansman
9. Nakit daraldığında
10. Ödeme güvenliği

## 1. Kâr ile nakit neden farklıdır

Bir dönem için kârdan nakit hareketine köprü:

```text
Net kâr
+ Amortisman ve itfa payları (nakit çıkışı olmayan gider)
- Alacaklardaki artış (satıldı, henüz tahsil edilmedi)
- Stoklardaki artış (alındı, henüz satılmadı)
+ Borçlar ve tahakkuklardaki artış (katlanıldı, henüz ödenmedi)
+ Ertelenmiş gelirdeki artış (tahsil edildi, henüz kazanılmadı)
= Faaliyetlerden gelen nakit
- Ekipman ve diğer uzun vadeli varlık alımları
+ Yeni krediler ve sahip katkıları
- Kredi geri ödemeleri, temettüler ve sahibin çektikleri
= Nakitteki değişim
```

Biri "kâr arttı ama banka neden azaldı" diye sorduğunda bu köprüyü onun rakamlarıyla doldur. Cevap neredeyse her zaman şunlardan biridir: müşteriler daha geç ödüyor, stok birikti, tedarikçilere daha hızlı ödendi, vergi ya da kredi ödemeleri yapıldı, ekipman alındı ya da sahibi para çekti.

Büyüme genellikle nakit tüketir: işletme stoku, personeli ve pazarlamayı, kazandığı müşteriler faturalarını ödemeden önce öder. Hızlı büyüyen kârlı bir işletme yalnızca nakit yüzünden batabilir.

## 2. 13 haftalık nakit tahmini

On üç hafta bir çeyrektir: harekete geçecek zaman varken sorunu görecek kadar uzun, varsayımlardan değil gerçek belgelerden tahmin yapacak kadar kısa. Doğrudan yöntemi kullan (haftalık fiili tahsilatlar ve ödemeler); nakit dışı kalemlerle düzeltilmiş kârı değil.

### Düzen

```text
                               H1     H2     H3   ...  H13
Açılış banka bakiyesi           X      X      X          X
TAHSİLATLAR
  Müşteri tahsilatları          X      X      X          X
  Kart ve online ödemeler       X      X      X          X
  Diğer (vergi iadesi, hibe, kredi kullanımı, sahip fonu)
Toplam tahsilat                 X      X      X          X
ÖDEMELER
  Maaşlar ve bordro vergileri   X      X      X          X
  Tedarikçiler                  X      X      X          X
  Kira ve faturalar             X      X      X          X
  Yazılım ve abonelikler        X      X      X          X
  Pazarlama                     X      X      X          X
  Satış vergisi ve gelir vergisi X     X      X          X
  Kredi taksitleri ve faiz
  Ekipman ve tek seferlik kalemler
Toplam ödeme                    X      X      X          X
Net nakit akışı                 X      X      X          X
Kapanış banka bakiyesi          X      X      X          X
Gereken asgari bakiye           X      X      X          X
Pay (kapanış - asgari, artı kullanılmamış kredi limitleri)
```

Kabaca sekiz ile on iki satırda tut. Akışın yüzde birkaçı olan bir kalemin ayrı satıra ihtiyacı yoktur; beşte biri olanın vardır.

### Kurulum adımları

1. **Bugünkü fiili banka bakiyesinden başla;** bütün hesaplar, mutabakatı yapılmış. Geçen haftanın tahmin rakamından değil.
2. **Tahsilatları alacak defterinden, büyük müşteriler için fatura fatura çıkar:** beklenen ödeme haftası, vade tarihinin o müşterinin gerçekte nasıl ödediğine göre düzeltilmiş halidir (geçmişteki ortalama gecikme günü). Çok sayıda küçük müşteri için her haftanın faturalamasına bir tahsilat kalıbı uygula; örneğin "fatura ayında yüzde 40, sonraki ay yüzde 45, ondan sonraki ay yüzde 12, yüzde 3 hiç". Kalıp işletmenin kendi geçmişinden çıkarılır.
3. **Henüz faturalanmamış satışlardan tahsilat:** satış tahminini al, gerçekçi olarak kapatılabilecek kısma indir ve faturalama gecikmesi artı vade kadar ötele. İleri haftalar için en belirsiz satır budur: ayrı göster.
4. **Online ve kart satışları:** ödeme kuruluşunun hesaba geçiş süresini kullan; komisyonları ve beklenen iadeleri düş.
5. **Tarihi bilinen ödemeler:** maaş takvimi, kira, kredi planı, vergi takvimi, abonelikler.
6. **Tedarikçi ödemeleri borç defterinden** vade tarihine göre; ayrıca henüz faturalanmamış planlı alımlar.
7. **Toplu kalemler gerçek tarihlerinde:** dönemsel satış vergisi, yıllık sigorta, primler, yıllık yazılım yenilemeleri, vergi taksitleri, ekipman.
8. **Bir asgari bakiye belirle** (8. bölüme bak) ve altına düşen her haftayı işaretle.
9. **Makullük kontrolü:** çeyreğin toplam tahsilatını faturalanan artı tahmin edilen satışla, toplam maaşı kadroyla karşılaştır.

### Haftalık işletme

- Her hafta aynı gün: geçen haftanın gerçekleşenlerini tahminin yanına yaz, açılış bakiyesini fiili banka rakamına sıfırla, biten haftayı düşür, yeni bir 13. hafta ekle.
- Her önemli farkı **zamanlama** (yine olacak, başka bir haftada) ya da **kalıcı** (olmayacak ya da yeni bir kalem) diye açıkla. Zamanlama farkları yer değiştirir; kalıcı olanlar toplamı değiştirir.
- İsabeti izle. Yakın haftalar bilinen tarihlere dayanır ve yakın çıkmalıdır; uzak haftalar tasarım gereği tahmindir. Yayımlanmış uygulayıcı rehberleri, olgun bir sürecin bir ay kadar işletildikten sonra yakın haftalarda toplamda yüzde birkaçlık sapmaya oturduğunu söyler; kalıcı geniş farklar genellikle zayıf tahsilat ya da tedarikçi ödeme varsayımlarına işaret eder.
- Önceki sürümleri sakla. Tahminin nasıl değiştiğinin kaydı da başlı başına bilgidir.

### Hazır tutulacak senaryolar

- En büyük müşteri 30 gün geç öder.
- Henüz faturalanmamış satışlar yarısı kadar gerçekleşir.
- Planlanan bir yatırım ya da kredi kullanımı iki ay kayar.

Her biri için asgari bakiyenin altına düşülen ilk haftayı bul ve ne yapılacağına şimdiden karar ver.

## 3. Nakit ömrü ve nakit yakma

```text
Brüt yakma   = bir aydaki toplam nakit ödemeleri
Net yakma    = bir aydaki nakit ödemeleri - nakit tahsilatları
Nakit ömrü   = eldeki nakit / ortalama net yakma (ay)
```

- Kâr rakamlarını değil nakit rakamlarını kullan. Bilinen değişikliklere göre düzeltilmiş (başlayacak bir çalışan, bitecek bir sözleşme) son üç ayın ortalamasını al; tek bir ay yanıltır.
- Yalnızca serbestçe kullanılabilen nakdi say. Emanet tutulan müşteri depozitolarını, devlet adına tahsil edilen vergiyi ve bloke bakiyeleri dışarıda bırak.
- Plana göre nakit ömrü, mevcut yakma hızındaki nakit ömründen farklıdır. İkisini de göster.
- Yalnızca nakdin sıfıra ulaştığı tarihi değil, asgari bakiyeye ulaştığı tarihi de yaz. İşletme sıfırdan çok önce harekete geçmek zorundadır: para bulmak, satmak ya da gider kısmak aylar alır.
- Cevaplanacak temel soru: "Hangi tarihte karar vermek zorundayız ve o tarihte seçenekler neler?"

## 4. İşletme sermayesi ve nakit dönüş süresi

```text
Alacak tahsil süresi (DSO)   = Alacaklar / Vadeli satışlar x dönemdeki gün sayısı
Stokta kalma süresi (DIO)    = Stok / Satılan malın maliyeti x dönemdeki gün sayısı
Borç ödeme süresi (DPO)      = Borçlar / Satılan malın maliyeti (ya da alımlar) x dönemdeki gün sayısı
Nakit dönüş süresi (CCC)     = DSO + DIO - DPO
```

Bu süre, işletmenin tedarikçilere ödeme yapması ile müşterilerden tahsilat yapması arasında kendi faaliyetini kaç gün finanse ettiğini gösterir. Azaltılan her gün, kabaca bir günlük satış maliyeti ya da gelir kadar nakdi serbest bırakır.

Örnek: yıllık vadeli satışlar 1.200.000; satılan malın maliyeti 720.000; alacaklar 150.000; stok 90.000; borçlar 60.000.

```text
DSO = 150.000 / 1.200.000 x 365 = 45,6 gün
DIO =  90.000 /   720.000 x 365 = 45,6 gün
DPO =  60.000 /   720.000 x 365 = 30,4 gün
CCC = 45,6 + 45,6 - 30,4        = 60,8 gün
DSO'yu 10 gün kısaltmak bir defaya mahsus yaklaşık 1.200.000 / 365 x 10 = 32.900 nakit serbest bırakır.
```

Her seferinde aynı dönemi ve aynı esası kullan. Mevsimsel işletmeler yıla göre değil son aylara göre hesaplamalıdır. Ortalamalar sorunu gizler: yaşlandırma listesine de mutlaka bak.

## 5. Alacaklar: parayı tahsil etmek

**Satıştan önce**

- Vadeyi müşteri türüne göre belirle; yeni ya da zayıf müşteriler peşin, kartla ya da kaparoyla öder.
- Büyük riskler için müşteriyi kontrol et: kamuya açık kayıtlar, kredi raporu, referanslar, sizinle ödeme geçmişi.
- Ödeme koşullarını, gecikme faizini (yasanın izin verdiği yerde: doğrulanacak) ve müşteri tarafında faturayı kimin onayladığını sözleşmeye ya da siparişe yaz.
- Müşterinin faturalama gereksinimlerini baştan topla: sipariş numarası, unvan, vergi numarası, fatura muhatabı, portal.

**Faturalama**

- Faturayı ay sonunda değil, iş teslim edildiği ya da aşama tamamlandığı gün kes.
- Soru sorulmadan ödenebilecek fatura: doğru tüzel kişi, sipariş numarası, açık tanım, tarih olarak yazılmış vade, banka bilgileri, yerel kuralların gerektirdiği şekilde gösterilmiş vergi.
- Müşterilerin gerçekten kullandığı ödeme yöntemlerini sun. Otomatik ödeme talimatı ya da kayıtlı kart, yinelenen tahsilatlarda tahsilat sorununu ortadan kaldırır.
- Aşama bazlı ya da peşin faturalama, işin sonunda faturalamadan iyidir. Yıllık peşin abonelikler bütün nakit profilini değiştirir.

**Tahsilat rutini**

| Ne zaman | Eylem |
|---|---|
| Vadeden 7 gün önce (büyük faturalar) | Dostça kontrol: fatura alındı ve onaylandı mı, bir şey gerekiyor mu |
| Vade + 1 ile 3 gün | Fatura ekli hatırlatma |
| + 7 ile 10 gün | İkinci hatırlatma; büyük tutarlarda telefon; ödeme tarihi iste |
| + 15 ile 30 gün | Üst düzey birinden arama; neyin engel olduğunu sor; tarihli bir taahhüdü yazıya dök |
| + 30 ile 45 gün | Resmi bildirim: hizmet durdurulabilir, sözleşmeye göre gecikme bedeli |
| + 60 gün ve sonrası | Son ihtar; ardından yerelde izin verilen yol (tahsilat şirketi, hukuki takip); kararı işin sahibi verir |

Tahsilatı işleten kurallar:

- "Ödeyemiyor" mu yoksa "henüz ödemiyor" mu (itiraz, eksik sipariş numarası, kaybolmuş fatura) olduğunu erkenden öğren. İtirazlar kovalanmaz, çözülür.
- Her zaman belirli bir tarih al ve o tarihte geri dön.
- Her temasın notunu tek yerde tut.
- İlişki müşterilerinde satışçıyı ya da hesap sahibini devreye sok; çoğu zaman tek aramayla çözerler.
- Geçici sıkıntıdaki iyi müşteriye ödeme planı öner; yazıya dök.
- Kibar ve olgulara dayalı kal. Amaç ödeme ve yeniden sipariş veren bir müşteridir.

**Alacak yaşlandırma raporunu okumak**

Sütunlar: vadesi gelmemiş, 1 ile 30, 31 ile 60, 61 ile 90 ve 90 günü aşan gecikme. Bak: vadesi geçmiş payın oranı ve artıp artmadığı; en büyük beş bakiye; 90 günü aşan her şey (tahsil olasılığı yaşla düşer: karşılık ayır); alacak bakiyeleri ve eşleştirilmemiş tahsilatlar (çoğu zaman hata); yoğunlaşma (tek müşterinin alacakların yüzde 20 ile 25'ini aşması adı konacak bir risktir).

**Erken ödeme iskontosu.** Önermeden önce maliyetini bil. "30 gün yerine 10 günde ödersen yüzde 2 indirim", 20 gün için yüzde 2 ödemektir:

```text
Yıllık maliyet ≈ (iskonto / (1 - iskonto)) x (365 / kazanılan gün)
               = (0,02 / 0,98) x (365 / 20) ≈ yıllık yüzde 37
```

Ancak nakit bu kadar kıtsa değer. Aynı hesap şunu da söyler: bir tedarikçi böyle bir iskonto önerdiğinde ve nakit elveriyorsa al.

**Faturaları satmak ya da faturaya karşı borçlanmak** (faktoring, fatura iskontosu) alacağı bir maliyet karşılığında nakde çevirir. Ücretler dahil toplam yıllık maliyeti alternatiflerle karşılaştır ve ödenmeme riskinin kimde kaldığına ilişkin sözleşme koşullarını kontrol et.

## 6. Borçlar: iyi ödemek

- Erken ödeme iskontosu nakitten daha değerli değilse, erken ya da geç değil, vade gününde öde.
- Daha uzun vadeyi sonradan geç ödeyerek değil, satın alma pazarlığında kararlaştır. Geç ödeme tedariki, fiyatı ve itibarı zedeler; bazı ülkelerde yasal faiz doğurur.
- Ödemeleri sabit günlerde yap (örneğin haftada bir ya da ayda iki). Toplu ödeme kontrolü ve tahmini iyileştirir.
- Mal faturalarını ödemeden önce üçlü eşleştirme: sipariş, mal kabul, fatura. Hizmetlerde: hizmeti alan kişinin onayı.
- Borç yaşlandırma raporu tut ve hangi tedarikçilerin kritik olduğunu bil (maaşlar, vergi dairesi, işletmenin onlarsız çalışamayacağı birkaç tedarikçi).
- Yinelenen giderleri yılda iki kez gözden geçir: kullanılmayan yazılım lisansları, çift araçlar, otomatik yenilemeler, banka ve ödeme kuruluşu masrafları.

## 7. Stok

- Stoktaki nakit hiçbir şey kazandırmaz. Devir hızını ve eldeki gün sayısını ürün grubuna göre ölç; hareket etmeyen kalemleri bul.
- Kalemlerin küçük bir kısmı genellikle satışın çoğunu taşır. Onları yakından yönet (bulunabilirlik en çok orada önemlidir) ve uzun kuyruğu az tut ya da siparişe göre çalış.
- Yeniden sipariş noktası = tedarik süresi boyunca talep + emniyet stoku. Tedarik süresi ya da talep değişince gözden geçir.
- Ölü stoku temizle: indirim, paket, tedarikçiye iade ya da silme. Tutmak depolama maliyeti doğurur ve zararı gizler.
- Tedarikçinin izin verdiği yerde daha küçük ve sık teslimat ya da konsinye pazarlığı yap.

## 8. Nakit rezervi, bankacılık ve finansman

- **Asgari bakiye:** bir politika rakamıdır; genellikle sabit ödemelerin (maaş, kira, borç servisi) hafta ya da ay sayısı olarak ifade edilir. Doğru düzey, tahsilatların ne kadar oynak olduğuna ve giderlerin ne kadar hızlı kısılabileceğine bağlıdır. İşin sahibiyle birlikte seç ve yaz.
- **Vergi parası işletmenin parası değildir.** Tahsil edilen satış vergisi ve kesilen bordro vergileri devlete aittir. Doğdukça, tercihen ayrı bir hesapta kenara ayır.
- **Ayrı hesaplar** (faaliyet nakdi, vergi rezervi, uzun vadeli rezerv) gerçek durumu görünür kılar.
- **Yoğunlaşma riski:** tek bankada yerel mevduat güvencesi sınırını aşan tutarlar risk altındadır. Büyük bakiyeleri dağıt; sınır yereldir: doğrulanacak.
- **Finansmanı kullanıma eşle:** kısa vadeli ihtiyaçları (mevsimsel stok, geç ödeyen müşteri) kısa vadeli araçlarla (kredili hesap, kredi limiti, fatura finansmanı); uzun ömürlü varlıkları uzun vadeli kredi ya da kiralamayla; zararları kısa vadeli borçla değil özkaynakla.
- **Krediyi ihtiyaç doğmadan ayarla.** Güçlüyken pazarlığı yapılan bir limit daha ucuzdur ve gerektiğinde gerçekten vardır.
- **Kredi sözleşmesi taahhütlerini bil** (korunacak oranlar, gönderilecek raporlar, izin gerektiren işlemler) ve bunları nakitle birlikte öngör. Öngörülen bir ihlal sahibine erkenden söylenir, asla gizlenmez.
- **Yabancı para:** giderler ve gelirler farklı para birimlerindeyse gelecek çeyreğin açık pozisyonunu tahmin et. Doğal eşleştirme (giderleri aynı para birimindeki gelirden ödemek) her türlü korunma işleminden önce gelir; korunma ürünlerini bir profesyonel ayarlar.

## 9. Nakit daraldığında

Tahmin açık gösterdiğinde iş sırası:

1. **Büyüklüğünü ve tarihini belirle.** Hangi hafta, ne kadar, ne süreyle. Önce tahminde hata var mı diye bak.
2. **Nakdi daha hızlı içeri al:** en büyük gecikmiş müşterileri bugün ara; teslim edilebilen her şeyi faturala; iyi müşterilerden gerekirse indirimle erken ödeme ya da avans iste; stoku ve kullanılmayan varlıkları nakde çevir.
3. **Nakit çıkışını açıkça yavaşlat:** bir tarihi kaçırmadan önce tedarikçilerden vade uzatması iste; zorunlu olmayan alımları ve işe alımları ertele; isteğe bağlı harcamayı durdur.
4. **Ödemeleri sırala.** Genellikle önce maaşlar ve kesilen vergiler, sonra kritik tedarikçiler, teminatlı alacaklılar, sonra diğerleri. Birçok ülkede ödenmeyen maaşlar ve kesilen vergiler yöneticiler için kişisel sorumluluk doğurur; işletme borca batıkken bazı alacaklılara öncelik vermenin hukuki sonuçları vardır: derhal profesyonel destek al.
5. **Olanakları kullan:** kredi limitleri, fatura finansmanı, sahip fonu, idarenin sunduğu yerde vergi taksitlendirmesi.
6. **Açık geçici değilse giderleri yapısal olarak kıs.** Bir kez ve yeterince yap; kötü senaryoya göre.
7. **Sahibine gerçeği tarihler ve seçeneklerle söyle.** İşletme borçlarını vadesinde ödeyemeyebilecekse, yetkili bir iflas ya da hukuk danışmanına hemen ihtiyaç olduğunu söyle.

Yapma: alacaklılarla iletişimi kesmek, vergi parasını işletme sermayesi olarak kullanmak, maliyetini hesaplamadan gelecekteki geliri her fiyata satmak ya da geri ödenemeyeceğini bile bile yeni kredi almak.

## 10. Ödeme güvenliği

Ödeme dolandırıcılığı nakit kaybetmenin yaygın ve hızlı bir yoludur. Asgari kurallar:

- **Her ödemede iki kişi:** biri hazırlar, diğeri onaylar. Kimse kendi hazırladığını onaylamaz.
- **Bir tedarikçinin banka bilgilerindeki her değişiklik, mevcut kayıtlardaki bilinen bir numara aranarak doğrulanır;** asla değişikliği isteyen e-postadaki numarayla değil.
- **Bir yöneticiden e-posta ya da mesajla gelen acil, gizli ya da olağandışı ödeme talepleri** bilinen bir numaradan sesli olarak doğrulanır. Aciliyet ve gizlilik bu dolandırıcılığın imzasıdır.
- Yeni tedarikçiler ilk ödemeden önce kontrol edilir (varlık, vergi numarası, adres).
- Ödeme dosyaları onay ile bankaya yükleme arasında değiştirilemez.
- Banka erişimi kişisel kullanıcılar ve güçlü kimlik doğrulamayla yapılır; ayrılan kişinin erişimi aynı gün kaldırılır.
- Ödeme yapmayan biri banka hareketlerini günlük ya da haftalık inceler.

Bu skill'i kullanan bir ajan ödeme önerileri hazırlar; asla bir ödemeyi gerçekleştirmez ya da onaylamaz, asla banka bilgisi değiştirmez. Ana skill'deki sınırlara bak.
