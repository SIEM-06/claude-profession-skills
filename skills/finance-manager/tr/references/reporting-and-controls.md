# Raporlama, analiz ve kontroller

Aylık yönetim raporu hazırlarken, mali tabloları okurken ya da açıklarken, oran hesaplarken, onay ve ödeme kontrolleri tasarlarken, hata ya da hile belirtisi ararken ya da bir denetçiye, bankaya, yatırımcıya ya da mali müşavire hazırlanırken bu dosyayı oku.

## İçindekiler

1. Üç tablo ve birbirine nasıl bağlandıkları
2. Tabloları okumak: bir rutin
3. Formülleriyle oranlar
4. Aylık yönetim raporu paketi
5. KPI'lar: seçmek ve tanımlamak
6. Rakamları sunmak
7. İç kontroller
8. Hile ve hata: uyarı işaretleri
9. Denetçiye, bankaya, yatırımcıya ve mali müşavire hazırlık
10. Finans takvimi

## 1. Üç tablo ve birbirine nasıl bağlandıkları

- **Gelir tablosu (kâr ve zarar):** bir dönemde kazanılan gelir ve katlanılan giderler. "Para kazandık mı" sorusunu cevaplar.
- **Bilanço (finansal durum tablosu):** işletmenin bir tarihte neye sahip olduğu ve ne borçlu olduğu. "Neyimiz var ve kim finanse etti" sorusunu cevaplar.
- **Nakit akış tablosu:** bir dönemde alınan ve ödenen nakit; işletme, yatırım ve finansman olarak gruplanır. "Nakit nereye gitti" sorusunu cevaplar.

Her seferinde kontrol edilecek bağlantılar:

```text
Dönem net kârı                       bilançoda özkaynağa (geçmiş yıl kârlarına) akar
Nakit akış tablosunun kapanış nakdi  bilançodaki nakde eşittir
Gelir tablosundaki amortisman        bilançodaki duran varlıkları azaltır ve işletme nakit akışına geri eklenir
Bilançoda alacak, stok ve
  borçlardaki değişim                kâr ile işletme nakit akışı arasındaki farkı açıklar
Yeni krediler ve geri ödemeler       finansman nakit akışında ve yükümlülüklerde görünür
```

Bunlar tutmuyorsa tablolarda hata vardır. Analizden önce bul.

Sunum kuralları IFRS'te değişiyor: 1 Ocak 2027 ve sonrasında başlayan yıllık dönemlerde geçerli olan IFRS 18, gelir ve giderlerin esas faaliyet, yatırım ve finansman kategorilerine ayrılmasını, tanımlı bir esas faaliyet kârı ara toplamını ve "düzeltilmiş kâr" gibi yönetim tarafından tanımlanan performans ölçülerinin açıklanıp mutabakatının verilmesini ister. Uygulanıp uygulanmayacağı işletmenin tabi olduğu çerçeveye bağlıdır: doğrulanacak.

## 2. Tabloları okumak: bir rutin

İşletmenin kendi rakamları için de başkasınınkiler için de her seferinde aynı sırayı kullan.

1. **Yön bulma:** dönem, para birimi, birim (bin mi?), denetlenmiş mi, hangi çerçeve, dipnotlarda olağandışı bir şey.
2. **Büyüklük ve yön:** gelir, kâr ve nakit; önceki dönemle ve geçen yılın aynı dönemiyle karşılaştırmalı.
3. **Dikey analiz:** gelir tablosunun her satırı gelirin yüzdesi olarak; bilançonun her satırı toplam varlıkların yüzdesi olarak. Yapıyı gösterir.
4. **Yatay analiz:** her satırın zaman içindeki değişimi, tutar ve yüzde olarak. Hareketi gösterir. Gelirden hızlı büyüyen satırlar bir neden ister.
5. **Marjlar:** brüt, faaliyet, net. Hangisi oynadı ve neden.
6. **Nakit ve kâr:** birkaç dönem boyunca işletme nakit akışının net kârla karşılaştırması. Hiç nakde dönmeyen kâr, bir mali tablo setindeki en büyük tek uyarı işaretidir.
7. **İşletme sermayesi:** alacak, stok ve borç günleri ve eğilimleri.
8. **Borç ve karşılama:** ne kadar borç var, ne zaman vadesi geliyor, kazanç faizi kaç kez karşılıyor.
9. **Tek seferlikler:** bu dönemde tekrarlanmayacak olan ne? Onsuz temel sonucu yeniden hesapla ve ikisini de göster.
10. **Sorular:** rakamların açıklayamadığını listele. İyi bir okuma yalnızca sonuçlarla değil, yönetime sorularla biter.

