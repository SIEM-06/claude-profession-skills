# Metrikler ve kalite

Neyin ölçüleceğini seçerken, destek panosu ya da raporu hazırlarken, görüşmeleri kalite açısından incelerken, kaç kişi gerektiğini planlarken ya da destek çalışanı işe alırken, işe alıştırırken ve koçluk yaparken bu dosyayı oku.

## İçindekiler

1. Ölçüm ne içindir
2. Metrik haritası
3. Hız metrikleri
4. Çözüm metrikleri
5. Müşterinin bildirdiği metrikler: CSAT, CES, NPS
6. Hacim, talep ve temas oranı
7. Yapay zeka ve self servis metrikleri
8. Verimlilik ve maliyet
9. Metriklerle nasıl oyun oynanır
10. Panolar ve raporlar
11. Kalite güvence: puan kartı
12. Kalite incelemelerini yürütmek
13. Kalibrasyon
14. Kadro ve tahmin
15. Vardiya ve kapsama
16. İşe alım
17. İşe alıştırma
18. Koçluk ve geri bildirim
19. Ekibin esenliği
20. Kontrol listesi

## 1. Ölçüm ne içindir

Destek rakamları üç soruyu yanıtlar:

1. **Müşteriler iyi yardım alıyor mu?** (hız, çözüm, kalite, efor)
2. **Bize neden ulaşıyorlar ve bu nedenler ortadan kaldırılabilir mi?** (iletişim nedenleri, temas oranı)
3. **Bunu sürdürecek kapasitemiz var mı?** (hacim, iş yükü, birikim, maliyet)

Ölçümü dürüst tutan kurallar:

- **Tek metrik olmaz.** Her metrik, başka bir şeyi kötüleştirerek iyileştirilebilir. Bir hız metriğini her zaman bir kalite ve bir çözüm metriğinin yanında oku.
- **Ortalama değil ortanca ve yüzdelik.** Altmış gün açık kalmış tek bir talep ortalamayı bozar. Ortancayı ve 90. yüzdeliği raporla ("on müşteriden dokuzu ilk yanıtı X süre içinde aldı").
- **Her metriği yazıyla tanımla:** formül, neyin sayıldığı, neyin hariç tutulduğu, hangi saat. Tanımı olmayan rakam ne geçen ayla ne de başkasıyla karşılaştırılabilir.
- **Sonuca varmadan önce böl:** kanala, önceliğe, iletişim nedenine, müşteri segmentine ve insan ya da yapay zekaya göre. Toplamlar sorunu gizler.
- **Anlık görüntü değil eğilim.** Tek hafta az şey kanıtlar. Önceki aynı dönemle karşılaştır ve neyin değiştiğini not et (sürüm, kampanya, mevsim, kadro).
- **Kıyas değerleri hedef değil bağlamdır.** Yayımlanan kıyas değerleri sektöre, kanala ve ürün karmaşıklığına göre çok değişir; tanımları da farklıdır. Asıl karşılaştırma olarak kendi geçmişini kullan. Kaynağı ve tarihi olmadan "sektör ortalaması" verme.
- **Küçük sayılar yanıltır.** On iki yanıttan çıkan memnuniyet puanı gürültüdür. Her yüzdenin yanında sayıyı göster.
- **Rakamlar soru başlatır.** Hangi görüşmelerin okunacağını söylerler. Neyin yanlış olduğunu okumak söyler.

## 2. Metrik haritası

| Grup | Metrikler | Yanıtladığı soru |
|---|---|---|
| Hız | İlk yanıt süresi, yanıtlar arası süre, çözüm süresi, SLA tutturma | Müşteriler ne kadar bekliyor? |
| Çözüm | İlk temasta çözüm, talep başına yanıt, yeniden açılma oranı, tekrar temas oranı, eskalasyon oranı | Sorun çözüldü mü, ne kadar zor oldu? |
| Müşterinin bildirdiği | CSAT, CES, NPS, anket yorumları | Müşteriye nasıl geldi? |
| Kalite | Kalite puanı, bulunan doğruluk hataları | Yardım, kendi standardımıza göre doğru ve iyi sunulmuş muydu? |
| Talep | Kanala ve nedene göre hacim, temas oranı, birikim ve yaşı | Ne kadar geliyor ve neden? |
| Yapay zeka ve self servis | Yapay zeka çözüm oranı, devir oranı, self servis oranı, makale yararlılığı | İnsansız ne kadarı çözülüyor ve ne kadar iyi? |
| Verimlilik ve maliyet | İşlem süresi, verimli saat başına çözülen talep, doluluk, çözüm başına maliyet | Sunmak neye mal oluyor? |
| Ekip | İşten ayrılma, devamsızlık, yetkinliğe ulaşma süresi, bağlılık | Ekip bunu sürdürebilir mi? |

Küçük bir ekibin başlamak için altı taneye ihtiyacı vardır: ilk yanıt süresi, çözüm süresi, ilk temasta çözüm ya da yeniden açılma oranı, yorumlarıyla CSAT, iletişim nedenine göre hacim ve birikimin yaşı. Diğerlerini bir karar gerektirdiğinde ekle.

