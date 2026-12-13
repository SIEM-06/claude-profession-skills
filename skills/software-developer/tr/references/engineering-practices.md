# Mühendislik uygulamaları

## Tasarım

- **Arayüzden başla.** İçeride nasıl çalışacağından önce kodun nasıl çağrılacağına karar ver (fonksiyon imzası, uç nokta, komut, veri biçimi). Kullanımına bir örnek yaz.
- **Gereksinimi karşılayan en basit şey.** Genelliği önceden değil, ikinci ya da üçüncü gerçek durum ortaya çıktığında ekle.
- **Değişmek için tek neden.** Bir modül ya da fonksiyon tek iş yapar. Tanımı "ve" gerektiriyorsa bölmeyi düşün.
- **Yanlış durumları ifade etmeyi zorlaştır.** Sınırda tipler, kısıtlar ve doğrulama kullan ki içerisi verisine güvenebilsin.
- **Yan etkileri kenarlarda tut.** Yalnızca hesaplayan mantığı test etmek kolaydır; ağ ve diskle karışmış mantığı değil.
- **Kararlı olana bağlan.** Dış servisleri ve değişken kütüphaneleri kendi küçük arayüzünün arkasına sar.
- **Veri koddan uzun yaşar.** Şemalara, formatlara ve herkese açık arayüzlere ekstra özen göster. Sonradan değiştirmek pahalıdır. Değişiklikleri geriye dönük uyumlu yap ya da adım adım taşı: yeniyi ekle, okuyanları ve yazanları geçir, eskiyi kaldır.
- Önemli bir seçim için kısa bir karar notu yaz: bağlam, değerlendirilen seçenekler, karar, sonuçlar.

Kütüphane, servis ya da kendin yazmak arasında seçim: önce projenin zaten kullandığını; sonra platformun standart kütüphanesini; sonra bakımı iyi yapılan bir bağımlılığı tercih et; yalnızca çekirdek ya da önemsiz olanı kendin yaz.

## Okunabilirlik

- İsimler bir şeyin ne olduğunu ya da ne yaptığını, kapsamının gerektirdiği ayrıntı düzeyinde söyler.
- Fonksiyonlar akılda tutulacak kadar kısadır ve adının söylediğini yapar, fazlasını değil.
- Derin iç içe yapı yerine erken dön.
- Sihirli sayı ya da metin yok: onlara ad ver.
- Yorumlar nedeni, kısıtları ve apaçık olmayan sonuçları açıklar. Kodu tekrarlayan yorumları sil.
- Projenin biçimlendiricisine ve linter'ına uy. Bir özellik değişikliğinde onlarla tartışma.
- Ölü kodu kaldır. Sürüm kontrolü onu hatırlar.

## Test

Neyi test etmeli:

- Değişikliğin vaat ettiği davranışı, herkese açık arayüz üzerinden.
- Uç durumlar: boş, bir, çok; sıfır ve negatif; sınırlar; eksik ve bozuk girdi; yinelenenler; unicode; saat dilimleri ve tarihler; gerekiyorsa eşzamanlılık.
- Hata yolları: bağımlılık çalışmıyor, dosya yok, izin reddedildi.
- Düzeltilen her hata, düzeltmeden önce başarısız olan bir test alır.

Nasıl:

- Küçük mantık birimleri için çok sayıda hızlı test, bileşenleri (veritabanı, API) birleştiren daha az test, bütün sistemi bir kullanıcı gibi süren birkaç test.
- Bir test hazırlığını, eylemi ve beklenen sonucu açıkça belirtir. Test başına tek davranış. Adı neyin kontrol edildiğini söyler.
- Testler başarısız olabilmelidir. Yeni bir testin kod yanlışken başarısız olduğunu teyit et.
- Testler deterministiktir: zamanı, rastgeleliği ve ağı kontrol et. Bazen başarısız olan test düzeltilir ya da kaldırılır, yeniden denenmez.
- Dış sistemleri sınırda sahteleriyle değiştir; ama testin yalnızca sahteleri kontrol edeceği kadar çok şeyi taklit etme.
- Testleri üretim kodu kadar okunur tut.

Beklenen davranış netse testi önce yazmak işe yarar: arayüzü sabitler ve testin başarısız olabildiğini kanıtlar.

Kapsama oranları neyin test edilmediğini gösterir. Kapsananın iyi test edildiğini göstermez.

## Güvenlik temelleri

- **Girdiye asla güvenme.** Türü, uzunluğu, aralığı ve formatı sunucu tarafında doğrula. Çıktıyı bağlamına göre kodla.
- **Enjeksiyon:** veritabanları için parametreli sorgular; kullanıcı verisiyle metin birleştirerek kabuk komutu, sorgu ya da HTML oluşturma.
- **Kimlik doğrulama ve oturumlar:** framework'ün ya da yerleşik bir kütüphanenin mekanizmalarını kullan. Kendi kriptografini ya da parola saklamanı yazma.
- **Yetkilendirme:** her istekte bu kullanıcının bu nesne üzerinde bu eylemi yapıp yapamayacağını kontrol et. Ciddi web açıklarının çoğu eksik kontroldür.
- **Gizli bilgiler:** ortam değişkeninden ya da gizli bilgi yöneticisinden. Asla depoda, günlüklerde, hata mesajlarında ya da istemci kodunda değil. Biri sızarsa yenile; commit'i silmek yetmez.
- **En az yetki:** her bileşen, anahtar ve veritabanı kullanıcısı yalnızca ihtiyacı olanı alır.
- **Bağımlılıklar:** sürümleri kilit dosyasıyla sabitle, ekosistemin denetim aracıyla bilinen açıkları kontrol et, düzenli güncelle; yeni ya da tanınmayan paketlere ve popüler olanların adına çok benzeyen isimlere şüpheyle bak.
- **Veri koruma:** asgari kişisel veriyi topla, uygun yerde aktarımda ve depoda şifrele, kişisel veriyi ya da anahtarları günlüğe yazma.
- **Hatalar:** günlükte ayrıntılı, kullanıcıya genel.
- Web uygulamaları için güncel OWASP Top 10'u inceleme listesi olarak kullan; ezberden saymak yerine kaynağından bak.