## 3. Formülleriyle oranlar

Kullandığın formülü yaz; tanımlar kaynaktan kaynağa değişir. Önce işletmenin kendi eğilimiyle, sonra adı ve tarihi belli bir kaynaktan benzer büyüklük ve sektördeki emsallerle karşılaştır. Tek bir tarihteki tek bir oran pek bir şey söylemez.

**Kârlılık**

```text
Brüt marj %               = Brüt kâr / Gelir
Faaliyet marjı %          = Faaliyet kârı / Gelir
Net marj %                = Net kâr / Gelir
Aktif kârlılığı           = Net kâr / Ortalama toplam varlıklar
Özkaynak kârlılığı        = Net kâr / Ortalama özkaynak
Kullanılan sermaye getirisi = Faaliyet kârı / (Toplam varlıklar - Kısa vadeli yükümlülükler)
```

**Likidite (yakında faturalarını ödeyebilir mi?)**

```text
Cari oran          = Dönen varlıklar / Kısa vadeli yükümlülükler
Asit test oranı    = (Nakit + Alacaklar) / Kısa vadeli yükümlülükler        (stoku dışarıda bırakır)
Nakit oranı        = Nakit / Kısa vadeli yükümlülükler
Net işletme sermayesi = Dönen varlıklar - Kısa vadeli yükümlülükler
```

**Verimlilik**

```text
Alacak tahsil süresi (DSO) = Alacaklar / Vadeli satışlar x 365
Stokta kalma süresi (DIO)  = Stok / Satılan malın maliyeti x 365
Borç ödeme süresi (DPO)    = Borçlar / Satılan malın maliyeti x 365
Aktif devir hızı           = Gelir / Ortalama toplam varlıklar
```

**Kaldıraç ve karşılama**

```text
Borç / özkaynak             = Toplam finansal borç / Özkaynak
Net borç                    = Finansal borç - Nakit
Net borç / FAVÖK            = Net borç / FAVÖK
Faiz karşılama              = Faaliyet kârı / Faiz gideri
Borç servisi karşılama (DSCR) = Borç servisine ayrılabilir nakit / (Faiz + Vadesi gelen anapara)
```

**DuPont ayrıştırması** özkaynak kârlılığının nereden geldiğini gösterir:

```text
Özkaynak kârlılığı = Net marj x Aktif devir hızı x Özkaynak çarpanı
                   = (Net kâr / Gelir) x (Gelir / Varlıklar) x (Varlıklar / Özkaynak)
```

Aynı getiriye sahip iki işletme oraya marjla (az satış, her birinde yüksek kâr), devir hızıyla (ince marj, hızlı satış) ya da kaldıraçla (borç para) varabilir; riskleri çok farklıdır.

Uyarılar: mevsimsel bir bilanço tarihinden hesaplanan oranlar yanıltır; sahibi tarafından yönetilen işletmeler kârı sahip ücreti ve ortak cari hesaplarıyla çarpıtır; farklı muhasebe politikaları şirketleri karşılaştırmayı zorlaştırır; "sağlıklı" düzey sektöre bağlıdır.

## 4. Aylık yönetim raporu paketi

Ay sonundan sonra sabit sayıda iş günü içinde, her ay aynı biçimde teslim et. Beş ile sekiz sayfa. Okuyan mesajı yalnızca birinci sayfadan alabilmelidir.

**Sayfa 1: Özet**