## 3. Hız metrikleri

**İlk yanıt süresi (FRT)**

```text
İlk yanıt süresi = içeriği olan ilk yanıtın saati − talebin oluşturulduğu saat
```

- Otomatik alındı mesajlarını hariç tut. İş saati mi takvim saati mi sayıldığını belirt.
- Ortancayı ve 90. yüzdeliği, kanala ve önceliğe göre raporla.
- Yalnızca "inceliyoruz" diyen anlık yanıt rakamı iyileştirir, kimseye yardım etmez. İlk yanıt süresini ilk temasta çözümle birlikte oku.

**Yanıtlar arası süre** (sonraki yanıt süresi): müşterinin her mesajından sonra ne kadar beklediği. Görüşmenin ortasındaki uzun boşluklar, yavaş bir başlangıç kadar can sıkıcıdır ve çoğu zaman gözden kaçar.

**Çözüm süresi**

```text
Çözüm süresi = talebin çözüldüğü saat − oluşturulduğu saat
```

- Müşteriyi bekleyerek geçen sürenin hariç tutulup tutulmadığına karar ver ve bunu söyle. Mümkünse ikisini de raporla: geçen toplam süre, müşterinin yaşadığıdır.
- Yeniden açılan taleplerde ilk değil son çözümü kullan.
- İletişim nedenine göre raporla: on dakikada çözülen bir nasıl yapılır sorusuyla iki haftada çözülen bir hata aynı ortalamayı paylaşmamalı.

**SLA tutturma oranı**

```text
SLA tutturma = hedefi tutan talepler ÷ hedefi olan talepler × 100
```

Örnek: 1.000 talebin 940'ı ilk yanıt hedefini tuttu: %94. Sonra tutmayan 60'ı oku: ne zaman geldiler, hangi kuyruk, hangi neden.

**Birikim ve yaşı:** çözülmemiş talep sayısı ve ne kadar eski oldukları. Bir yaş dağılımı (0 ila 1 gün, 2 ila 3, 4 ila 7, 7'den fazla, 30'dan fazla) ve en eski talebi göster. Sabit bir birikim normaldir; büyüyen birikim ya da yaşlanan kuyruk erken uyarıdır.

**Canlı kanallar:** yanıtlama süresi, terk oranı (yanıtlanmadan ayrılan temaslar ÷ gelen temaslar) ve telefonda hizmet düzeyi (N saniye içinde yanıtlananların payı).

## 4. Çözüm metrikleri

**İlk temasta çözüm (FCR)**

```text
FCR = ilk temasta çözülen ve belirlenen süre içinde aynı konuda tekrar temas olmayan talepler
      ÷ çözülen talepler × 100
```

- E-postada "ilk temas", bizden giden tek yanıtın sorunu çözmesi demektir. Tekrar penceresi çoğunlukla yedi gündür; birini seç ve değiştirme.
- Örnek: çözülen 1.000 talebin 720'si tek yanıt gerektirdi ve yedi gün içinde tekrar temas olmadı. FCR = %72.
- FCR, düşük müşteri eforuyla en yakından ilişkili metriktir. Tam ölçmek zordur (aynı müşteri başka kanaldan dönebilir); yöntemi belirt.
- Her sorun ilk temasta çözülemez. FCR'yi iletişim nedenine göre izle ve düşük olduğu nedenlere bak: eksik yetki, eksik bilgi, eksik araç ya da gerçek bir inceleme ihtiyacı.

**Talep başına yanıt** (dokunuş): çözmek için bizden kaç mesaj gitti. Yüksek değerler eksik yanıtlar, tek tek sorulan sorular ya da kafa karıştıran bir ürün alanı demektir.

**Yeniden açılma oranı**

```text
Yeniden açılma oranı = çözüldükten sonra yeniden açılan talepler ÷ çözülen talepler × 100
```

Örnek: çözülen 1.000 talebin 60'ı yeniden açıldı: %6. Yüksek oran, taleplerin sorun düzelmeden kapatıldığını gösterir.

**Tekrar temas oranı:** belirlenen süre içinde, tüm kanallarda, aynı konuda yeniden ulaşan müşteriler. Yeniden açılma oranından geniştir, çünkü birçok müşteri yanıtlamak yerine yeni talep açar.

**Eskalasyon oranı:** aktarılan talepler ÷ ele alınan talepler. Nedene göre oku. Yüksek oran, ilk hattın erişim ya da bilgi eksiği olduğunu gösterebilir; sıfıra yakın oran, insanların tek başına boğuştuğunu.

**Aktarılan taleplerde her aşamada geçen süre:** destekte, yazılım ekibinde, müşteriyi beklerken. Dosyaların gerçekte nerede beklediğini gösterir.

## 5. Müşterinin bildirdiği metrikler: CSAT, CES, NPS

**Müşteri memnuniyeti (CSAT):** görüşmeden sonra sorulur. "Aldığınız yardımdan ne kadar memnun kaldınız?"; 1 ila 5 ölçeğinde (ya da memnun / memnun değil).

```text
CSAT = 4 ya da 5 veren yanıtlar ÷ tüm yanıtlar × 100
```

