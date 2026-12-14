# Triyaj ve eskalasyon

Neyin önce yanıtlanacağına karar verirken, yanıt hedefleri belirlerken, kuyrukları ve kademeleri düzenlerken, bir dosyayı başkasına devrederken, hata raporu yazarken ya da bir olay ya da kesinti sırasında iletişim kurarken bu dosyayı oku.

## İçindekiler

1. Triyaj ne işe yarar
2. Talep alımı: her talepte olması gerekenler
3. Kategoriler ve etiketler
4. Öncelik: etki ve aciliyet
5. Yanıt ve güncelleme hedefleri (SLA)
6. Kuyruklar, sahiplik ve yönlendirme
7. Kademeler ve birlikte çözme
8. Ne zaman ve nasıl üst seviyeye aktarılır
9. Eskalasyon notu
10. Yazılım ekibi için hata raporları
11. Aktarılan dosyaların takibi
12. Olaylar ve kesintiler
13. Olay iletişimi şablonları
14. Olaydan sonra
15. Birikmiş talepleri eritmek
16. Kontrol listesi

## 1. Triyaj ne işe yarar

Triyaj, gelen her temas için, kimse çözmeye girişmeden önce, dakikalar içinde dört soruyu yanıtlar:

1. **Bu nedir?** (kategori ve iletişim nedeni)
2. **Ne kadar kötü ve ne kadar acil?** (öncelik)
3. **Kim ilgilenmeli?** (kuyruk ya da kişi)
4. **Daha büyük bir şeyin parçası mı?** (bilinen sorun, olay, mükerrer kayıt)

Triyaj olmadan kuyruk ilk gelen ilk alır ya da en çok bağıran önce alır düzeniyle işlenir. İkisi de yanlıştır: ödeme alamayan müşteri, kırk tane "profil fotoğrafımı nasıl değiştiririm" sorusunun arkasında bekler ve en kibar müşteriler en son hizmet alır.

Triyaj kısa ve ayrı bir adımdır. Triyaj yapan kişi çözmez; ayırır, etiketler, önceliği belirler, mükerrerleri birleştirir, iki dakikadan kısa süren tek dokunuşluk yanıtları gönderir ve devam eder. Küçük bir ekipte bu, her vardiyanın ilk bölümü için dönüşümlü bir roldür. Bir yapay zeka ajanı için her yeni mesajın üzerinden yapılan ilk geçiştir.

## 2. Talep alımı: her talepte olması gerekenler

Eksiksiz gelen bir talep tek yanıtta çözülür. Alımı (iletişim formu, sohbet ön soruları, telefon metni) bunu mümkün kılan en az bilgiyi toplayacak biçimde tasarla; fazlasını değil. Her ek alan, yarıda bırakılan temaslara mal olur.

| Her zaman | Gerektiğinde |
|---|---|
| Kim oldukları (hesap e-postası ya da kimliği) | Sipariş, fatura ya da işlem numarası |
| Ne yapmaya çalıştıkları | Cihaz, işletim sistemi, tarayıcı, uygulama sürümü |
| Bunun yerine ne olduğu | Hata metninin aynısı ya da ekran görüntüsü |
| Ne zaman olduğu | Daha önce denenen adımlar |
| Onları nasıl etkilediği (duruyor, yavaşlıyor, merak ediyor) | Yetiştirmeleri gereken son tarih |

Kurallar:

- **Sormadan önce bak.** Hesap planı, son siparişi ya da cihazı gösteriyorsa müşteriye sorma.
- **Her şeyi bir kez sor.** Bilgi eksikse tamamını tek mesajda, numaralı olarak, nedeniyle birlikte iste ve her birini nerede bulacaklarını söyle.
- **Mükerrerleri birleştir.** Aynı sorun için e-posta, sohbet ve sosyal medyadan yazan aynı müşteri tek dosyadır. Birleştir ve tercih ettikleri kanaldan bir kez yanıtla.
- **Dürüst bir alındı bildirimi.** Otomatik alındı mesajı, o öncelik için gerçek beklenen yanıt süresini söylemeli ve durum sayfasına, en yararlı yardım makalelerine bağlantı vermelidir. Bu bir ilk yanıt değildir ve öyle sayılmamalıdır.

## 3. Kategoriler ve etiketler

Her teması sabit bir listeden tek bir **iletişim nedeni** ile etiketle. Bu, destek işlevinin ürettiği en değerli veridir (`feedback-and-retention.md` dosyasına bak).

İşleyen bir şema iki düzeylidir ve toplamda kırk civarı nedenin altında kalır:

```text
Alan                   Neden (örnekler)
Hesap ve giriş         Giriş yapamıyorum / Parola sıfırlama / E-posta değişikliği / İki adımlı doğrulama / Hesap kapatma
Faturalandırma         Tanımadığım çekim / İade talebi / Fatura gerekiyor / Başarısız ödeme / Plan değişikliği
Sipariş ve teslimat    Siparişim nerede / Hasarlı / Yanlış ürün / İade / Adres değişikliği
Ürün: nasıl yapılır    [Özellik] nasıl kullanılır (her ana özellik için bir neden)
Ürün: hata             [Özellik]te hata / Performans / Yanlış veri / Entegrasyon çalışmıyor
Özellik talebi         Eksik özellik / İyileştirme
Satış öncesi           Fiyat sorusu / Uygunluk / Deneme
Şikayet                Hizmet hakkında / Ürün hakkında / Politika hakkında
Diğer                  İstenmeyen mesaj / Yanlış şirket / İş birliği
```

Yararlı kalan bir etiket listesinin kuralları:

- **Nedenler müşterinin neden ulaştığını anlatır,** onların ifadesiyle; temsilcinin ne yaptığını ("14 numaralı makro gönderildi") ya da düzeltecek ekibi değil.
- **Her talepte tek birincil neden.** Ürün alanı, hata numarası ve olay numarası için ikincil etiketlere izin var.
- **"Diğer" hacmin yaklaşık %5'inin altında.** Büyürse bir örneklem oku ve neden ekle ya da yeniden adlandır.
- **Listeyi her çeyrekte gözden geçir.** Kimsenin kullanmadığı nedenleri birleştir, hacmin yaklaşık %15'inden fazlasını tutan nedeni böl.
- **Her neden için tek satırlık tanım ve bir örnek yaz.** Aynı talebi etiketleyen iki kişi aynı etiketi seçmelidir; bunu kalite kalibrasyonunda kontrol et.

## 4. Öncelik: etki ve aciliyet

Öncelik iki sorudan çıkar; üsluptan, yalnızca müşteri büyüklüğünden ya da kaç kez yazdıklarından değil.

**Etki:** zarar ne kadar ve kaç kişiye?

| Etki | Anlamı |
|---|---|
| Yüksek | Müşteri ürünün ya da hizmetin özünü kullanamıyor; para, veri, güvenlik ya da hukuki risk söz konusu; ya da çok sayıda müşteri etkileniyor |
| Orta | Önemli bir işlev bozuk ya da zayıflamış ama geçici çözüm var; ya da tek bir müşterinin işi ciddi biçimde yavaşlıyor |
| Düşük | Küçük kusur, görsel sorun, soru ya da talep; iş normal sürüyor |

**Aciliyet:** zarar ne kadar hızlı büyüyor?

| Aciliyet | Anlamı |
|---|---|
| Yüksek | Şu an yaşanıyor ve kötüleşiyor ya da saatler içinde kesin bir son tarih var (etkinlik, maaş ödemesi, sevkiyat, beyanname tarihi) |
| Orta | Günler içinde çözülmeli; son tarih var ama hemen değil |
| Düşük | Son tarih yok; zarar vermeden bekleyebilir |

**Öncelik matrisi**

| | Aciliyet yüksek | Aciliyet orta | Aciliyet düşük |
|---|---|---|---|
| **Etki yüksek** | P1 Kritik | P2 Yüksek | P3 Normal |
| **Etki orta** | P2 Yüksek | P3 Normal | P4 Düşük |
| **Etki düşük** | P3 Normal | P4 Düşük | P4 Düşük |

**Örnekler**

| Durum | Öncelik | Neden |
|---|---|---|
| Kimse giriş yapamıyor | P1 | Yüksek etki, çok müşteri, büyüyor |
| Bir mağazanın ödeme sayfası kampanya gününde çalışmıyor | P1 | Her dakika para kaybı, son tarih şimdi |
| Müşteriden iki kez çekim yapılmış | P2 | Para söz konusu, tek müşteri, büyümüyor |
| Rapor yanlış toplamlarla dışa aktarılıyor, geçici çözüm var | P2 ya da P3 | Veri doğruluğu; son tarihe bağlı |
| Sipariş hasarlı geldi | P3 | Tek müşteri, standart süreç |
| Ekip üyesi nasıl eklerim? | P4 | Soru, son tarih yok; yine de tek dokunuşta yanıtlanmalı |
| Özellik talebi | P4 | Beklemesinin zararı yok; alındığını bildir ve kaydet |

**Şunlarda önceliği her zaman yükselt:** güvenlik ya da gizlilik kaygısı, dolandırıcılık ya da hesap ele geçirme şüphesi, can ve mal güvenliği, kırılgan durumdaki müşteri, hukuki ya da düzenleyici kurum teması, söz verilen geri aramanın yapılmadığı müşteri ve hedefini zaten aşmış her talep.

