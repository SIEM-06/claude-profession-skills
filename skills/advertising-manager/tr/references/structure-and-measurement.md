# Ekonomi, ölçüm, yapı ve raporlama

## Birim ekonomisi

```text
Brüt marj                  = (fiyat - doğrudan maliyetler) / fiyat
Başabaş ROAS               = 1 / brüt marj
Başabaş CPA                = ortalama sipariş tutarı x brüt marj
Hedef CPA                  = başabaş CPA x (1 - kâr olarak tutulan pay)
                             ya da tekrar satın almayla: yaşam boyu brüt kâr / hedef LTV:CAC oranı
Beklenen dönüşüm           = bütçe / beklenen CPA
Gereken bütçe              = hedef dönüşüm x beklenen CPA

CPM  = maliyet / gösterim x 1000      CTR = tıklama / gösterim
CPC  = maliyet / tıklama              CVR = dönüşüm / tıklama
CPA  = maliyet / dönüşüm = CPC / CVR
ROAS = atfedilen gelir / reklam harcaması
MER  = toplam gelir / toplam pazarlama harcaması (harmanlanmış, platformdan bağımsız)
```

Kullanıcılara gösterilecek örnek hesap: fiyat 50, doğrudan maliyet 20, yani marj yüzde 60. Başabaş ROAS 1 / 0,6 = 1,67. Tek siparişte başabaş CPA 30. İşletme brüt kârın üçte birini tutmak istiyorsa hedef CPA 20. Yüzde 2 dönüşüm oranıyla karşılanabilir tıklama başı maliyet 20 x 0,02 = 0,40.

Bunu her zaman kullanıcının gerçek rakamlarıyla yap ve hesabı göster. Tekrar satın alma varsayılıyorsa bunu söyle ve tekrar oranına dair kanıt iste.

## Bütçe yeterli mi?

Bir kanalın, hem platformun teklif sistemi hem senin kararların için, öğrenilecek kadar dönüşüme ihtiyacı vardır. Kaba test: aylık bütçe bölü beklenen CPA. Bu ayda yalnızca bir avuç dönüşüm veriyorsa ya daha sık gerçekleşen ve yine de satışı öngören daha erken bir adıma optimize et, ya tek kampanyaya daralt, ya da testin yavaş ve yalnızca yön gösterici olacağını kabul et.

## Takip

1. **Dönüşüm tanımı:** ana dönüşüm (işletmenin parasını aldığı şey) ve ikincil olanlar (sepete ekleme, form başlatma, kayıt).
2. **Kurulum:** platformun etiketi ya da pikseli, artı sunuluyorsa sunucu tarafı ya da API bağlantısı; çünkü yalnızca tarayıcı tabanlı takip veri kaybeder. İki yoldan gönderilen olayları tekilleştir.
3. **Değer:** gerçek sipariş tutarını ya da adayların ne sıklıkla müşteriye dönüştüğüne dayalı bir aday başı değeri gönder.
4. **Çevrimdışı sonuçlar:** aday toplamada, hangi adayların nitelikli çıktığını ya da satın aldığını geri gönder. Bu olmadan platform iyi adayı değil, ucuz adayı bulmayı öğrenir.
5. **İzin:** hukukun gerektirdiği yerde etiketleri kullanıcının izin tercihine göre yükle ve platformun izin ayarlarını kullan. Gereklilikler ülkeye göre değişir: doğrula.
6. **Test:** gerçek bir test dönüşümü yap ve doğru değerle, bir kez ulaştığını gör.
7. **Birinci taraf veri:** müşteri ve aday listelerini hukuki dayanakla kur ve güncel tut; hariç tutmaları, yeniden pazarlamayı ve benzer kitle ya da sinyal kitlelerini bunlar besler.

### Adlandırma ve bağlantı etiketleme

Şöyle bir kalıp:

```text
Kampanya:    [ülke]_[amaç]_[huni aşaması]_[ürün ya da tema]_[tarih]
Reklam seti: [kitle]_[yerleşim]_[optimizasyon olayı]
Reklam:      [konsept]_[format]_[giriş]_[sürüm]
```

Web analitiği platform raporlarıyla karşılaştırılabilsin diye her varış bağlantısını tutarlı etiketle (kaynak, ortam, kampanya, içerik). Düzeni tek bir ortak belgede tut.

## Yapı

Platformlar arasında geçerli ilkeler:

- **Birleştir.** Bütçe tutan her birimin öğrenmeye yetecek dönüşüme ihtiyacı vardır. Küçük bir bütçeyi parçalamak her şeyi kalıcı bir öğrenme halinde tutar.
- **Bir nedenle böl:** farklı amaç, huni aşaması, ülke ya da dil, ürün marjı ya da korunması gereken bütçe.
- **Yeni müşteri aramayı yeniden pazarlamadan ve mevcut müşterilerden ayır** ya da mevcut müşterileri yeni müşteri kampanyalarından hariç tut ki rapor neyin yeni iş olduğunu göstersin.
- **Marka aramasını marka dışı aramadan ayır.** Marka terimleri ucuza dönüştürür çünkü kişi zaten geliyordu; karışınca her şeyi olduğundan iyi gösterir.

### Öğrenme eşikleri: söylemeden önce doğrula

Platformların yayımladığı rehberler değişir. Yalnızca yön gösterici olarak:

- Meta'nın yardım merkezi, öğrenme aşamasının bir reklam seti için 7 gün içinde kabaca 50 optimizasyon olayından sonra bittiğini anlatmış; önemli düzenlemelerin (hedefleme, kreatif, optimizasyon olayı, teklif stratejisi ya da büyük bir bütçe değişikliği) bunu yeniden başlattığını belirtmiştir. "Öğrenme sınırlı", reklam setinin o hacme ulaşmasının beklenmediği anlamına gelir; Meta'nın önerdiği çareler birleştirmek, kitleyi genişletmek, bütçeyi artırmak ya da daha sık gerçekleşen bir olaya optimize etmektir.
- Google'ın yardım merkezi, yeni bir kampanyanın ya da teklif stratejisinin yaklaşık bir hafta öğrenme durumu gösterebileceğini söylemiş; Performance Max'e hüküm vermeden önce birkaç hafta tanınmasını, bu sürede sık değişiklikten kaçınılmasını ve eksiksiz, çeşitli bir varlık seti (metin, birkaç oranda görsel, logo, video) sağlanmasını önermiştir.
- Uygulayıcılar genellikle, dönüşüm hacmi düşükken ya da dönüşüm sinyali gerçek müşteriyi yansıtmayan ucuz bir adayken hedeflemeyi tümüyle otomasyona bırakmamayı önerir.

Güncel resmî sayfaya bak, tarihiyle kaynak göster ve bulduğun yukarıdakinden farklıysa kullanıcıya söyle.

### Tipik başlangıç yapıları

**Arama:** marka kampanyası; temaya göre marka dışı kampanyalar, birbiriyle yakından ilgili anahtar kelimeler ve uyumlu reklam ve sayfalarla; negatif anahtar kelime listeleri; arama terimlerini haftalık gözden geçir. Eşleme türlerini ve teklif stratejisini dönüşüm hacmine göre seç: düşük hacimde daha fazla kontrol, yeterli güvenilir dönüşüm verisi oluşunca daha fazla otomasyon.

**Ücretli sosyal:** geniş ya da hafif tanımlı kitlelerle ve birkaç farklı kreatif konseptle bir yeni müşteri kampanyası; kitle yeterince büyükse bir yeniden pazarlama kampanyası; mevcut müşteriler yeni müşteri kampanyasından hariç ya da ayrı ele alınır.