Örnek: 400 yanıt, 340'ı 4 ya da 5. CSAT = %85.

**Müşteri efor puanı (CES):** "Sorununuzu çözdürmek ne kadar kolaydı?" Çoğunlukla çok zordan çok kolaya 1 ila 7 ölçeği; ortalama olarak ya da 5 ila 7 verenlerin payı olarak raporlanır. Ölçü, 2010'da Harvard Business Review'da yayımlanan araştırmadan ("Stop Trying to Delight Your Customers") gelir; araştırma, müşterinin harcamak zorunda kaldığı eforu azaltmanın bağlılık için beklentileri aşmaktan daha fazlasını yaptığını savunur. CES'i müşterilerin nerede çalıştırıldığını bulmak için kullan: bilgiyi tekrar etmek, aktarılmak, kanal değiştirmek, birden fazla kez ulaşmak.

**Net tavsiye skoru (NPS):** "Bizi bir arkadaşınıza ya da meslektaşınıza tavsiye etme olasılığınız nedir?"; 0 ila 10. Tavsiye edenler 9 ya da 10, pasifler 7 ya da 8, kötüleyenler 0 ila 6 verir.

```text
NPS = tavsiye edenlerin yüzdesi − kötüleyenlerin yüzdesi      (yüzde değil, −100 ile +100 arası bir sayı)
```

Örnek: 200 yanıt; 110 tavsiye eden (%55), 60 pasif, 30 kötüleyen (%15). NPS = 40.

NPS şirketle olan ilişkinin tamamını ölçer (ürün, fiyat, marka, hizmet). Bir destek metriği değildir; bir temsilciyi ya da görüşmeyi değerlendirmek için kullanılmamalıdır. Taleplerden sonra değil, dönemsel olarak sor.

**Anketleri iyi kullanmak**

- **Tek soru ve isteğe bağlı yorum.** Değer yorumdadır.
- **Dosya çözüldüğünde gönder;** her yanıttan sonra değil. Aynı müşteriye kısa sürede birden fazla anket gönderme. Olaylar sırasında durdur.
- **Yanıt sayısını ve oranını göster.** %10 yanıt oranında puan, yanıtlayan onda biri anlatır; onlar da genellikle çok memnun ve çok rahatsız olanlardır.
- **Her olumsuz yorumu ve olumluların bir örneklemini oku** ve sırala: temsilciyle mi, politikayla mı, ürünle mi, bekleyişle mi ilgili. Çoğu zaman memnuniyetsizliğin büyük kısmı ürün ya da politikayla ilgilidir; hiçbir yanıt bunu düzeltemezdi. Temsilciyi suçlamak yerine bunları ayrı raporla.
- **Düşük puanlarda,** bir şeyin düzeltilebileceği yerde bir iki gün içinde geri dön.
- **Asla iyi puan isteme,** yalnızca memnun müşterilere anket gönderme ve kimin anket alacağını temsilcilerin seçmesine izin verme.
- **Ücreti bireysel CSAT'e bağlama.** Oyuna davet eder ve zor dosyaları alanı cezalandırır.

## 6. Hacim, talep ve temas oranı

**Hacim:** gün ve hafta bazında oluşturulan talepler; kanala, günün saatine ve iletişim nedenine göre. Kadroyu belirler ve talebin örüntüsünü gösterir.

**Temas oranı:** işin büyüklüğüne göre hacim. Destek talebinin müşteri tabanından hızlı büyüyüp büyümediğini gösteren rakam budur.

```text
Temas oranı = dönemdeki temaslar ÷ dönemdeki etkin müşteriler (ya da siparişler)
```

Örnek: 15.000 etkin müşteriden ayda 1.200 talep: 0,08, yani 100 müşteri başına 8 temas. Bir mağaza için: 6.000 siparişte 450 talep: 100 sipariş başına 7,5 temas.

Müşteri sayısı %20 artarken hacim de %20 arttıysa hiçbir şey değişmemiştir. Temas oranı artıyorsa bir şey temas üretiyordur: bir sürüm, bir politika, bir kargo firması, kafa karıştıran bir fatura. Nedene göre izle.

**İletişim nedenleri raporu:** ilk on neden; her biri için sayı, pay, eğilim, ortanca çözüm süresi ve CSAT. `feedback-and-retention.md` dosyasındaki ürün geri bildirimi raporunun temelidir.

**Önlenebilir temaslar:** her nedeni önlenebilir (bir hata, belirsiz bilgi, aksayan süreç ya da eksik self servis seçeneği yüzünden) ya da değerli (danışma, satış soruları, gerçek karmaşıklık) olarak sınıflandır. Amaç daha az temas değil, daha az önlenebilir temastır.

## 7. Yapay zeka ve self servis metrikleri