**Önceliği asla şunlara göre belirleme:** mesajın ne kadar öfkeli olduğu, büyük harfler ya da yorum yazma tehdidi. Öfke yanıtın tonunu değiştirir ve daha hızlı bir insan yanıtını haklı kılabilir; ama yüksek sese göre öncelik, her müşteriye bağırmayı öğretir. Ticari kademeler varsa (örneğin daha hızlı destek içeren ücretli plan), bunları gayriresmi bir alışkanlık olarak değil, matrisin üzerine eklenen ayrı ve açık bir kural olarak uygula.

Müşteri etkiyi anlatabilir; önceliği işletme belirler. Form müşterinin "acil" seçmesine izin veriyorsa bunu girdi olarak al ve triyajda teyit et.

## 5. Yanıt ve güncelleme hedefleri (SLA)

Hizmet düzeyi hedefi, zamanla ilgili bir sözdür. Her öncelik için tek değil üç saat kur:

- **İlk yanıt:** bir insanın (ya da gerçek yanıt veren bir yapay zeka ajanının) içeriği olan bir yanıt vermesine kadar geçen süre.
- **Sonraki güncelleme:** dosya açıkken müşterinin haber için bekleyeceği en uzun süre; haber "hâlâ çalışıyoruz, bir sonraki güncelleme 15:00'te" olsa bile.
- **Çözüm hedefi:** o öncelikteki dosyaların çoğunun çözülmesi gereken süre. Garanti değil hedeftir, çünkü bazı düzeltmeler başkalarına bağlıdır.

**Örnek başlangıç noktası.** Bunlar sektör standardı değil, uyarlanacak yer tutuculardır. Gerçek hedefleri kendi verinden ve kapasitenden çıkar.

| Öncelik | İlk yanıt | Sonraki güncelleme | Çözüm hedefi | Kapsam |
|---|---|---|---|---|
| P1 Kritik | 15 ila 30 dakika | 30 ila 60 dakikada bir | Saatler | İşletmenin nöbetçisi olduğu her an |
| P2 Yüksek | 1 ila 2 iş saati | Günlük ya da söz verildiği gibi | 1 ila 2 iş günü | Mesai saatleri |
| P3 Normal | 4 ila 8 iş saati | 2 ila 3 iş gününde bir | 3 ila 5 iş günü | Mesai saatleri |
| P4 Düşük | 1 ila 2 iş günü | Haber olduğunda | 5 ila 10 iş günü | Mesai saatleri |

Tutabileceğin hedefler nasıl konur:

1. **Şu an ne yaptığını ölç.** Son 8 ila 12 haftayı önceliğe göre al: ilk yanıt ve çözüm süresinin ortancası ve 90. yüzdeliği.
2. **Hedefi, zaten yaklaşık %80 ila %90 oranında başardığın noktaya yakın koy,** sonra iyileştir. Yarı yarıya kaçırılan hedef süstür.
3. **Saati tanımla.** İş saati mi takvim saati mi, hangi saat dilimi, müşteri beklenirken saat duruyor mu. Bunu yaz; SLA tartışmalarının çoğu işle değil saatle ilgilidir.
4. **Tutturma oranını yüzde olarak raporla** (hedefi tutan talepler bölü hedefi olan talepler), önceliğe göre; aşımlara tek tek bak. `metrics-and-quality.md` dosyasına bak.
5. **Yalnızca tutabileceğini yayımla.** İç hedefler, kamuya verilen sözlerden sıkı olabilir. Kredi ya da ceza içeren sözleşmesel SLA hukuki bir taahhüttür: işin sahibinin onayını ve hukuk incelemesini gerektirir.
6. **Kanal beklentileri farklıdır.** Canlı sohbet ve telefon saniyeler ya da dakikalar içinde yanıtlanır; yanıtlanamıyorsa o saatlerde sunulmamalıdır. E-posta saatler içinde. Sosyal medya yanıtları herkese açıktır; hızlıca alındığını bildir ve ayrıntıyı özel kanala taşı.

**Müşteriler için en önemli saat güncelleme saatidir.** İnsanlar uzun süren bir düzeltmeye sessizlikten çok daha iyi katlanır. Perşembeye haber sözü verdiysen ve haber yoksa, perşembe günü yaz ve bunu söyle.

## 6. Kuyruklar, sahiplik ve yönlendirme