```text
Başlık          Tek cümle: ay plana göre nasıl geçti.
Ana rakamlar    Gelir, brüt marj %, faaliyet kârı, kapanış nakdi, nakit ömrü ya da pay:
                gerçekleşen / bütçe / geçen yıl / sapma.
Ne değişti      Üç ile beş madde: önemli nedenler, her biri tutarıyla.
Görünüm         Bütçeye karşı son tam yıl öngörüsü; geçen aydan beri ne oynadı.
Kararlar        Okuyandan istenen kararlar; öneri ve tarihle.
Riskler         İlk üç risk; söz konusu tutar ve ne yapıldığıyla.
```

**Sayfa 2: Gelir tablosu;** ay ve yıl başından bugüne, bütçe ve geçen yılla, sapma sütunlarıyla ve eşiğin üstündeki satırlar için yorumla.

**Sayfa 3: Nakit;** ayın nakit hareketi (açılıştan kapanışa kısa bir köprü), 13 haftalık tahmin grafiği ve öndeki en düşük nokta.

**Sayfa 4: Bilanço öne çıkanları;** yaşlandırmasıyla alacaklar ve en büyük gecikmiş bakiyeler, borçlar, stok, finansal borç, vergi yükümlülükleri.

**Sayfa 5: KPI'lar;** mali sonuçları belirleyen bir avuç operasyonel rakam (5. bölüm), her biri en az 12 aylık eğilimle.

**Sayfa 6: Öngörü;** ay ay tam yıl görünümü, bugüne kadarki gerçekleşenler artı öngörü, bütçeye karşı; aralık genişse senaryolar.

**Ek:** isteyenler için ayrıntı. Ekteki hiçbir şey birinci sayfayı anlamak için gerekli değildir.

Göndermeden önce: özet sayfadaki rakamlar ayrıntı sayfalarıyla tutuyor; nakit rakamı bankayla tutuyor; yıl başından bugüne toplam ayların toplamına eşit; geçen ayın rakamları değişmedi ya da değişiklik açıklandı.

## 5. KPI'lar: seçmek ve tanımlamak

- **Az.** İşletmenin bütünü için beş ile dokuz. Her biri bir kararı değiştirebilmelidir.
- **Etkenler ve sonuçlar birlikte.** Sonuçlar (gelir, kâr, nakit) ne olduğunu söyler; etkenler (potansiyel müşteri, dönüşüm, doluluk, kayıp, sepet tutarı, zamanında teslimat) ne olacağını söyler. İkisini de raporla ve etkenlerin sonuçlara gerçekten öncülük ettiğini kontrol et.
- **Her biri için tek yazılı tanım:** formül, veri kaynağı, sahibi, güncelleme sıklığı, hangi yönün iyi olduğu.
- **Eşli ölçüler;** biri diğerine zarar verilerek iyileştirilemesin diye: büyüme ile marj, hız ile kalite, yeni müşteri ile elde tutma.
- **Eğilim, hedeften; hedef, anlık görüntüden önce gelir.** En az 12 nokta ve plan çizgisini göster.
- **Sabit.** Geçmişi yeniden düzenlemeden tanım değiştirme.

Modele göre tipik setler (seç, kopyalama):

| Model | Yaygın KPI'lar |
|---|---|
| Abonelik | MRR ve hareketi, brüt ve net gelir elde tutma, yeni müşteri, CAC geri ödeme, brüt marj, nakit ömrü |
| E-ticaret | Sipariş, ortalama sepet tutarı, dönüşüm oranı, tekrar alım oranı, pazarlama sonrası katkı marjı, iade oranı, stok günü |
| Hizmet | Doluluk, gerçekleşen ücret, kişi başı gelir, proje marjı, ay cinsinden iş yükü ya da fırsat havuzu, alacak günü |
| Ürün ya da toptan | Adet, fiyat ve karışım, ürün grubuna göre brüt marj, stok devir hızı, zamanında teslimat, alacak ve borç günleri |

## 6. Rakamları sunmak