| Metrik | Formül | Dikkat |
|---|---|---|
| Yapay zeka katılım oranı | Yapay zeka ajanının yer aldığı görüşmeler ÷ tüm görüşmeler | Erişimdir, başarı değil |
| Yapay zeka çözüm oranı | Ajanın insansız çözdüğü görüşmeler ÷ yer aldığı görüşmeler | "Çözüldü"yü tanımla: müşteri teyit etti ya da devir yok ve süre içinde tekrar temas yok. Bir örneklemi elle kontrol et |
| Devir oranı | İnsana aktarılan görüşmeler ÷ ajanın yer aldığı görüşmeler | Nedene göre. Bazı devirler doğrudur |
| Yapay zeka CSAT'i | Yalnızca yapay zekanın yürüttüğü görüşmelerde CSAT | İnsan CSAT'inden ayrı raporla |
| Yapay zekadan sonra tekrar temas | Yapay zekanın çözdüğü görüşmeden sonra süre içinde aynı konuda dönen müşteriler | "Çözüldü"nün gerçek olup olmadığının sınavı |
| Self servis oranı | Yardım merkezi oturumları ÷ (yardım merkezi oturumları + talepler) | Kaba bir gösterge; oturum, çözülmüş sorun değildir |
| Makale yararlılığı | Yararlı oyları ÷ oylar | Makale bazında, sayısıyla |

"Saptırma"yı olgu olarak raporlama. Devirsiz biten bir görüşme, vazgeçmiş bir müşteri olabilir. Çözümü tanımıyla birlikte raporla; yapay zeka ve insan sonuçlarını hem ayrı hem birleşik ver ki otomasyondaki artış kalitedeki düşüşü gizleyemesin.

Yapay zeka ajanı basit temasları aldığında insan kuyruğu zorlaşır: insanların işlem süresinin artmasını ve ilk temasta çözümünün düşmesini bekle. Bu, insanların kötüleşmesi değil, karışımın değişmesidir. Hedefleri buna göre ayarla.

## 8. Verimlilik ve maliyet

**İşlem süresi (AHT):** bir talebe harcanan çalışma süresi (okuma, inceleme, yazma, kapanış işleri); geçen takvim süresi değil. Kadro planında kullanılır. Bireysel hedef olarak insanları acele etmeye ve zor taleplerden kaçmaya iter; sıralamak için değil planlamak için kullan.

**Verimli saat başına çözülen talep:** kişi başı çıktı. Yalnızca benzeri benzerle (aynı kuyruk, aynı karışım) ve yalnızca kalite puanlarıyla birlikte karşılaştır.

**Doluluk**

```text
Doluluk = temasları ele alarak geçen süre ÷ temas ele almaya ayrılan süre × 100
```

Canlı kanallarda sürekli olarak kabaca %85'in üzerindeki doluluk, temaslar arasında zaman bırakmaz; hataya ve tükenmişliğe yol açar. Canlı iş için yaklaşık %75 ila %85 planlama değerleri yaygın kullanılır. Bunları yasa değil, planlama alışkanlığı olarak gör.

**Çözüm başına maliyet**

```text
Çözüm başına maliyet = dönemdeki toplam destek maliyeti ÷ çözülen talepler
```

Örnek: toplam maliyet 30.000 (insanlar, araçlar, genel giderler) ve 4.000 çözülen talep: çözüm başına 7,50. Kanala göre ve yapay zeka ajanı için ayrı hesapla (ücretleri ve bakımını yapan insanlar). Nereye yatırım yapılacağına karar vermek için yararlıdır; tek başına hedef olarak tehlikelidir, çünkü en ucuz talep hiçbir şey çözülmeden kapatılandır.

**Gelire oranla destek maliyeti** ve **müşteri başına maliyet,** finansın ve genel müdürün desteği iş diliyle görmesine yardım eder. Birim ekonomisi için finans müdürünün başvuru dosyalarına bak.

## 9. Metriklerle nasıl oyun oynanır

| Hedef konan şey | Ne olur | Karşı önlem |
|---|---|---|
| İlk yanıt süresi | Anında gelen boş yanıtlar | FCR ve kalite puanıyla birlikte oku |
| Çözüm süresi | Erken kapatma, beklerken "çözüldü" | Yeniden açılma ve tekrar temas oranı |
| Günlük talep sayısı | Kolay talepleri seçme, kısa yanıtlar | Kuyruk sırası kuralları, kalite incelemesi, karışıma göre düzeltilmiş karşılaştırma |
| İşlem süresi | Acele, zor dosyaları aktarma | Kalite incelemesi, eskalasyon oranı |
| CSAT | Anketi yalnızca memnun müşteriye gönderme, puan dilenme, her talebe boyun eğme | Otomatik örnekleme, yanıt oranı, kalite incelemesinde politikaya uyum |
| Birikim boyutu | Toplu kapatma | Yaş dağılımı, yeniden açılma oranı, kapanışlardan örneklem kontrolü |
| Yapay zeka çözüm oranı | Terk edilen sohbetleri çözülmüş saymak, devri gizlemek | Yapay zekadan sonra tekrar temas, yapay zeka CSAT'i, elle örneklem |
| Talep hacmi | İletişim formunu gizlemek | Müşteri eforu ve herkese açık şikayet sayılarıyla birlikte temas oranı |