- **Her talebin her an tam bir sahibi vardır:** "ekip" değil, adı belli bir kişi ya da ajan. Sahiplik değiştiğinde önceki sahip bunu talebe yazar, yenisi kabul eder.
- **Kuyruğu öncelik sırasıyla, sonra hedef aşımına kalan süreye göre işle;** en yeniden ya da en kolaydan başlayarak değil. Kolay talepleri seçmek bireysel sayıları yükseltir, zor olanları çürümeye bırakır.
- **Yönlendirme kuralları** talepleri mümkün olduğunda otomatik olarak doğru yere gönderir: iletişim nedenine (fatura, teknik), dile, müşteri segmentine ya da ürüne göre. Kuralları az tut, yanlış yönlendirmeleri haftalık gözden geçir.
- **Önemli görünümler:** atanmamış, hedefi aşmak üzere, hedefi aşmış, bizde bekleyen, N günden uzun süredir müşteride bekleyen, aktarılmış ve başka ekipte bekleyen, yeniden açılmış.
- **Durumlar** az ve net olmalı: Yeni, Açık (sıradaki adım bizde), Beklemede (sıradaki adım müşteride), Askıda (üçüncü taraf ya da başka ekipte), Çözüldü, Kapandı.
- **Beklemede bir park yeri değildir.** Müşteriyi bekleyen talep, belirli bir gün sayısından sonra tek bir nazik hatırlatma alır; ardından, yanıtlayarak yeniden açılabileceğini söyleyen net bir kapanış mesajı gider. Başka ekibi bekleyen talep hâlâ desteğe aittir ve müşteri hâlâ güncelleme alır.
- **Yeniden açılan talepler** mümkünse aynı sahibe döner; çözüm işe yaramadıysa öncelik bir düzey yükselir.

## 7. Kademeler ve birlikte çözme

Kimin neyle ilgileneceğini düzenlemenin iki yaygın yolu vardır.

**Kademeli destek**

| Kademe | Neyi ele alır | Tipik sonuç |
|---|---|---|
| Kademe 0 | Self servis: yardım merkezi, ürün içi yönlendirme, yapay zeka ajanı | Müşteri bir insana gerek kalmadan çözer |
| Kademe 1 | İlk temas: nasıl yapılır, hesap, fatura, bilinen sorunlar, standart talepler | Temasların çoğunu bir iki yanıtta çözer |
| Kademe 2 | İnceleme, yapılandırma ya da veri erişimi gerektiren karmaşık ya da teknik dosyalar | Çözer ya da yeniden üretilebilir bir hata raporu çıkarır |
| Kademe 3 | Yazılım ekibi, ürün ekibi ya da uzmanlar (finans, hukuk, güvenlik) | Hataları düzeltir, karar verir |

Kademeleri yürütmek ve öğretmek kolaydır; ama her devir bekleme ekler ve müşteriden bir yabancıyı beklemesini ister. İlk kademeyi olabildiğince çok şeyi çözebilir halde tut: kademe eklemeden önce erişim, yetki ve bilgi ver.

**Birlikte çözme** (swarming; devir yerine iş birliği): dosyayı ilk alan kişi elinde tutar ve bilgisi olanı ortak bir kanal üzerinden çağırarak birlikte çözer. Müşteri tek kişiyle muhatap olur; bilgi sonrasında bir makaleye dökülür. Küçük ekiplere ve karmaşık ürünlere uyar. Yardım istemenin normal, yardım etmenin de iş sayıldığı bir kültür gerektirir.

Hangisi kullanılırsa kullanılsın: **müşteri kendini asla tekrar etmez** ve aktarılan bir dosyayı çözmekte kullanılan bilgi ilk hatta geri akar ki bir sonraki orada çözülsün.

## 8. Ne zaman ve nasıl üst seviyeye aktarılır

Dosya yalnızca tatsız olduğunda değil, şunlardan biri doğru olduğunda aktar:

| Tetikleyici | Kime aktarılır |
|---|---|
| Sende olmayan erişim, izin ya da beceri gerekiyor | Kademe 2 ya da ilgili uzman |
| Yeniden üretilebilir ürün hatası | Yazılım ekibi, anlaşılan hata yoluyla |
| Yetkinin ötesinde karar (sınırın üzerinde iade, politika istisnası, sözleşme değişikliği) | Destek lideri, finans ya da işin sahibi |
| Güvenlik, gizlilik, dolandırıcılık ya da hesap ele geçirme | Güvenlik ya da görevlendirilen kişi, derhal |
| Hukuki tehdit, düzenleyici kurum, basın, resmi şikayet | İşin sahibi ya da hukuk, derhal |
| Can ve mal güvenliği riski ya da risk altında kırılgan bir müşteri | Bir insan lider, derhal |
| Hedef aşılmak üzere ve tıkandın | Destek lideri |
| Çözülmemiş aynı sorun için üçüncü temas | Destek lideri, geçmişle birlikte |
| Kısa sürede aynı şeyi bildiren birkaç müşteri | Olay süreci (12. bölüm) |

Aktarmadan önce sana düşen işi yap: yeniden üret, bilinen sorunlara ve bilgi bankasına bak, kanıtı topla ve belgelenmiş çözümleri dene. Bir aramayla çözülebilecek bir aktarma iki kişinin zamanını boşa harcar. Başkalarının muhtemelen bildiği bir şeyde kabaca 15 ila 20 dakika tıkandıktan sonra sor; bu başarısızlık değil, daha hızlı yoldur.

