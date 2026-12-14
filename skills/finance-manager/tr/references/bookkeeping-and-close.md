# Defter tutma ve kapanış

Defterleri kurarken ya da temizlerken, yevmiye kaydı yazarken, bir gelirin ya da giderin hangi döneme ait olduğuna karar verirken, hesap mutabakatı yaparken, ay sonu ya da yıl sonu kapanışı yürütürken bu dosyayı oku.

Hesap adları, numaralandırma, zorunlu hesap planları ve belge kuralları ülkeden ülkeye değişir (Türkiye dahil bazı ülkeler tek düzen bir hesap planı zorunlu tutar). Zorunlu bir plan varsa onu kullan; aşağıdaki yapıyı onun altındaki mantık olarak gör.

## İçindekiler

1. Muhasebe denklemi ve çift taraflı kayıt
2. Hesap planı
3. Kaynak belgeler ve denetim izi
4. Yevmiye kayıtları: sık kullanılanlar, örnekli
5. Tahakkuklar, ertelemeler ve dönem kesimi
6. Gelir ne zaman sayılır
7. Duran varlıklar ve amortisman
8. Stoklar ve satılan malın maliyeti
9. Satış vergileri, bordro ve yabancı para
10. Mutabakatlar
11. Ay sonu kapanışı
12. Yıl sonu ekleri
13. İhmal edilmiş defterleri temizlemek

## 1. Muhasebe denklemi ve çift taraflı kayıt

```text
Varlıklar = Yükümlülükler + Özkaynak
Dönem sonu özkaynak = Dönem başı özkaynak + Gelirler - Giderler + Sahip katkıları - Dağıtımlar
```

Her işlem en az iki hesaba dokunur ve borç toplamı alacak toplamına eşittir.

| Hesap türü | Artış | Azalış | Normal bakiye |
|---|---|---|---|
| Varlık | Borç | Alacak | Borç |
| Gider | Borç | Alacak | Borç |
| Yükümlülük | Alacak | Borç | Alacak |
| Özkaynak | Alacak | Borç | Alacak |
| Gelir | Alacak | Borç | Alacak |

Her kayıt için hızlı test: ne olduğunu tek cümleyle söyle ("bu ay bir hizmet aldık, gelecek ay ödeyeceğiz"), işletmenin artık neye sahip olduğunu ya da ne borçlandığını adlandır, sonra kaydı yaz. Cümle net değilse kayıt yanlış olur.

## 2. Hesap planı

Tasarım kuralları:

- **Tabloları izle.** Sıra: varlıklar, yükümlülükler, özkaynak, gelirler, satışların maliyeti, faaliyet giderleri, diğer gelir ve giderler, vergi.
- **Aralıklı numaralandır** ki sonradan hesap eklenebilsin. Zorunlu bir tek düzen plan varsa onun kodlarını kullan.
- **Sorulan soruları cevaplayacak kadar az hesap.** Küçük bir işletme nadiren 60 ile 100'den fazlasına ihtiyaç duyar. Bir hesaba bir yıldır kayıt atılmadıysa birleştir.
- **Kim ve ne için boyut kullan, hesap değil.** Departman, proje, ürün grubu ya da lokasyon etiketlere ya da masraf merkezlerine aittir. "Seyahat - Satış" ve "Seyahat - Mühendislik" diye ayrı hesaplar planı boş yere çoğaltır.
- **Farklı davrananı ayır:** satışların maliyetini faaliyet giderlerinden (brüt marj buna bağlıdır); yinelenen ile tek seferliği; bordro ile dış hizmeti; yerel kurallar gerektiriyorsa vergiden düşülebilen ile düşülemeyeni.
- **Kontrol hesaplarına** (alacaklar, borçlar, bordro, satış vergisi) yalnızca yardımcı defterleri üzerinden kayıt atılır, doğrudan mahsup fişiyle değil; böylece ikisi her zaman tutar.
- **Her hesap için tek satırlık tanım yaz** ki iki kişi aynı şeyi aynı yere kaydetsin.