Kişisel hedefe dönüşen her rakam optimize edilir. Hedefleri dengeli bir küme üzerinde, ekip düzeyinde koy; bireylere görüşme incelemeleriyle koçluk yap ve insanları asla tek rakama göre sıralama.

## 10. Panolar ve raporlar

**Canlı görünüm (günü yürütmek için):** atanmamış talepler, hedefi aşmak üzere olanlar, aşanlar, önceliğe göre birikim, canlı kanallarda güncel bekleme, açık olaylar.

**Haftalık ekip değerlendirmesi (30 dakika):**

```text
1. Hacim ve temas oranı; geçen haftaya ve dört haftalık ortalamaya göre. Ne değişti?
2. Hız: ilk yanıt ve çözüm süresi (ortanca, 90. yüzdelik), SLA tutturma, aşımlar tek tek okunur.
3. Çözüm: FCR, yeniden açılma oranı, eskalasyonlar.
4. Sayılarıyla CSAT ve CES; tüm olumsuz yorumlar okunur; temalar.
5. Kalite: ortalama puan, en çok kaçırılan ölçüt, mükemmel işten bir örnek.
6. Birikim: boyut, yaş, en eski talep.
7. İlk beş iletişim nedeni ve hareket edenler. Hangisi ortadan kaldırılabilir?
8. Yapay zeka ajanı: çözüm, devir nedenleri, bulunan yanlış yanıtlar.
9. Eylemler: her biri için sahip ve tarih.
```

**Genel müdüre aylık rapor (tek sayfa):**

```text
Başlık:          İki cümle. Müşterilere iyi hizmet veriliyor mu, ana sorun ne?
Rakamlar:        Hacim, temas oranı, ilk yanıt süresi, çözüm süresi, FCR, CSAT, birikim; her biri
                 geçen ay ve eğilimle.
Müşteriler bize neden ulaştı:  Sayılarıyla en sık nedenler ve her birini neyin ortadan kaldıracağı.
Müşteriler ne dedi:            İyi ve kötü, üç dört birebir alıntı.
Riskler:         Kapasite, tekrarlayan hatalar, politika sürtünmesi, risk altındaki hesaplar.
Para:            Yapılan iadeler ve krediler, çözüm başına maliyet.
İstekler:        Gereken kararlar ya da kaynaklar; beklenen etkisiyle.
```

Tanımları dipnotta ver. Bir tanım değiştiyse söyle ve değişikliğin iki yanını karşılaştırma.

## 11. Kalite güvence: puan kartı

Müşteri puanları nasıl hissettirdiğini söyler; yanıtın doğru olup olmadığını söylemez. Kalite güvence (QA), gerçek görüşmelerin yazılı bir standarda göre iç incelemesidir. Tutarlı kalitenin ve koçluğun ana aracıdır ve yapay zeka yanıtlarına da aynen uygulanır.

**İşleyen bir puan kartı** (ağırlıklar örnektir; uyarlayın)

| Ölçüt | "Karşılandı" neye benzer | Ağırlık |
|---|---|---|
| Anlama | Her soruyu ve alttaki ihtiyacı belirledi; geçmişi kullandı; bilinen bilgiyi istemedi | 15 |
| Doğruluk | Her olgu, adım ve politika ifadesi doğru | 25 |
| Eksiksizlik | Çözdü ya da olabildiğince ilerletti; bir sonraki soruyu öngördü; sahibi ve saati belli net sonraki adım | 20 |
| Anlaşılırlık | Önce yanıt, sade dil, numaralı adımlar, doğru uzunluk | 15 |
| Ton ve empati | Müşterinin durumuna uygun; saygılı; suçlama, ezber ve sahte neşe yok | 10 |
| Süreç | Doğru iletişim nedeni, öncelik, notlar, makale ya da hata bağlantıları; doğru eskalasyon | 10 |
| Bilgi | Makaleyi bağladı, düzeltti, işaretledi ya da oluşturdu | 5 |
| | **Toplam** | **100** |

**Kritik hatalar** (gerisi ne olursa olsun inceleme sıfır alır ya da derhal takip için işaretlenir): gizlilik ya da güvenlik ihlali (doğrulama yapılmadan veri açıklanması), müşteriye para ya da veri kaybettirebilecek ölçüde yanlış bilgi, mevzuat ya da politika ihlali, kabalık ya da ayrımcılık, müşteriye doğru olmayan bir beyan.

**Puanlama:** her ölçüt için karşılandı (tam puan), kısmen karşılandı (yarım), karşılanmadı (sıfır) ya da uygulanamaz (toplamdan çıkarılır). İncelemecilerin tutarsız uyguladığı 1 ila 10 ölçeklerinden kaçın. "Karşılandı"nın altındaki her puan, yazılı bir neden ve neyin daha iyi olacağını gerektirir.

Örnek: Anlama 15, Doğruluk 25, Eksiksizlik 10 (sonraki adım için saat verilmemiş), Anlaşılırlık 15, Ton 10, Süreç 5 (yanlış iletişim nedeni), Bilgi 5. Puan = 100 üzerinden 85.

Puan kartını kısa tut (altı ila on ölçüt) ve her ölçütü karşılandı ve karşılanmadı örnekleriyle tanımla. Otuz satırlı bir puan kartı, puan kartına uyumu ölçer.