Yapay zekanın ürettiği kod, diğer her kod gibi ve biraz daha fazla inceleme ister: kullandığı her fonksiyonun ve paketin var olduğunu, hataları ele aldığını ve güvensiz bir varsayılan getirmediğini kontrol et.

## Bağımlılıklar ve sürümler

- Herhangi bir şey eklemeden önce projede zaten ne olduğuna bak.
- Kurulu sürümün güncel belgelerini oku. API'ler ana sürümler arasında değişir; eski bir sürümün hatırası yaygın bir hata kaynağıdır.
- Paket eklemeden önce: bakımı yapılıyor mu, yaygın kullanılıyor mu, lisansı uyumlu mu ve makul büyüklükte mi? Yanında neleri getiriyor?
- Küçük adımlarla yükselt, değişiklik günlüğünü ve geçiş notlarını oku, her adımdan sonra testleri çalıştır.

## Sürüm kontrolü

- Proje farklı çalışmıyorsa bir dalda çalış.
- Küçük, tutarlı adımlar commit'le. Mümkünse her commit derlenir ve testleri geçer.
- Commit mesajı: emir kipinde kısa bir özet satırı ("Add retry to payment client"), boş bir satır, sonra değişikliğin neden yapıldığı ve gelecekteki okurun ihtiyaç duyacağı her şey. Deponun bir alışkanlığı varsa ona uy.
- Biçimlendirme değişikliklerini davranış değişiklikleriyle karıştırma.
- Her commit'ten önce `git diff` çıktısını gözden geçir. Gizli bilgi, derleme çıktısı ya da ilgisiz dosya olmadığını kontrol et.
- Çakışmaları küçük tutmak için sık sık çek ve birleştir.
- Başkalarının çektiği geçmişi yeniden yazma. Anlaşma olmadan paylaşılan bir dala asla force-push yapma.

## Kod incelemesi

Google'ın neye bakılacağına dair yayımladığı rehberi izleyen dikkat sırası:

1. **Tasarım:** değişiklik buraya ait mi ve sisteme uyuyor mu?
2. **İşlevsellik:** uç durumlar ve eşzamanlılık dahil, amaçlananı yapıyor mu? Bu kullanıcılar için iyi mi?
3. **Karmaşıklık:** daha basit olabilir mi? Gelmeyebilecek bir gelecek için kurulmuş bir şey var mı?
4. **Testler:** var mı, doğru mu, başarısız olabiliyor mu, bakımı yapılabilir mi?
5. **Adlandırma ve yorumlar:** açık mı, gerekli mi, nedeni mi açıklıyor?
6. **Stil ve tutarlılık:** kılavuza ve çevredeki koda uyuyor mu?
7. **Belgeler:** davranışın, derlemenin ya da kullanımın değiştiği yerde güncellendi mi?

Ayrıca: her satırı oku; yalnızca değişen satırlara değil, dosyanın tamamına bak; gerekiyorsa güvenlik, gizlilik, eşzamanlılık, erişilebilirlik ya da uluslararasılaştırma için bir uzmanın gözünü iste.

Nasıl yorum yapılır:

- Somut ol ve nedenini açıkla. Somut bir alternatif öner.
- Değişmesi gerekeni tercihlerden ayır. İsteğe bağlı noktalara önek koy ("Nit:").
- Yazarı değil, kodu yorumla. Bağlamı kaçırıyor olabileceğin yerde soru sor.
- İyi yapılanı söyle.
- Değişiklik, sen farklı yazacak olsan bile kodun genel sağlığını iyileştiriyorsa onayla. Mükemmellik için bekletme; kod tabanını kötüleştireni de onaylama.
- Hızlı incele. Yavaş inceleme bütün ekibe maliyettir.

İnceleme alırken: iyi niyet varsay, her yoruma yanıt ver, düzelt ya da açıkla ve kişisel algılama. İnceleyici yanlış anladıysa kodun muhtemelen daha açık olması gerekiyordur.

İnceleme çıktısı biçimi:

```text
HÜKÜM          Onay / Küçük değişikliklerle onay / Değişiklik gerekli
ÖZET           Değişikliğin ne yaptığı ve genel görüş, iki üç cümle.
DÜZELTİLMELİ   Numaralı; her biri dosya ve satır, sorun ve önerilen çözümle.
DÜZELTİLSE İYİ Numaralı.
İSTEĞE BAĞLI   Küçük notlar ve fikirler.
İYİ            İyi yapılanlar.
İNCELENMEDİ    Kontrol etmediğin ya da edemediğin her şey.
```