**Müşteriye ne olduğunu söyle:** dosyanın bir uzmana gittiğini, nedenini, uzmanın ne yapacağını, bir sonraki haberi ne zaman alacaklarını ve yeniden anlatmak zorunda kalmayacaklarını. Sonra, sahiplik açıkça devredilmedikçe iletişimin sahibi olarak kal.

**İşlevsel ve hiyerarşik aktarma farklıdır.** İşlevsel: başka becerisi ya da erişimi olan birine. Hiyerarşik: risk, bir karar ya da müşterinin yönetici istemesi nedeniyle daha fazla yetkisi olan birine. Müşteri yönetici istediğinde direnme ve kişisel alma: dosyayı özetle, şimdiye kadar ne sunduğunu yaz ve tüm bağlamıyla ilet. Olgular farklı değilse yönetici, temsilcinin izinli olduğundan fazlasını sunmamalıdır; yoksa müşterilerin öğrendiği ders "yönetici istemek kazandırır" olur.

## 9. Eskalasyon notu

Alan kişi, görüşmeyi açmadan ve soru sormadan harekete geçebilmelidir.

```text
ESKALASYON
Müşteri:          [ad, hesap kimliği, plan ya da segment]
Öncelik:          [P1 ila P4] ve nedeni
Özet:             Tek cümle: müşterinin gözünden ne yanlış.
Etki:             Neyi yapamıyorlar, ne zamandan beri, varsa son tarih, etkilenen kullanıcı sayısı.
Ne oldu:          Tarih ve saatleriyle (saat dilimiyle) kısa zaman çizelgesi.
Kanıt:            Hata metni, ekran görüntüleri, kimlikler, günlük ya da sipariş bağlantıları.
Denenenler:       Ne yapıldı ve ne sonuç verdi (tekrarlanmasın diye).
İhtiyacım:        Senden istenen belirli eylem ya da karar.
Müşteriye söylenen: Ne söz verdik ve bir sonraki güncellemenin saati.
İletişim sahibi:  Müşteriyi kim bilgilendiriyor.
```

**Zayıf:** "Müşteri faturaların bozuk olduğunu söylüyor, bakar mısınız. Acil!!"

**Güçlü:** "48213 numaralı hesap (İşletme planı). 12 Mayıs yaklaşık 09:00'dan (UTC) beri, 11 Mayıs'taki plan değişikliğinden sonra oluşturulan faturaların PDF'inde vergi 0 görünüyor; CSV dışa aktarımı doğru. O tarihten sonraki 14 faturanın tamamı etkileniyor. Müşterinin faturaları cumaya kadar muhasebecisine göndermesi gerekiyor. Test hesabımızda dönem ortasında plan değiştirerek yeniden üretildi. PDF'leri yeniden oluşturmak denendi: sonuç aynı. İhtiyaç: hatanın teyidi ve düzeltilmiş PDF'lerin yeniden üretilip üretilemeyeceği. Müşteriye bir uzmanın incelediği ve çarşamba 16:00'ya (UTC) kadar benden haber alacağı söylendi."

## 10. Yazılım ekibi için hata raporları

Hata raporu, görüşmeyi hiç görmemiş ve elinde on başka iş olan biri için yazılır. Görevi, sorunu dakikalar içinde yeniden üretmelerini sağlamaktır.

```text
Başlık:       [Nerede] [ne ters gidiyor] [hangi koşulda]
              örn. "Dönem ortası plan değişikliğinden sonra fatura PDF'i vergiyi 0 gösteriyor"

Ortam:        Ürün sürümü ya da derlemesi, platform, tarayıcı ya da cihaz ve işletim sistemi,
              hesap türü, gerekirse bölge ya da dil.

Yeniden üretme adımları:
  1. ...
  2. ...
  3. ...

Beklenen:     Ne olmalıydı.
Gerçekleşen:  Bunun yerine ne oluyor; hata metninin aynısıyla.

Sıklık:       Her zaman / bazen (M denemede N) / bir kez.
Başlangıç:    İlk görüldüğü an (tarih, saat, saat dilimi). Yakın zamanlı değişiklik (sürüm, plan
              değişikliği, içe aktarma).
Kapsam:       Şimdiye kadarki müşteri ve talep sayısı (bağlantılar). Tek müşteri mi çok mu? Hangi segmentler?
Etki:         Müşteriler neyi yapamıyor; para, veri ya da son tarih söz konusu mu.
Geçici çözüm: Yok / [adımlar]. Müşterilere verildi mi?
Kanıt:        Ekran görüntüleri, ekran kaydı, konsol ya da ağ hataları, istek kimlikleri, günlük bağlantıları.
Denenenler:   Desteğin zaten elediği olasılıklar.
Önerilen ciddiyet: [aşağıya bak], nedeniyle.
```

Kurallar:

- **Her raporda tek hata.** İlgili olanları bağla.
- **Önce kendin yeniden üret;** mümkünse bir test hesabında. Yeniden üretemiyorsan bunu söyle ve müşterinin ortamı hakkında bilinen her şeyi ver.
- **Teşhis değil olgu.** Ne olduğunu anlat; nedenle ilgili her tahmini tahmin olarak işaretle.
- **Mühendisin ihtiyaç duymadığı kişisel verileri çıkar;** asla parola, tam kart numarası ya da erişim anahtarı yapıştırma.
- **Önce mükerrer ara** ve dosyanı var olan rapora ekle: bir hatayı listede yukarı taşıyan şey etkilenen müşteri sayısıdır.
- **Hatayı etkilenen her talebe bağla** ki düzeldiğinde o müşterilerin hepsine haber verilebilsin.

**Ciddiyet ve öncelik farklıdır.** Ciddiyet hatayı tanımlar (kusur ne kadar kötü); öncelik, ne zaman düzeltileceğine dair iş kararıdır. Destek ciddiyeti önerir ve kanıtı sunar; önceliğe yazılım ve ürün ekibi karar verir. Yaygın bir ciddiyet ölçeği:

| Ciddiyet | Anlamı |
|---|---|
| S1 | Kesinti, veri kaybı ya da bozulması, güvenlik açığı, ödemelerin başarısız olması; geçici çözüm yok |
| S2 | Ana işlev çok kişi için kullanılamıyor ya da bir kısmı için geçici çözümsüz |
| S3 | İşlev aksıyor, geçici çözüm var |
| S4 | Küçük ya da görsel |

## 11. Aktarılan dosyaların takibi

- Aktarılan talepler bir destek görünümünde kalır ve güncelleme saatini korur. "Yazılım ekibinde" müşterinin kullanabileceği bir yanıt değildir.
- Takvimle yokla: P1 sürekli, P2 günlük, P3 haftalık. Söz değil durum iste.
- Düzelten ekibin taahhüt etmediği bir tarihi asla iletme. Bilineni söyle: "Neden bulundu ve düzeltme test ediliyor. Henüz bir yayın tarihim yok. Her durumda cuma günü size yazacağım."
- Düzeltme yayımlandığında doğrula, sonra etkilenen her müşteriye kişisel olarak haber ver; beklemekten vazgeçenlere de.
- Karar "düzeltilmeyecek" ya da "yakında değil" ise müşteriye açıkça söyle, geçici çözümü ver ve geri bildirimi kaydet. Talebi umutla açık bırakma.

## 12. Olaylar ve kesintiler

Olay, tek bir nedenin çok sayıda temas üretmesidir: kesinti, hatalı sürüm, ödeme arızası, kargo firması aksaması, veri sorunu. Şunlardan biri görüldüğü anda olay olarak ele al: kısa sürede aynı belirtiyi bildiren birkaç talep, bir izleme alarmı ya da herkesi etkileyecek bir şeye dair tek bir bildirim.

**Olay sırasında desteğin rolleri**

| Rol | Ne yapar |
|---|---|
| Destek olay lideri | Olay kanalına katılır, müşteriyi temsil eder, teknik liderden olguları alır, müşteri mesajlarını onaylar |
| İletişim | Durum güncellemelerini, uyarı şeridini, hazır yanıtı, sosyal medya yanıtını yazar ve yayımlar |
| Kuyruk | Gelen talepleri olay numarasıyla etiketler, hazır yanıtla yanıtlar, farklı olan dosyaları gözler |

Küçük bir ekipte üçünü tek kişi üstlenebilir. Bir yapay zeka ajanı tüm mesajların taslağını yazabilir ve talepleri etiketleyebilir; ama ilk kamuya açık açıklama ve neden ya da telafiyle ilgili her şey bir insanın onayını gerektirir.

**İlk 30 dakika**

1. **Teyit et ve ilan et.** Gerçek mi, ne kadar yaygın, ne zamandan beri? Numarası ve ciddiyeti olan bir olay aç.
2. **Bir ana talep oluştur** ve ilgili her talebi ona bağla.
3. **İlk kamuya açık duyuruyu yayımla** (durum sayfası, ürün içi şerit, sabitlenmiş sosyal medya gönderisi): neyin etkilendiği, üzerinde çalışıldığı, bir sonraki güncellemenin ne zaman olacağı. Nedeni öğrenmeyi bekleme.
4. **Gelen temaslar için hazır yanıtı** ve sohbet ile sosyal medya için kısa sürümünü yaz. Durum sayfasına yönlendir.
5. **Otomasyonu durdur ya da ayarla:** memnuniyet anketleri, pazarlama gönderimleri, otomatik "sizden haber alamadık" kapanışları ve artık yanlış olacak her bot yanıtı.
6. **Müşteriyle konuşan herkese** (destek, satış, hesap yöneticileri) aynı üç satırla bilgi ver: ne oluyor, ne denecek, ne denmeyecek.
7. **Güncelleme ritmini belirle** ve tut.