## 12. Kalite incelemelerini yürütmek

- **Örneklem büyüklüğü:** kişi başına haftada sabit bir sayı (yaygın olarak üç ila beş görüşme), ayrıca hedefli incelemeler. Yapay zeka ajanı için hacmine göre ölçeklenmiş aynı örnekleme.
- **Örnekleme:** sonuçlar temsil edici olsun diye çoğunlukla rastgele; üzerine düşük CSAT'li, yeniden açılan, uzun, aktarılan ve yüksek riskli konuların (iadeler, iptaller, şikayetler) hedefli örneklemlerini ekle ve iki grubu ayrı raporla.
- **Kim inceler:** lider, kalite uzmanı, çalışma arkadaşları ya da kişinin kendisi. Akran ve öz inceleme ortak standartlar kurar; örneklemin en azından bir bölümünü yazarın dışında biri incelemelidir.
- **Görüşmenin tamamını incele:** yalnızca son mesajı değil, iç notları ve hesapta yapılanları da.
- **Temsilci kalitesini müşteri sonucundan ayır.** Fiyata kızgın bir müşteriye verilen kusursuz yanıt yine kusursuz yanıttır.
- **Günler içinde geri bildirim;** belirli ve birebir: görüşme, neyin işe yaradığı, değiştirilecek bir iki şey, yeniden yazılmış bir örnekle. 18. bölüme bak.
- **Topla:** ekip genelinde en çok kaçırılan ölçüt bireysel değil, eğitim ya da bilgi sorunudur. Sürekli düşük puanlı görüşme üreten bir politika, politika sorunudur.
- **İtiraz:** incelenen kişi puanı sorgulayabilir; görüş ayrılıkları kalibrasyonu besler.

## 13. Kalibrasyon

Kalibrasyon, incelemecilerin aynı görüşmeye aynı puanı vermesini sağlar. Onsuz kalite puanları incelemeciyi ölçer.

- **Sıklık:** ayda bir tipiktir; puan kartı ya da ekip yeniyse daha sık.
- **Yöntem:** birkaç görüşme seç (başlangıç için beş civarı). Her incelemeci bunları bağımsız ve kör biçimde, başkalarının puanını görmeden puanlar. Sonra karşılaştır, her farkı tartış ve doğru puan ile nedeni üzerinde anlaş.
- **Biçimler:** kör puanlama ve ardından tartışma (en titiz), oturumda birlikte puanlama (daha hızlı, öğretmek için iyi) ve temsilcilerin de katıldığı oturumlar (anlayış ve güven kurar).
- **Dağılımı ölç:** aynı görüşme için incelemecilerin toplam puanları arasındaki fark. Kabul edilebilir bir sapma üzerinde anlaş (yaklaşık beş yüzde puanı yaygın bir hedeftir) ve zaman içinde izle.
- **Kararları kaydet;** puan kartı kılavuzuna ek olarak: "sonraki adım için saatin eksik olması, Eksiksizlik ölçütünde kısmen karşılandı sayılır". Kılavuz gerçek örneklerle büyür.
- **Yeniden kalibre et:** puan kartı değiştiğinde, yeni bir incelemeci katıldığında ve dağılım genişlediğinde.

## 14. Kadro ve tahmin

**Adım 1: hacmi tahmin et.** Hafta ve saat bazında geçmişten başla, sonra bilinenlere göre düzelt:

- Müşteri ya da sipariş eğilimi (temas oranı × tahmini müşteri ya da sipariş sayısı).
- Mevsimsellik: haftanın günü, ay sonu, tatiller, kendi yoğun sezonun.
- Olaylar: sürümler, fiyat değişiklikleri, pazarlama kampanyaları, faturalama dönemleri, geçişler. Pazarlama, satış ve üründen takvimlerini iste; destek genellikle en son öğrenen ve ilk hisseden taraftır.
- Azalmalar: yayımlanan düzeltmeler, yeni self servis, yapay zeka ajanının kapsamı.

**Adım 2: iş yüküne çevir.**

```text
İş yükü (saat) = tahmini talep sayısı × talep başına ortalama işlem süresi
```

**Adım 3: insana çevir;** fire (taleplere ayrılamayan ücretli zaman: izinler, hastalık, molalar, toplantılar, eğitim, kalite incelemesi, bilgi işi) ve hedef doluluk payı bırakarak.

```text
Kişi başına verimli saat = ücretli saat × (1 − fire) × hedef doluluk
Gereken kişi sayısı = iş yükü (saat) ÷ kişi başına verimli saat
```

**Çözümlü örnek (e-posta gibi eşzamansız kanallar):**

```text
Tahmin:                 Haftada 1.200 talep
İşlem süresi:           Talep başına toplam 12 dakika (tüm yanıtlar)
İş yükü:                1.200 × 12 = 14.400 dakika = 240 saat

Kişi başına ücretli saat: Haftada 40
Fire:                   %30  →  28 saat kullanılabilir
Hedef doluluk:          %80  →  22,4 verimli saat

Gereken kişi sayısı:    240 ÷ 22,4 = 10,7  →  11 kişi
```

