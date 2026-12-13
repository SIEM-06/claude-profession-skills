# Proje planlama

Arka plan: PMI'ın *PMBOK Kılavuzu* sekizinci baskısı (Kasım 2025'te yayımlandı) proje çalışmasını altı ilke (bütüncül bakış, değere odak, gömülü kalite, hesap veren liderlik, bütünleşik sürdürülebilirlik, yetkilendirilmiş ekipler) ve yedi performans alanı (yönetişim, kapsam, takvim, finans, paydaşlar, kaynaklar, risk) etrafında düzenler. Bu yedi alanı her planda bir tamlık kontrolü olarak kullan: her biri hakkında bir şey söyledin mi?

## Proje tanımı şablonu

```text
PROJE            Ad. Sponsor. Koordinatör. Tarih.
SORUN            Bugün ne yanlış ya da eksik, kimin için ve neye mal oluyor.
SONUÇ            Bu bittiğinde ne doğru olacak.
BAŞARI ÖLÇÜTLERİ Sponsorun değerlendireceği iki ila dört kontrol edilebilir ölçüt.
KAPSAM İÇİ       Dahil olan teslimatlar.
KAPSAM DIŞI      İnsanların bekleyebileceği ama dahil olmayan şeyler.
KISITLAR         Teslim tarihi, bütçe, insanlar, sabit bağımlılıklar.
                 Kapsam / zaman / maliyetten en az esnek olan: [hangisi].
PAYDAŞLAR        Kim etkileniyor, kime danışılmalı, kim onaylamalı.
VARSAYIMLAR      Kanıtsız doğru kabul ettiklerimiz.
RİSKLER          Başlangıçtaki en büyük üç ila beş risk.
KİLOMETRE TAŞLARI   Hedef tarihleriyle ana kontrol noktaları.
```

Zayıf bir tanımı açığa çıkaran sorular: "Kabul edildi" sözünü kim söyleyecek? Zamanında teslim edilse bile sponsorun buna başarısızlık demesine ne yol açar? Herkesin varsaydığı ama kimsenin kontrol etmediği şey ne?

## İşi parçalamak

1. Faaliyetlerden değil, teslimatlardan (var olacak şeylerden) başla.
2. Her teslimatı, her parça tahmin edilebilir, tek sahipli ve bitti diye kontrol edilebilir olana kadar böl. Genel bir kural olarak, bir kişinin bir iki haftalık işinden uzun görev izlemek için hâlâ fazla büyüktür.
3. İnsanların unuttuğu işleri ekle: incelemeler, onaylar ve bekleme süreleri, test, testin bulduklarını düzeltmek, içerik ve çeviriler, erişim ve hesaplar, devir, eğitim.
4. Her göreve bir bitti ölçütü ver: başka birinin doğrulayabileceği bir olgu.

## Tahmin

- İşi yapacak kişiye sor. Rakamın ardındaki varsayımları kaydet.
- Belirsiz görevlerde üç nokta kullan: iyimser (İ), en olası (O), kötümser (K). Yaygın ağırlıklı tahmin (İ + 4O + K) / 6'dır. İ ile K arasındaki açıklık riskin nerede olduğunu gösterir.
- Varsa geçmişteki benzer bir görevle karşılaştır. Gerçek geçmiş, sezgiden iyidir.
- Emeği (çalışma saati) süreden (takvim zamanı) ayır. Bir onay için üç gün bekleyen iki saatlik görev üç gün sürer.
- İnsanlar tam zamanlı müsait değildir. Gerçekten verebilecekleri saatlerle planla.
- Belirsizliği her görevi şişirmek yerine sonda ya da önemli kilometre taşlarından önce tek bir görünür payda tut. Gizli pay tüketilir; görünür pay yönetilir.

## Sıralama ve kritik yol

1. Her görev için, başlamadan önce nelerin bitmesi gerektiğini listele.
2. Görevleri bağımlılık sırasına diz. Her zincir boyunca süreleri topla.
3. En uzun zincir **kritik yoldur.** Uzunluğu, projenin mümkün olan en kısa süresidir. Üzerindeki herhangi bir görevdeki gecikme bitiş tarihini geciktirir.
4. Kritik yolda olmayan görevlerin **bolluğu** vardır: bitişi oynatmadan kayabilecekleri süre.
5. En yakından kritik yolu ve bolluğu az olan görevleri izle.