**Olay iletişiminin ilkeleri**

- **Önce hızlı, sonra eksiksiz.** Bildiğinle erken duyur; dürüst bir "inceliyoruz", yirmi dakikalık sessizlikten iyidir.
- **Müşterinin yaşadığını söyle,** iç arızayı değil: "kimlik doğrulama kümemizde sorun var" değil, "giriş yapamayabilirsiniz".
- **Kapsamı ve zamanı belirt:** kim etkileniyor, ne zamandan beri (saat dilimiyle).
- **Nedeni ya da düzelme saatini kamuya asla tahmin etme.** Tutamayacağın bir tahmin yerine bir sonraki güncellemenin saatini ver ve hiçbir şey değişmemiş olsa bile o saatte güncelle.
- **Verinin güvende olduğunu yalnızca teyit edildiyse söyle.** Kişisel veri söz konusu olabilirse dur, işin sahibini ve hukuku dahil et: birçok ülkede ihlal bildirimi kuralları ve süreleri vardır (Türkiye'de KVKK dahil; yerelde doğrulanacak).
- **Varsa geçici çözümü ver** ve müşterilerin ne yapmaması gerektiğini söyle (örneğin ödemeyi yeniden denemeyin).
- **Tek doğru kaynak.** Tam kayıt durum sayfasındadır; diğer her kanal oraya işaret eder.
- **Sahiplen.** Sade özür; tedarikçiyi suçlamak yok, küçültmek yok ("az sayıda kullanıcı" ifadesi, etkilenen kullanıcı için değersizdir).
- **Döngüyü kapat.** Çözümü duyur, müşterilerin bir şey yapması gerekip gerekmediğini söyle ve bir özetle devam et.

**Güncelleme ritmi (örnek):** tam kesintide 30 dakikada bir; kısmi ya da zayıflamış hizmette 60 dakikada bir; uzun süren küçük bir sorunda günde en az iki kez. Her mesajda bir sonraki güncellemenin saatini yaz.

## 13. Olay iletişimi şablonları

**İnceleniyor**

```text
[Başlık: Giriş sorunları]
Yayımlandı 10:12 (TSİ)

Bazı müşterilerimiz yaklaşık 09:55'ten beri giriş yapamıyor. Şu an inceliyoruz.
Gördüğümüz kadarıyla veriler ve zamanlanmış işler etkilenmiyor; bunu ayrıca teyit edeceğiz.
Bir sonraki güncelleme en geç 10:45'te.
```

**Tespit edildi**

```text
Güncelleme 10:41 (TSİ)

Giriş sorununun nedenini bulduk ve düzeltme üzerinde çalışıyoruz. Hâlihazırda giriş yapmış
olan müşterilerimiz çalışmaya devam edebilir. Oturumunuz kapandıysa lütfen parolanızı
sıfırlamayın; işe yaramaz ve gerekmiyor.
Bir sonraki güncelleme en geç 11:15'te.
```

**İzleniyor**

```text
Güncelleme 11:08 (TSİ)

Düzeltme devrede ve girişler yeniden çalışıyor. Hizmetin kararlı kaldığından emin olmak için
izliyoruz. Hâlâ giriş yapamıyorsanız sayfayı yenileyip yeniden deneyin, olmazsa bize yazın.
Bir sonraki güncelleme en geç 12:00'de.
```

**Çözüldü**

```text
Çözüldü 11:58 (TSİ)

Girişler 11:05'ten beri normal çalışıyor. 09:55 ile 11:05 arasında bazı müşterilerimiz giriş
yapamadı. Veri kaybı olmadı ve sizin bir şey yapmanıza gerek yok.
Yaşanan kesinti için özür dileriz. Ne olduğunu ve neyi değiştirdiğimizi anlatan bir özeti beş
iş günü içinde yayımlayacağız.
```

**Olay sırasındaki talepler için hazır yanıt**

```text
Merhaba [ad],

Yaklaşık 09:55'te bizim tarafımızda başlayan bir sorun nedeniyle giriş yapamıyorsunuz. Sorun
hesabınızda ya da parolanızda değil; değiştirmeniz gereken bir şey yok.

Yazılım ekibimiz şu an üzerinde çalışıyor. Canlı güncellemeler burada: [durum sayfası bağlantısı].
Mesajınızı olaya bağladım; düzelir düzelmez size ayrıca yazacağım.

Özellikle bu sabah işinizi durdurduysa, kesinti için özür dilerim.

[Temsilci adı]
```

**Çözümden sonra etkilenen müşterilere takip**

```text
Merhaba [ad],

Bu sabah bildirdiğiniz giriş sorunu düzeldi. 09:55'ten 11:05'e kadar sürdü.
Hesabınızdaki her şey bıraktığınız gibi duruyor.

Giriş yapmayı deneyip bir terslik görürseniz bana yazar mısınız? Her şey çalışıyorsa başka
bir şey yapmanıza gerek yok.

[Onaylandıysa: telafi için ne yaptığımız.]

[Temsilci adı]
```

## 14. Olaydan sonra

- **Bağlı her talebi yanıtla:** tek tek ya da toplu olarak çözüldü mesajıyla; hâlâ bozuk diyenleri yeniden aç.
- **Durdurulan otomasyonu geri aç** ve uyarı şeritlerini kaldır.
- **Maliyeti say:** talepler, etkilenen müşteriler, süre, ilk kamuya açık duyuruya kadar geçen zaman, iadeler ya da krediler, kayıp riski taşıyan hesaplar. Bunu olay değerlendirmesine ver.
- **Suçlamasız değerlendirmeye katıl:** müşteriler ne gördü, destek ilk ne zaman öğrendi ve izleme ne zaman öğrendi, neyi anlatmak zordu, hazır yanıt hangi soruları yanıtlamadı.
- **Önemli olaylarda müşteriye dönük bir özet yayımla:** sade dille ne oldu, etkisi, müşterinin anlayabileceği düzeyde nedeni ve neyin değiştirildiği. Suçlama yok, jargon yok, "bir daha asla olmayacak" sözü yok.
- **Telafi,** işin sahibinin ve finansın kararıdır; yalnızca şikayet edenlere değil, etkilenen herkese tutarlı biçimde uygulanır. `feedback-and-retention.md` dosyasına bak.
- **Bilgiyi güncelle:** makale, hazır yanıt, olay kılavuzu, tespit kuralı ("otuz dakikada aynı etiketle beş talep gelirse lidere alarm gider").

## 15. Birikmiş talepleri eritmek

Kuyruk, ekibin normal çalışmayla eritebileceğinin ötesine büyüdüğünde:

1. **Boyutunu çıkar.** Yaşa, önceliğe ve iletişim nedenine göre say. Birikim çoğu zaman defalarca tekrarlanan birkaç nedendir.
2. **Mümkünse girişi durdur.** En büyük nedeni düzelt ya da geçici çözümünü yayımla; o müşterilerin ilk baktığı yere bir şerit ya da makale koy; bot yanıtını düzelt.
3. **Kapıda dürüst ol.** Otomatik alındı mesajını ve iletişim sayfasını gerçek güncel yanıt süresine çevir.
4. **Tüm birikimi bir kez triyajdan geçir.** Mükerrerleri birleştir, istenmeyen mesajları kapat, tek dokunuşluk talepleri yanıtla ve aynı nedene sahip grupları toplu yanıtla (yine de ad ve belirli ayrıntıyla kişiselleştirerek).
5. **Ekibi böl:** bir kısım, birikim büyümesin diye yeni talepleri işler; bir kısım her öncelik içinde en eskiden başlar. Herkesin yalnızca yeni taleplere bakmasına izin verme.
6. **Eski talepler farklı bir açılış alır:** bekleyişi tek cümleyle kabul et, sorunun hâlâ sürüp sürmediğini yalnızca kendiliğinden çözülmüş olabilecekse sor, değilse tam yanıt ver.
7. **Sayı iyi görünsün diye yanıtlanmamış talepleri toplu kapatma.** Tek seçenek toplu bir "hâlâ etkileniyor musunuz?" mesajıysa nedenini söyle, gecikme için özür dile ve talebi yanıtlara açık tut.
8. **Normale dönene kadar her gün raporla:** birikim boyutu, en eski talebin yaşı, giren, çıkan. Sonra neden olduğunu bul: hacim sıçraması, kadro açığı, ürün değişikliği ya da süreç hatası.

## 16. Kontrol listesi

- [ ] Her yeni talebin bir iletişim nedeni, etki ve aciliyetten çıkan bir önceliği ve tek bir sahibi var.
- [ ] Mükerrerler birleştirildi; bilinen sorun talepleri ana talebe bağlandı.
- [ ] İlk yanıt, sonraki güncelleme ve çözüm için, saati tanımlanmış hedefler var.
- [ ] Kuyruk önceliğe ve hedef aşımına kalan süreye göre işleniyor.
- [ ] Aktarmalar tam notu taşıyor; müşteri ne olduğunu ve bir sonraki haberi ne zaman alacağını biliyor.
- [ ] Hata raporları yeniden üretilebilir, mükerrerden arınmış, gereksiz kişisel veri içermiyor ve taleplere bağlı.
- [ ] Aktarılan dosyalar güncelleme saatini koruyor ve takvimle yoklanıyor.
- [ ] Olay sırasında: erken kamuya açık duyuru, zamanında güncellemeler, tek doğru kaynak, tahmini neden ya da tarih yok.
- [ ] Olaydan sonra: etkilenen her müşteriye haber verildi, otomasyon geri açıldı, maliyet sayıldı, bilgi güncellendi.