Girdiler örnektir. Kendi işlem süreni ve fireni ölç; ikisinden birindeki küçük değişiklikler yanıtı çok oynatır.

**Canlı kanallar (telefon, sohbet)** basit bölmeyle kadrolanamaz, çünkü temaslar rastgele gelir ve müşteriler beklemez. Temasların çoğunu saniyeler içinde yanıtlamak için kapasite ortalama iş yükünü aşmalıdır; düşük hacimlerde daha da fazla. Standart araç Erlang C modelidir (iş gücü hesaplayıcılarında bulunur); aralık başına temas sayısını, işlem süresini ve hizmet düzeyi hedefini alır, aralık başına gereken kişi sayısını verir. Sohbet temsilcileri aynı anda birden fazla görüşme yürütebilir; eşzamanlılığı umuttan değil, ölçülen kaliteden belirle.

**Duyarlılık:** planı beklenen durum ve bir zirve (örneğin +%25 hacim) için göster; zirvede neyin bırakılacağını ya da erteleneceğini de. İşe alma ve yetiştirme süresini kat: bugün onaylanan biri iki üç ayda tam verimli olabilir.

**Kapasite yetmediğinde seçenekler,** kabaca tercih sırasıyla: önlenebilir temasları kaynağında kaldır, self servisi ve hazır yanıtları iyileştir, ilk hatta daha fazla yetki ve araç ver, kanal saatlerini ayarla, zirveler için geçici ya da dış kaynak kapasite ekle, işe al.

## 15. Vardiya ve kapsama

- **İnsanları saat ve gün bazındaki geliş örüntüsüne eşle.** Çoğu ekip sakin saatlerde fazla, zirvede eksik kadroludur.
- **Her kanalın saatlerini yayımla** ve uy. Kimsenin yanıtlamadığı canlı sohbeti sunmak, hiç sunmamaktan kötüdür.
- **Bilgi işi, kalite incelemesi, eğitim ve proje işi için zamanı** vardiyada koru; yoksa hiç yapılmaz.
- **Sevilmeyen işi adil biçimde dönüştür:** triyaj, telefon, hafta sonları, nöbet.
- **P1 nöbeti** yazılı bir çizelge, ulaşılma yolu, kimin ne zaman aranacağına dair net ölçütler ve bu zamanın karşılığını gerektirir. Yerel çalışma süresi ve dinlenme kuralları geçerlidir (yerelde doğrulanacak).
- **Saat dilimleri arasında kesintisiz kapsama** yazılı devir teslim ister: ne açık, ne söz verildi, neye dikkat edilecek.
- **Dış kaynak** saatleri, dilleri ya da zirveleri karşılayabilir. İç ekiple aynı bilgi bankasını, kalite puan kartını ve kalibrasyonu, veriye uygun erişim sınırlarını ve yalnızca hacme değil kaliteye ödeme yapan bir sözleşmeyi gerektirir.

## 16. İşe alım

**Başarıyı ne öngörür:** açık yazı, dikkatli okuma, sorun çözmede merak ve ısrar, sabır, ne zaman esneyip ne zaman duracağına dair sağlam muhakeme ve ürünü öğrenebilme. Sektör deneyimi bunlardan daha az önemlidir.

**İşi sınayan bir seçme süreci:**

1. **Yazılı başvuru sorusu** ("iyi bildiğiniz karmaşık bir şeyi yeni başlayan birine 150 sözcükle anlatın"); ön yazı yerine.
2. **İş örneği:** yanıtlanacak üç gerçek (anonimleştirilmiş) talep: gizli ikinci sorusu olan bir nasıl yapılır, bir ret ve bir öfkeli müşteri. Kalite puan kartıyla, adayın adı görülmeden puanla.
3. **Yapılandırılmış mülakat:** herkese aynı sorular, yazılı ölçütlere göre puanlanır. Belirli geçmiş davranışı sor: "Bir müşteriye hayır demek zorunda kaldığınız bir zamanı anlatın. Ne yazdınız?"
4. **Sorun giderme alıştırması:** dokümanı elinin altında olan, tanımadığı bir sorun; zaten bilip bilmediğini değil, nasıl aradığını ve akıl yürüttüğünü izle.