## 3. Kaynak belgeler ve denetim izi

Belgesiz kayıt olmaz: fatura, fiş, banka ekstresi satırı, sözleşme, bordro raporu ya da tahminler için imzalı bir hesaplama. Her kayıt bir tarih, yabancının anlayacağı bir açıklama, belge referansı ve kaydı atan kişiyi taşır. Belgeleri kayıttan belgeye, belgeden kayda ulaşılabilecek şekilde sakla. Saklama süreleri yasayla belirlenir ve ülkeye göre değişir: yerelde doğrulanacak.

## 4. Yevmiye kayıtları: sık kullanılanlar, örnekli

Tutarlar örnektir. Vergi satırları yalnızca işletme mükellefse geçerlidir; oranlar örnektir, olgu değildir.

**Vadeli satış, 1.000 net artı yüzde 20 vergi**

```text
Borç   Ticari alacaklar            1.200
   Alacak  Satış geliri                    1.000
   Alacak  Hesaplanan satış vergisi          200
```

**Müşteri öder**

```text
Borç   Banka                       1.200
   Alacak  Ticari alacaklar                1.200
```

**Hizmet için tedarikçi faturası, 500 net artı yüzde 20 vergi**

```text
Borç   Gider (türüne göre)           500
Borç   İndirilecek satış vergisi     100
   Alacak  Ticari borçlar                    600
```

**Tedarikçiye ödeme**

```text
Borç   Ticari borçlar                600
   Alacak  Banka                             600
```

**Müşteri 12 aylık abonelik için 12.000 peşin öder**

```text
Tahsilatta:
Borç   Banka                      12.000
   Alacak  Ertelenmiş gelir               12.000
12 ay boyunca her ay:
Borç   Ertelenmiş gelir            1.000
   Alacak  Satış geliri                    1.000
```

**Peşin ödenen 2.400 tutarında yıllık sigorta**

```text
Ödemede:
Borç   Peşin ödenmiş giderler      2.400
   Alacak  Banka                           2.400
Her ay:
Borç   Sigorta gideri                200
   Alacak  Peşin ödenmiş giderler            200
```

**Bu ay katlanılan, faturası henüz gelmemiş gider (tahakkuk), tahmin 800**

```text
Ay sonu:
Borç   Gider                         800
   Alacak  Gider tahakkukları                800
Sonraki ayın ilk günü (ters kayıt; gerçek fatura normal şekilde işlensin diye):
Borç   Gider tahakkukları            800
   Alacak  Gider                             800
```

**Aylık bordro (sadeleştirilmiş; yapı ülkeye göre değişir)**

```text
Borç   Ücret gideri (brüt)                10.000
Borç   İşveren sosyal güvenlik payı        2.000
   Alacak  Ödenecek net ücretler                    7.500
   Alacak  Çalışandan kesilen vergi ve primler      2.500
   Alacak  Ödenecek işveren payı                    2.000
```

**6.000'e alınan, 5 yıl kullanılacak ekipman; doğrusal yöntem, hurda değeri yok**

```text
Alım:
Borç   Demirbaşlar                 6.000
   Alacak  Banka                           6.000
Her ay (6.000 / 60):
Borç   Amortisman gideri             100
   Alacak  Birikmiş amortisman               100
```

**150'si faiz olan 1.000 tutarında kredi taksiti**

```text
Borç   Kredi borcu                   850
Borç   Faiz gideri                   150
   Alacak  Banka                           1.000
```

**Tahsili şüpheli hale gelen 400 tutarında alacak (karşılık yöntemi)**

```text
Borç   Şüpheli alacak gideri         400
   Alacak  Şüpheli alacak karşılığı          400
```

**Sahibin şirkete para koyması ya da çekmesi** özkaynağa (ya da ortaklar cari hesabına) gider; asla gelire ya da gidere değil.

## 5. Tahakkuklar, ertelemeler ve dönem kesimi

Tahakkuk esasında dönem, kazandığı geliri ve tükettiği gideri alır. Dört durum neredeyse her şeyi kapsar:

| Durum | Nakit | Olay | Kapanana kadar bilanço hesabı |
|---|---|---|---|
| Gider tahakkuku | Sonra | Gider zaten oluştu | Gider tahakkukları |
| Peşin ödenmiş gider | Zaten ödendi | Gider sonra tüketilecek | Peşin ödenmiş giderler (varlık) |
| Gelir tahakkuku | Sonra | Gelir kazanıldı, faturalanmadı | Gelir tahakkukları ya da sözleşme varlığı |
| Ertelenmiş gelir | Zaten tahsil edildi | Gelir sonra kazanılacak | Ertelenmiş gelir (yükümlülük) |

Dönem sonu kesim kontrolleri:

- Dönem bitmeden teslim alınmış ama faturası gelmemiş mal ya da hizmet: tahakkuk ettir.
- Tarihi dönem içinde olup teslimi dönem sonrasına ait faturalar: ertele.
- Sonraki dönemin ilk günlerinde kesilen satış faturaları: teslim hangi dönemdeydi?
- Bir ayı eksik olan yinelenen giderler (kira, yazılım, faturalar, dış hizmet): boşluk genellikle eksik tahakkuk demektir.
- Primler, komisyonlar, hak edilmiş izin ücretleri, denetim ve müşavirlik ücretleri: ödendiğinde değil, yıl boyunca tahakkuk ettir.

Sürekli bir tahakkuk çizelgesi tut: kalem, tahminin dayanağı, tutar, ters kaydın yapılacağı ay. Geçen ayın tahakkuklarını gelen faturalarla karşılaştır ve sapan tahminleri iyileştir.

## 6. Gelir ne zaman sayılır