- **Önce sonuç,** sonra kanıt. Okuyana mesajı tabloda aratma.
- **Her şeyi karşılaştır.** Tek başına bir rakam hiçbir şey ifade etmez; plana, geçen döneme ve geçen yıla karşı göster.
- **Okuyan için yuvarla:** bin ya da milyon, yüzdelerde tek ondalık. Kesin rakamları ekte tut. Birimi bir kez, açıkça yaz.
- **Kesin değerler için tablo, şekil için grafik.** Grafik başına tek mesaj; başlığında yazılı ("Tahsilat üçüncü ay üst üste yavaşladı"). Çubuk grafik eksenlerini sıfırdan başlat. Bir ilişki ima etmek için iki dikey eksen kullanma.
- Bir rakamdan diğerine hareketi açıklamak için **köprü kullan.**
- **Her ay aynı düzen** ki değişiklikler bir bakışta görülsün.
- **Negatif rakamlar** tutarlı gösterilir (eksi işareti ya da parantez); renk asla tek sinyal olmaz.
- **Yorumu düz sözcüklerle yaz:** ne, ne kadar, neden, sırada ne var. "Zamanlama farklarına atfedilebilir olumsuz sapma" yerine "sigorta faturası bir ay erken geldi; yıla etkisi yok".
- **Kötü haber en üstte;** bilinenle, bilinmeyenle ve planla birlikte.

## 7. İç kontroller

Yaygın başvuru kaynağı COSO çerçevesidir: kontrol ortamı, risk değerlendirme, kontrol faaliyetleri, bilgi ve iletişim, izleme. Küçük bir işletme için pratik çekirdek kısa bir listedir.

**Görevler ayrılığı.** Tek bir kişi şunların hepsini yapamamalıdır: bir işlemi yetkilendirmek, kaydetmek, varlığı elinde tutmak ve mutabakatını yapmak.

| Süreç | Bunları ayır |
|---|---|
| Satın alma | Talep, onay, teslim alma, faturayı girme, ödeme |
| Ödemeler | Ödeme listesini hazırlama, onaylama, bankada serbest bırakma, banka mutabakatı |
| Satış | Fiyat ve vade belirleme, faturalama, tahsilat, alacak dekontu düzenleme, alacak silme |
| Bordro | Çalışan ekleme ve ücret değiştirme, bordroyu çalıştırma, onaylama, ödeme |
| Tedarikçi ana verisi | Tedarikçi ya da banka bilgisi oluşturma ve değiştirme ile tedarikçiye ödeme |

Ekip görevleri ayıramayacak kadar küçükse telafi edici kontroller kullan: sahibi her ay banka ekstrelerini ve bordro raporlarını doğrudan inceler, her ödemeyi bankada kendisi onaylar ve ekstreleri açılmamış olarak alır.

**Onay matrisi.** Kimin işletmeyi neye bağlayabileceğini yaz.

```text
Tür                               A'ya kadar        A ile B arası      B'nin üstü
Bütçe içi olağan alımlar          Ekip lideri       Müdür              Genel müdür
Bütçe dışı harcama                Müdür             Genel müdür        Sahibi
Yeni yinelenen sözleşmeler        Müdür + finans incelemesi            Sahibi
İşe alım ve ücret değişikliği     Genel müdür                          Sahibi
%X üstü müşteri indirimi          Satış müdürü      Genel müdür        Sahibi
Alacak silme ve alacak dekontu    Finans müdürü     Genel müdür        Sahibi
```

A ve B tutarlarını sahibi belirler. İş olup bittikten sonra verilen onay kontrol değil, bilgilendirmedir.

**Diğer temeller**