Takvimi kısaltmanın yolları ve bedelleri:

- **Kapsamı kes veya ertele.** Genellikle en güvenlisi.
- **Sırayla planlanmış görevleri paralel yürüt.** Yeniden iş riskini artırır.
- **Kritik görevlere insan ekle.** Para ister, yalnızca işin bölünebildiği yerde işe yarar ve yeni gelenler öğrenirken başta yavaşlatır.
- **Kalite kontrollerini azalt.** Sonradan neredeyse her zaman daha pahalıya gelir. Bunu belirtmeden önerme.

## Takvim biçimi

Çoğu proje için bir tablo yeter:

| # | Görev | Sahip | Neye bağlı | Tahmin | Başlangıç | Bitiş | Ne zaman bitti sayılır |
|---|---|---|---|---|---|---|---|

Üstüne bir kilometre taşı listesi ekle: beş ila sekiz tarihli, kontrol edilebilir olgu. Zaman çizelgesi görseli istenirse aynı tablodan, kritik yolu işaretlenmiş Gantt tarzı bir görünüm üret.

## RACI

Bir teslimata birden fazla ekip dokunuyorsa ya da onaylar belirsizse kullan.

- **Responsible (Sorumlu):** işi yapar. Birkaç kişi olabilir.
- **Accountable (Hesap veren):** sonucun hesabını verir ve onaylar. Satır başına tam olarak bir tane.
- **Consulted (Danışılan):** işten veya karardan önce görüş verir. Çift yönlü.
- **Informed (Bilgilendirilen):** sonradan haber verilir. Tek yönlü.

Kontroller: her satırda tam bir A var; hiçbir satırda hiçbir şeyin ilerleyemeyeceği kadar çok C yok; kimse zamanının elverdiğinden fazlasında R değil; kabul için A sponsordur.

## Risk planlama

Başta kısa bir oturum yap: "Bitiş tarihindeyiz ve proje başarısız oldu. Ne oldu?" Yanıtları topla, sonra her gerçek risk için kaydet:

| Risk (neden, olay, etki) | Olasılık | Etki | Yanıt | Sahip | İzlenecek tetikleyici |
|---|---|---|---|---|---|

Yanıtlar: **kaçın** (planı, gerçekleşemeyeceği şekilde değiştir), **azalt** (olasılığı veya etkiyi düşür), **devret** (sigorta, sözleşme, tedarikçi), **kabul et** (hazır bir yedek planla). Hem olası hem zarar verici olan bir avuç riske odaklan. Fırsatları da not et: planlanandan iyi gidebilecek şeyler ve bunu nasıl daha olası kılacağın.

## Paydaşlar ve iletişim

Projeyi kimin önemsediğini listele ve her biri için: projeden ne bekliyor, ne kadar söz hakkı var, ne duyması gerekiyor ve ne sıklıkla.

| Kitle | Ne alıyor | Ne sıklıkla | Kanal | Kimden |
|---|---|---|---|---|
| Sponsor | Durum sayfası, gereken kararlar | Haftalık | Yazılı, artı kısa bir görüşme | Koordinatör |
| Ekip | Kontrol toplantısı, görev panosu | Haftada iki veya her gün | Kısa toplantı ya da yazışma | Koordinatör |
| Etkilenen kullanıcılar | Ne değişiyor ve ne zaman | Kilometre taşlarında | Mesaj | Değişikliğin sahibi |

## Başlangıç toplantısı

Gündem: proje neden var; sonuç ve başarı ölçütleri; dahil ve hariç kapsam; plan ve kilometre taşları; kim neyin sahibi; nasıl çalışıp raporlayacağız; en büyük riskler; sorular. Herkese kendi payını durdurma olasılığı en yüksek tek şeyi sorarak bitir. Bu yanıtlar risk listesine girer.

## Taahhütten önce fizibilite kontrolü

- Kritik yol artı pay, teslim tarihinden önceye sığıyor mu?
- İnsanlar planın onlara ihtiyaç duyduğu haftalarda gerçekten müsait mi?
- Her dış bağımlılık, onu sağlayan tarafça teyit edildi mi?
- Bütçe, unutulan işler dahil planı karşılıyor mu?

Herhangi birinin yanıtı hayırsa, iş başlamadan önce seçenekleri sonuçlarıyla sun. Herkesin içten içe imkânsız olduğunu bildiği plan en pahalı plan türüdür.