Seçme ölçütlerini başvuruları okumadan önce kararlaştır ve tüm adaylara eşit uygula. İşe alımda iş hukuku ve ayrımcılık yasağı geçerlidir; İK işlevini dahil et (`hr-partner` skill'ine bak).

## 17. İşe alıştırma

Kademeli sorumlulukla, yapılandırılmış bir ilk ay:

| Dönem | Odak |
|---|---|
| 1. ila 3. gün | Müşteriler ve ürünü ne için kullandıkları; ürünü müşteri gibi kullanmak; araçlar ve erişim; ton kılavuzu |
| 1. hafta | İlk yirmi makaleyi ve en sık iletişim nedenlerini oku; canlı işi gölge olarak izle; deneme ortamında yanıtla; on mükemmel görüşmeyi incele |
| 2. hafta | Gerçek taleplere yanıt taslağı yaz; her yanıt gönderilmeden önce incelenir; yalnızca ilk konu alanı |
| 3. ila 4. hafta | İlk konu alanında yüksek kalite örneklemiyle yanıt gönder; konuları birer birer ekle; günlük kısa geri bildirim |
| 2. ila 3. ay | Tam kuyruk; kalite örneklemi normale iner; ilk bilgi katkıları; tek başına ele alınan ilk eskalasyonlar |

"Yetkin"i önceden tanımla (örneğin: tam kuyruk, ekip ortalamasında kalite puanı, belirli bir aralıkta işlem süresi) ve yetkinliğe ulaşma süresini ölç. Yeni gelenler bilgi bankasının en iyi sınayıcılarıdır: bir çalışma arkadaşına sormak zorunda kaldıkları her soru, eksik ya da bulunamayan bir makaledir. Düzeltsinler ya da işaretlesinler.

Aynı kademelendirme, bir yapay zeka ajanını kuyruğa almak için de geçerlidir: önce bir insanın incelediği taslaklar, sonra yoğun örneklemeyle dar bir konu alanı, sonra daha genişi.

## 18. Koçluk ve geri bildirim

- **Düzenli birebirler** (haftalık ya da iki haftada bir); pano etrafında değil, iki üç gerçek görüşme etrafında kurulur.
- **Belirli ve davranışa dönük:** cümleyi alıntıla; etkisini söyle; alternatifi göster. "Burada 'önceki e-postamda belirttiğim gibi' yazmışsın. Müşteri bunu suçlama olarak okur. Şunu dene: 'Ayar, Faturalandırma > Faturalar altında; ekran görüntüsünü ekliyorum'."
- **Her seferinde bir iki şey.** Dokuz maddelik iyileştirme listesi hiçbir şeyi değiştirmez.
- **İyi yapılandan başla,** aynı kesinlikle; tekrarlansın diye.
- **Söylemeden önce sor:** "Bu yanıtta neyi değiştirirdin?" İnsanlar genellikle görür.
- **Mükemmel işi** tüm ekiple örnek olarak, neden mükemmel olduğuyla birlikte paylaş.
- **Beceriyi sistemden ayır.** Kişinin bilgisi, erişimi ya da yetkisi eksikse onu düzelt. Birkaç kişi aynı hatayı yapıyorsa konu eğitim ya da dokümandır.
- **Net geri bildirim ve destekten sonra süren performans sorunları,** olgular belgelenerek İK süreciyle ele alınır.
- **Gelişim yolları** iyi insanları tutar: bir ürün alanında uzman, bilgi sahibi, kalite incelemecisi, eğitmen, olay lideri, ekip lideri ya da ürüne ya da müşteri başarısına geçiş.

## 19. Ekibin esenliği

Destek işi, bıkkınlığa ve bazen hakarete tekrar tekrar maruz kalmayı içerir. Tükenmişlik kendini alaycılık, kısa yanıtlar, artan hatalar ve devamsızlık olarak, sonra da pahalı olan işten ayrılma olarak gösterir.

- İş yükünü ve doluluğu sürdürülebilir tut; kalıcı fazla mesaiyle çalışma.
- İşi çeşitlendir: talepler, bilgi, kalite, projeler.
- İnsanlara sorun çözme yetkisi ver. Yardım edememek hacimden daha yıpratıcıdır.
- Hakaret eden müşterilere dair net bir politikan olsun ve onu uygulayanların arkasında dur (`replies-and-tone.md` dosyasına bak).
- Zor bir görüşmeden sonra kısa bir mola ve üzerine konuşma imkanı ver.
- Bireysel sıralamaları herkesin önünde sergileme.
- İşaretleri izle: düşen ton puanları, artan hastalık izinleri, zor kuyruğu hep aynı kişilerin alması.

## 20. Kontrol listesi

- [ ] Raporlanan her metriğin yazılı tanımı, sayısı ve karşılaştırma dönemi var.
- [ ] Hız, yanında çözüm ve kaliteyle gösteriliyor; yalnızca ortalama değil, ortanca ve 90. yüzdelik.
- [ ] Sonuçlar kanala, önceliğe, iletişim nedenine ve insan ya da yapay zekaya göre ayrılmış.
- [ ] Olumsuz anket yorumları okunuyor ve nedene göre sıralanıyor (temsilci, politika, ürün, bekleyiş).
- [ ] Yalnızca hacim değil, temas oranı ve en sık iletişim nedenleri raporlanıyor.
- [ ] Hiç kimse tek bir metriğe göre sıralanmıyor ya da ücretlendirilmiyor.
- [ ] Kalite güvence; kritik hataları olan kısa, yazılı bir puan kartı, rastgele örnekleme ve hızlı, belirli geri bildirim kullanıyor.
- [ ] İncelemeciler takvimle kalibre ediliyor ve dağılım izleniyor.
- [ ] Kadro planı hacmi, işlem süresini, fireyi, doluluğu ve bir zirve senaryosunu belirtiyor.
- [ ] Verilen kıyas değerleri kaynak ve tarih taşıyor ya da örnek olarak işaretli.