- Her bilanço hesabının aylık mutabakatı; ikinci bir kişinin incelemesiyle.
- Eşiğin üstündeki harcamalar için sipariş formu; ödemeden önce üçlü eşleştirme.
- Numaralı faturalar ve alacak dekontları; boşluklar araştırılır.
- Masraf politikası: neyin karşılandığı, fiş zorunluluğu, onaylayan asla talep eden değildir.
- Limitli şirket kartları, her harcama için fiş, aylık inceleme.
- Muhasebe ve banka sistemlerinde role göre sınırlı erişim hakları; kişisel kullanıcılar; ayrılışta kaldırılır; yılda iki kez gözden geçirilir.
- Kilitli kapalı dönemler; eşiğin üstündeki fişler hazırlayandan başka biri tarafından incelenir.
- Finansal verinin yedekleri; test edilmiş.
- Finans rollerindeki kişiler için zorunlu izin; o sırada işi başkası yapar.
- Kaygıların gizli olarak iletilebileceği bir yol. Yayımlanmış hile araştırmaları, çalışan hilelerinin en sık ihbarla ortaya çıktığını tutarlı biçimde bulmaktadır.
- Yılda bir fiili varlıklarla karşılaştırılan duran varlık kayıt defteri.

Kontroller zamana mal olur. Riske göre boyutlandır: nakitte, bordroda, tedarikçi banka bilgilerinde ve alacak dekontlarında sıkı; küçük olağan kalemlerde hafif.

## 8. Hile ve hata: uyarı işaretleri

Anormalliklerin çoğu hatadır. Bir işareti asla kanıt olarak değil, bakmak için bir neden olarak gör.