**Otomatik çapraz kanal kampanya türleri** (Performance Max ya da Advantage+ gibi): doğru dönüşüm değerleri, güçlü ve çeşitli varlıklar ve birinci taraf kitle sinyalleriyle besle; marka hariç tutmalarını ve mevcut diğer kontrolleri kullan; sonuçların ne kadarının marka aramalarından ve mevcut müşterilerden geldiğini izle.

## Teklif ve bütçe

- Elindeki veriye uyan stratejiyle başla: hacim düşükken dönüşümleri en üst düzeye çıkarma ya da en düşük maliyet; istikrarlı bir dönüşüm geçmişi oluşunca hedef CPA ya da hedef ROAS.
- Hedefleri ekonomiden koy, sonra küçük adımlarla ayarla. Fazla sıkı hedefler dağıtımı durdurur.
- Bütçeleri kademeli değiştir. Büyük sıçramalar çoğu platformda dağıtımı sarsar. Ne büyüklükte bir değişikliğin öğrenmeyi yeniden başlattığına dair platformun güncel rehberine bak.
- Aya göre tempoyu izle: bugüne kadar planlanan harcama, gerçekleşen ve tahmin.
- Bütçenin bir kısmını (çoğu zaman yüzde 10 ila 20) testlere ayır.

## Atıf ve artımsallık

- Her platform dönüşümleri kendi penceresi ve modeliyle sayar; bu yüzden toplamları işletmenin gerçekte sattığından fazla eder. Bunu bekle.
- Üç görünümü karşılaştır: platformun bildirdiği, web analitiği ve işletmenin kendi kayıtları (siparişler, CRM). Farkları açıkla; hoşa gideni seçme.
- **Harmanlanmış görünüm:** MER ve toplam harcamaya karşı toplam yeni müşteri. Sahibin önemsediği rakam budur.
- **Artımsallık:** reklamlar olmasa gerçekleşmeyecek satışlar. Kontrol grubu testleriyle (reklamı görmeyen bir kitle ya da bölge), platformların etki çalışmalarıyla ya da bir kampanyayı bir süre kapatıp toplamı izleyerek ölç. Yeniden pazarlama ve marka araması platform raporlarında genellikle artımsal olarak olduklarından iyi görünür.
- **Pazarlama karması modellemesi,** birkaç kanalda daha büyük harcaması ve uzun geçmişi olan işletmelere uyar. İki kanaldaki küçük bir reklamveren için temiz takip, harmanlanmış rakamlar ve ara sıra bir kontrol grubu testi daha azıyla daha fazlasını verir.
- Çapraz kontrol olarak müşterilere işletmeyi nereden duyduklarını sor.

## Raporlama

Haftalık, kısa:

```text
HARCAMA        Gerçekleşen ve plan. Ay için tempo.
SONUÇ          Dönüşümler, hedefe göre CPA ya da ROAS. Harmanlanmış MER ve yeni müşteriler.
NE DEĞİŞTİ     Bu hafta yapılan düzenlemeler (değişiklik günlüğünden) ve nedenleri.
KREATİF        Kazananlar ve kaybedenler, rakamlarıyla ve bunun neye işaret ettiği.
SORUNLAR       Takip, reddedilen reklamlar, dağıtım sorunları.
SIRADAKİ       Planlanan testler ve bütçe kaydırmaları. Gereken onaylar.
```

Aylıkta ekle: kanala ve huni aşamasına göre sonuçlar, üç aylık eğilim, varsa artımsallık kanıtı, öğrenilenler ve gelecek ayın bütçesi ve karması için öneri.

Her rakamın atıf dayanağını belirt (hangi platform, hangi pencere). Modellenmiş ya da tahmini dönüşümleri öyle işaretle.

## Değişiklik günlüğü

| Tarih | Hesap / kampanya | Değişiklik | Neden | Beklenen etki | Sonuç |
|---|---|---|---|---|---|

Değişikliği yaptığın anda doldur.