IFRS 15 (Türkiye'de TFRS 15) ve ABD standardı ASC 606 aynı beş adımlı modeli kullanır. Küçük işletmelere yönelik birçok yerel çerçeve daha basittir; hangisinin geçerli olduğunu doğrula.

1. Müşteriyle yapılan sözleşmeyi belirle.
2. İçindeki ayrı taahhütleri (edim yükümlülüklerini) belirle.
3. İndirimler ve değişken tutarlar dahil fiyatı belirle.
4. Fiyatı taahhütlere dağıt.
5. Her taahhüt yerine getirildikçe geliri kaydet; belirli bir anda ya da zamana yayarak.

Pratik sonuçlar:

- İmza bir sipariştir, fatura bir faturalamadır, ödeme bir tahsilattır; üçünden hiçbiri tek başına gelir değildir. Dördünü ayrı izle.
- Abonelikler ve hizmet sözleşmeleri hizmet verilen döneme yayılarak kaydedilir.
- Ayrı bir şey teslim etmeyen kurulum ücretleri genellikle sözleşme süresine yayılır.
- Çok bileşenli anlaşmalar (lisans artı kurulum artı destek) bölünür.
- İade hakları, alacak dekontları ve ciro primleri geliri azaltır; bunları tahmin et.
- İşletme yalnızca başkası adına satışa aracılık ediyor ve malı hiç kontrol etmiyorsa gelir brüt tutar değil, komisyondur.

Karmaşık sözleşmeler yetkili bir muhasebeciye gider. Bunu söyle ve ihtiyaç duyacakları sözleşme koşullarını tarif et.

## 7. Duran varlıklar ve amortisman

- Bir aktifleştirme eşiği belirle (altındaki kalemler doğrudan gider yazılır). Tutar, yerel kurallar içinde bir politika tercihidir: doğrulanacak.
- Bir kayıt defteri tut: varlık, tarih, maliyet, faydalı ömür, yöntem, birikmiş amortisman, net defter değeri, yeri.
- Varsayılan yöntem doğrusaldır: (maliyet eksi kalıntı değer) bölü faydalı ömür. Daha uygun olduğu yerde azalan bakiyeler ve üretim miktarı yöntemleri vardır.
- Vergi amortismanı çoğu zaman muhasebe amortismanından farklı oranlar izler. İki hesabı ayrı tut ve farkı mali müşavire bırak.
- Kiralamalar: IFRS 16 (TFRS 16) uyarınca kiralamaların çoğu kullanım hakkı varlığı ve yükümlülük olarak bilançoya girer; küçük işletme çerçeveleri çoğu zaman faaliyet kiralamasını basit gider olarak bırakır. İşletme için doğrulanacak.
- Elden çıkarmada maliyeti ve birikmiş amortismanı sil, kârı ya da zararı kaydet.
- İşletme içinde geliştirilen yazılım ve geliştirme giderlerinin aktifleştirilmesi sıkı koşullara bağlıdır. Aktifleştirmeden önce sor.

## 8. Stoklar ve satılan malın maliyeti

```text
Satılan malın maliyeti = Dönem başı stok + Alımlar (ve üretim maliyetleri) - Dönem sonu stok
```

- Stok maliyeti; alış fiyatını, gümrük vergilerini, giriş navlununu ve doğrudan üretim maliyetlerini içerir. Satış ve genel yönetim giderlerini içermez.
- Maliyet akış yöntemleri: ilk giren ilk çıkar (FIFO) ve ağırlıklı ortalama yaygın olarak kabul edilir. LIFO, IFRS'te yasaktır ve bazı sistemlerde serbesttir.
- Stoku, maliyet ile satış giderleri düşüldükten sonra satılabileceği tutardan düşük olanıyla taşı. Yavaş dönen, hasarlı ve modası geçmiş stoku değer düşüklüğüne uğrat.
- Yılda en az bir kez fiilen say; hızlı dönen ya da değerli kalemleri daha sık. Farkları yalnızca düzeltme, nedenini araştır.

## 9. Satış vergileri, bordro ve yabancı para

- **KDV ve benzeri vergiler:** satışlardan tahsil edilen vergi bir yükümlülüktür, alışlarda indirilebilen vergi bir varlıktır; mükellef bir işletme için ikisi de gelir ya da gider değildir. Tabloları vergi hariç raporla. Mükellefiyet eşikleri, oranlar, tevkifat kuralları ve beyan tarihleri yereldir: doğrulanacak.
- **Bordro:** brüt ücret, çalışandan yapılan kesintiler ve işveren maliyetleri üç ayrı rakamdır. Bir çalışanın işletmeye maliyeti brüt artı işveren payları artı yan haklardır. Hesaplamalar bordro hizmeti verenin ya da yetkili bir kişinin işidir.
- **Yabancı para:** her işlemi kendi tarihindeki kurla kaydet. Dönem sonunda parasal bakiyeleri (banka, alacaklar, borçlar, krediler) kapanış kuruyla değerle ve farkı kur kârı ya da zararı olarak kaydet. Kur kaynağını belirt ve tutarlı kullan.

## 10. Mutabakatlar

Mutabakat, bir defter bakiyesinin bağımsız bir kanıtla tuttuğunu kanıtlar ve her farkı açıklar.

| Hesap | Neyle mutabık kılınır | Sıklık |
|---|---|---|
| Banka ve ödeme kuruluşları | Ekstreler ve mutabakat raporları | Haftalık ya da günlük; en az aylık |
| Kredi kartları | Kart ekstreleri | Aylık |
| Ticari alacaklar | Yaşlandırılmış yardımcı defter toplamı; büyük bakiyeler için müşteri ekstreleri | Aylık |
| Ticari borçlar | Yaşlandırılmış yardımcı defter toplamı; tedarikçi ekstreleri | Aylık |
| Satış vergisi | Verilen beyannameler ve defterlerden yapılan hesap | Her beyan dönemi |
| Bordro yükümlülükleri | Bordro raporları ve kurumlara yapılan ödemeler | Aylık |
| Peşin ödenenler, tahakkuklar, ertelenmiş gelir | Dayanak çizelgeler | Aylık |
| Duran varlıklar | Varlık kayıt defteri | Aylık ya da üç aylık |
| Stok | Stok kayıtları ve sayımlar | Aylık; yılda en az bir sayım |
| Krediler | Banka ekstreleri ve ödeme planı | Aylık ya da üç aylık |
| Grup içi ve ortak cari hesapları | Karşı tarafın defterleri | Aylık |

Banka mutabakatı düzeni:

```text
Dönem sonu ekstre bakiyesi                                  X
+ Defterde olup ekstreye henüz yansımamış yatanlar          X
- Defterde olup henüz bankadan çıkmamış ödemeler           (X)
= Düzeltilmiş banka bakiyesi                                X

Defter bakiyesi                                             X
+ Ekstrede olup deftere henüz girilmemiş tahsilatlar        X
- Deftere girilmemiş masraf, komisyon, otomatik ödemeler   (X)
+/- Bulunan hatalar                                         X
= Düzeltilmiş defter bakiyesi                               X   (düzeltilmiş banka bakiyesine eşit olmalı)
```

Kurallar: mutabakat kalemleri tarihleriyle tek tek listelenir; hiçbir şey açıklamasız kalmaz; bir iki aydan eski kalemler taşınmaz, araştırılır; ikinci bir kişi inceler; mutabakat ekstreyle birlikte saklanır. Ödeme kuruluşları (kart ve pazaryeri ödemeleri) komisyonları ve iadeleri ödemeden düşer: brüt satışı, komisyonları, iadeleri ve yatan tutarı ayrı ayrı mutabık kıl.

## 11. Ay sonu kapanışı

Önce öngörülebilir, sonra hızlı bir kapanış hedefle. Finans ekipleriyle yapılan yayımlanmış anketler genellikle beş ile on iş günü arasında kapanışlar bildirir; otomasyonu yüksek ekipler alt uçtadır. Bunu yön bilgisi olarak al ve hedefi, hangi kararların rakamları beklediğine göre belirle.

**Ay içinde (kapanış çoğunlukla gözden geçirme olsun diye)**

- Banka hareketlerini en az haftada bir işle ve kodla.
- Tedarikçi faturalarını geldikçe gir; bilinen giderlerin eksik faturalarını iste.
- Müşterilere zamanında fatura kes; tahsilatları faturalarla eşleştir.
- Kart harcamaları ve masraf beyanları için fişleri topla.

**Kapanış takvimi (günleri işletmeye göre ayarla)**

| Gün | Adım |
|---|---|
| Ayın son günleri | Herkese kesim tarihini hatırlat; bekleyen faturaları ve masraf beyanlarını topla; gerekiyorsa stok say |
| 1. gün | Kalan banka ve kart hareketlerini işle; dönemin tüm satış faturalarının kesildiğini doğrula; bordroyu kaydet |
| 1 ve 2. gün | Dönem için alacak ve borç yardımcı defterlerini kapat; banka, kart ve ödeme kuruluşu mutabakatlarını yap |
| 2 ve 3. gün | Yinelenen kayıtları at: amortisman, peşin ödenenlerin gidere alınması, ertelenmiş gelirin gelire alınması, kredi faizi |
| 2 ve 3. gün | Tahakkukları kaydet, geçen ayınkileri ters çevir; yabancı para bakiyelerini değerle; stok düzeltmelerini kaydet |
| 3 ve 4. gün | Her bilanço hesabını çizelgesiyle mutabık kıl; geçici ve sınıflandırılmamış hesapları sıfırla |
| 4. gün | Gözden geçirme: mizan taraması, aydan aya ve bütçeye göre sapma incelemesi, marj makullük kontrolü |
| 4 ve 5. gün | İncelemede bulunanları düzelt; eşiğin üstündeki fişler için ikinci inceleme |
| 5. gün | Dönemi kilitle; yönetim raporu paketini üret; dersleri ve açık kalemleri kaydet |

**Kilitlemeden önce inceleme testleri**

- Bilanço denk ve geçmiş yıl kârları ileriye doğru tutuyor (açılış artı kâr eksi dağıtımlar).
- Geçici, "muhasebeciye sor" ya da sınıflandırılmamış hesaplarda bakiye yok.
- Nedensiz yere alacak bakiyesi veren varlık hesabı ya da borç bakiyesi veren yükümlülük hesabı yok.
- Her gider satırı geçen ayla ve bütçeyle karşılaştırıldı; eşiğin üstündeki her değişikliğin yazılı bir nedeni var.
- Brüt marj yüzdesi olağan aralığında ya da değişiklik açıklandı.
- Gelir, faturalama sistemiyle ya da satış kayıtlarıyla tutuyor.
- Defterdeki nakit, mutabakatı yapılmış banka toplamına eşit.
- Ücret gideri bordro raporuyla tutuyor.
- Satış vergisi bakiyesi, bir sonraki beyannamenin göstereceği tutarla tutuyor.

Onaydan sonra dönemi kilitle. Sonradan çıkan düzeltmeler, hata önemli değilse kapalı döneme değil, bir notla açık döneme yazılır; önemliyse dönem bilinçli olarak yeniden açılır, düzeltilir ve raporun okuyucularına bildirilir.

## 12. Yıl sonu ekleri

- Tam stok sayımı ve değerleme incelemesi.
- Alacakları şüpheli alacak açısından, borçları eski kalemler açısından gözden geçir.
- Varlık kayıt defterini artık elde olmayan ya da değer düşüklüğüne uğramış varlıklar için gözden geçir.
- Primleri, kullanılmamış izinleri, denetim ve muhasebe ücretlerini ve vergileri tahakkuk ettir.
- Kredi bakiyelerini ve ortak cari bakiyelerini yazılı olarak teyit et.
- Tahminleri ve karşılıkları gözden geçir (garanti, dava, iade).
- Dış muhasebecinin ya da denetçinin isteyeceği çizelgeleri hazırla: her bilanço hesabının mutabakatı, duran varlık hareketleri, kredi sözleşmeleri, önemli sözleşmeler, bordro özetleri, verilen beyannameler, ortak kararları.
- Sunumu etkileyen yaklaşan standart değişikliklerini kontrol et. Örnek: IFRS 18, 1 Ocak 2027 ve sonrasında başlayan yıllık dönemler için IAS 1'in yerini alır; gelir tablosunda esas faaliyet, yatırım ve finansman kategorilerini ve zorunlu bir esas faaliyet kârı ara toplamını getirir; karşılaştırmalı rakamların yeniden düzenlenmesini ister. Belirli bir işletmeye uygulanıp uygulanmadığı ve ne zaman uygulanacağı ülkeye bağlıdır: doğrulanacak.

## 13. İhmal edilmiş defterleri temizlemek

Bu sırayla çalış ve 4. adım bitmeden analize başlama.

1. **Güvenilir bir başlangıç noktası belirle:** beyan edilmiş ya da onaylanmış son dönem. Açılış bakiyeleri oradan gelir.
2. **Önce banka:** o tarihten itibaren her hesap ve kart için bütün ekstreleri içeri al ve ay ay mutabık kıl. Eksik ekstreler tahmin edilmez, istenir.
3. **Alacaklar ve borçlar:** faturalardan yeniden kur; büyük bakiyeleri müşteri ve tedarikçilerle teyit et.
4. **Bilanço hesapları:** her biri için (krediler, vergi, bordro, peşin ödenenler, duran varlıklar) bir çizelge kur ve defteri kanıta göre düzelt.
5. **Gelir tablosu incelemesi:** yanlış kodlanmış kalemleri, kişisel harcamaları, mükerrer kayıtları ve eksik yinelenen giderleri ara.
6. **Bilinmeyeni belgele** ve nasıl ele alındığını yaz; dış muhasebeci için kalemleri listele.
7. **Aylık rutini kur** ki tekrarlanmasın.

Defterleri asla "muhtelif" ya da "düzeltme" hesabına atılan bir denkleştirme kaydıyla tutturma. Açıklanamayan fark, tutarıyla birlikte açık kalem olarak kaydedilir ve peşine düşülür.