**Klasik koşullar** (kriminolog Donald Cressey'in tarif ettiği hile üçgeni): kişi üzerinde baskı, zayıf kontrollerin sağladığı fırsat ve bir haklı çıkarma. Kontroller fırsatı ortadan kaldırır.

**Rakamlarda**

- Birkaç dönem boyunca kâr artarken işletme nakit akışının düşmesi.
- Alacakların ya da stokun satıştan çok daha hızlı büyümesi.
- Gelirin dönemin son günlerinde yoğunlaşması, ardından sonraki dönemin başında alacak dekontları.
- Yuvarlak tutarlı fişler, olağandışı saatlerde ya da olağandışı kullanıcılarca atılan fişler, belgesiz gelir fişleri.
- Açık bir neden olmadan sektörün hayli üstünde marjlar.
- Adresi ya da vergi numarası olmayan ya da bir çalışanla aynı banka hesabına sahip tedarikçiler.
- Onay sınırının hemen altındaki faturalar ya da aynı tedarikçiden ardışık numaralı faturalar.
- Mükerrer ödemeler; banka bilgileri yakın zamanda değişmiş bir tedarikçiye ödemeler.
- Kimsenin tanımadığı kişiler için bordro kayıtları; kalıbın dışında fazla mesai ya da masraf.
- Banka mutabakatlarında eski mutabakat kalemleri; sık "düzeltmeler".
- Çok sayıda alacak dekontu ya da silinen alacağı olan ve nakdi tahsil eden kişinin yönettiği müşteri hesapları.

**Davranışta ve süreçte**

- Bir kişinin bir süreci uçtan uca kontrol etmesi ve paylaşmaya, izne çıkmaya ya da incelenmeye direnmesi.
- Eksik belgeler, asıl yerine fotokopi, basit sorulara geç cevap.
- Belirli bir tedarikçi ya da müşteriyle olağandışı yakın ilişki.
- Yukarıdan gelen "ne pahasına olursa olsun" bir rakamı tutturma baskısı.

**Ne yapmalı.** Gözlemleneni belgeleriyle kaydet. İlgili kişiye değil, sahibine ya da o alanın üstündeki kişiye bildir. Yetkili bir profesyonelin bağımsız incelemesini öner. Kayıtları koru; hiçbir şeyi değiştirme. Kişileri suçlama, onlarla yüzleşme, kendin soruşturma.

**Hileyi olduğu kadar hatayı da bulan basit analitik testler:** mükerrer fatura numarası ve tutar araması; tedarikçi banka hesaplarının çalışan banka hesaplarıyla eşleştirilmesi; hafta sonu ve tatil günü ödemeleri; belge sıralarındaki boşluklar; gider satırlarının önceki aylarla karşılaştırması; büyük veri kümelerinde ilk basamak dağılımı kontrolü (Benford yasası). Sonuncusu tek başına asla kanıt değil, soru sormak için bir vesiledir.

## 9. Denetçiye, bankaya, yatırımcıya ve mali müşavire hazırlık

**Hepsinde ortak:** temiz ve mutabık defterler, kapalı bir dönem, bulunabilir belgeler, tek bir muhatap ve eksiksiz, doğru cevaplar. Olguları asla dinleyiciye göre uyarlama; açıklamayı uyarla.

**Denetçi ya da dış muhasebeci**

- Dönemin mizanı ve büyük defteri.
- Her bilanço hesabı için bir mutabakat ya da çizelge.
- Yıl sonu tarihli banka ekstreleri ve teyitler.
- Yıl sonu sonrası tahsilat ve ödemelerle birlikte yaşlandırılmış alacaklar ve borçlar.
- Girişleri, çıkışları ve faturalarıyla duran varlık kayıt defteri.
- Stok sayım tutanakları ve değerleme.
- Kredi sözleşmeleri, kira sözleşmeleri, önemli sözleşmeler, ortak ya da yönetim kurulu kararları.
- Bordro özetleri ve vergi beyannameleri.
- Yapılan tahmin ve yargıların dayanaklarıyla listesi.
- İlişkili taraf işlemlerinin listesi (sahip, aile, bağlı şirketler).

**Banka**

- Geçmiş tablolar (genellikle üç yıl) ve cari yılın bugüne kadarki rakamları.
- Nakit tahmini ve kredi taahhüdü hesapları dahil, varsayımlarıyla öngörü.
- Paranın ne için olduğu ve nasıl geri ödeneceği; kötü senaryoyla.
- Yaşlandırılmış alacaklar ve borçlar, müşteri yoğunlaşması, mevcut borçlar ve teminatlar.

**Yatırımcı**

- Aynı mali temel; ek olarak tam tanımlarıyla KPI'lar, kohort verisi, kanal bazında birim ekonomisi, etken bazlı plan ve toplanan paranın nakit ömrünü hangi kilometre taşına kadar uzattığı.
- İnceleme sürecinde her rakamın deftere kadar izleneceğini bekle. İzlenemeyen bir rakam sunumda yer almamalıdır.

**Mali müşavir ya da vergi danışmanı**

- Olguları ve soruları erkenden getir; işlemden sonra değil, önce.
- Yıl sonu rakamları, duran varlık alımları, sahip işlemleri, sınır ötesi satış ve alımlar, personel değişiklikleri, olağandışı her şey.
- Neyin ne zaman ödeneceğini, hangi seçimlik hakların ya da istisnaların bulunduğunu ve hangi kayıtların tutulacağını sor. Verilen görüşü ve tarihini kaydet.

## 10. Finans takvimi

Her yinelenen yükümlülüğü ve sahibini içeren tek bir takvim tut. Tarihler ve eşikler yereldir: doğrula, sonra kaydet.

```text
Haftalık     Banka incelemesi ve kodlama; alacak takibi; ödeme günü; 13 haftalık nakit tahmini güncellemesi
Aylık        Kapanış; mutabakatlar; bordro ve bordro vergileri; yönetim raporu; öngörü güncellemesi; aylık beyanlar
Üç aylık     Dönemsel beyanlar; vergi taksitleri; kredi taahhüdü raporlaması; sahip ya da yönetim kurulu değerlendirmesi; KPI tanım kontrolü
Altı aylık   Erişim hakları incelemesi; yinelenen gider incelemesi; sigorta incelemesi
Yıllık       Bütçe; yıl sonu kapanışı; yasal mali tablolar; vergi beyannameleri; gerekiyorsa denetim; stok sayımı;
             varlık kayıt defteri kontrolü; ücret değerlendirmesi; tedarikçi sözleşme yenilemeleri; kontrollerin gözden geçirilmesi
```

Kaçırılan bir beyan cezaya ve dikkate mal olur. Her tarihten önce hatırlatmaları olan bir takvim, var olan en ucuz kontrollerden biridir.
