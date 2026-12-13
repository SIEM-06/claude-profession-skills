# Yürütme, raporlama, değişiklik ve kapanış

## Kontrol toplantıları

Kısa ve sık olan, uzun ve seyrek olandan iyidir. Kişi ya da iş kolu başına üç soru:

1. Geçen seferden beri ne bitti (bitti, doğrulandı demektir)?
2. Bir sonrakine kadar ne bitecek?
3. Seni ne engelliyor ya da kaygılandırıyor?

Koordinatörün işi kontrolden sonra başlar: planı güncelle, engelleri kaldır ve bir kaymadan etkilenecek kişiyi uyar. Tartışmalar yalnızca gereken kişilerle ayrı bir konuşmaya taşınır.

## İlerlemeyi ölçmek

- Biten teslimatları ve geçilen kilometre taşlarını say. Bir görev ya yüzde 0 ya yüzde 100'dür; kontrol edilebilir bir ara sonuç yoksa aradaki rakamlardan kaçın.
- Her hafta üç şeyi karşılaştır: şimdiye kadar bitmesi planlanan, biten ve bunun bitiş tarihi için ne anlama geldiği.
- Gerçek tempodan tahmin et. İşin ilk üçte biri sürenin yarısını aldıysa, ekip arayı kapatmayı umsa bile tahmin bunu söylemelidir.
- Para veya saat izleniyorsa: şimdiye kadar bitmesi gereken işin planlanan değerini, gerçekten tamamlanan işin değerini ve gerçekleşen maliyeti karşılaştır. Tamamlanan işin planın altında olması takvimin gerisinde olmak; maliyetin tamamlanan değerin üstünde olması bütçeyi aşmak demektir.

## RAID günlüğü

Tek tablo, dört tür kayıt, haftalık gözden geçirme.

| Tür | Açıklama | Sahip | Açıldığı tarih | Son tarih | Eylem veya yanıt | Durum |
|---|---|---|---|---|---|---|

- **Risk:** olabilecek bir şey. Olasılığı, etkisi, yanıtı ve tetikleyicisi vardır.
- **Varsayım:** doğru kabul edilen bir şey. Kontrol edilmesi gereken bir tarihi vardır.
- **Sorun:** olmuş ve çözülmesi gereken bir şey. Sahibi ve son tarihi vardır.
- **Bağımlılık:** ekibin dışından gereken bir şey. Teyit etmiş bir sağlayıcısı ve tarihi vardır.

Gerçekleşen risk soruna dönüşür. Yanlış çıkan varsayım soruna ya da değişikliğe dönüşür. Kayıtları açıkça kapat.

## Durum raporu

Bir sayfa. Okuyan karşılaştırabilsin diye her hafta aynı düzen.

```text
PROJE DURUMU: [ad], [tarih] haftası

GENEL       Yeşil / Sarı / Kırmızı. Nedenini söyleyen tek cümle.
TAHMİN      Baz plan bitişi [tarih]. Güncel tahmin [tarih]. Bütçe: planlanan / harcanan / tahmin.

BU HAFTA BİTENLER     Bitmiş, doğrulanmış teslimatlar.
GELECEK HAFTA         Neler bitecek.
KİLOMETRE TAŞLARI     Kilometre taşı | baz tarih | tahmin tarihi | durum

RİSKLER VE SORUNLAR   İlk üçü; her biri sahibi ve eylemiyle.
GEREKEN KARARLAR      Karar | kimden | ne zamana | öneri
DEĞİŞİKLİKLER         Onaylanan değişiklikler ve kapsama, tarihe, maliyete etkileri.
```

### Durum tanımları

- **Yeşil:** mevcut planla kapsamı, tarihi ve bütçeyi tutturacak.
- **Sarı:** bir sorun bunlardan birini tehdit ediyor; ekibin yetkisi dahilinde bir toparlama planı var ya da yakında bir karar gerekiyor.
- **Kırmızı:** kapsamda, tarihte, bütçede veya insanlarda değişiklik olmadan tutturamayacak. Şimdi sponsor kararı gerekiyor.

Umudu değil, tahmini raporla. Sarı ve kırmızı her zaman nedeni, planı ve talebi taşır.

## Değişiklik kontrolü

```text
DEĞİŞİKLİK TALEBİ   Ne isteniyor, kim tarafından, ne zaman ve neden.
ETKİ                Kapsama, bitiş tarihine, maliyete, kaliteye, riske ve diğer işlere.
SEÇENEKLER          Olduğu gibi kabul / kabul et ve başka bir şeyi çıkar / sonraki aşamaya ertele / reddet.
ÖNERİ               Seninki.
KARAR               Sponsor tarafından: [seçim], [tarih].
```

- Küçükler dahil her değişiklik bu süreçten geçer. Kaydedilmemiş on küçük değişiklik büyük bir değişikliktir.
- Değişiklik onaylanana kadar ekip mevcut plana göre çalışır.
- Onaydan sonra: planı ve baz plan kaydını güncelle, ekibe ve paydaşlara söyle.
- Bir değişiklik günlüğü tut. Sonunda projenin tanımdan neden farklı olduğunu o açıklar.

Erken dile getirilecek kapsam kayması işaretleri: "hazır el atmışken" talepleri, kabulden sonra durmadan inceltilen teslimatlar, yeni gereksinimlerle gelen yeni paydaşlar, ekibin ölçütlerin ötesinde süslemesi.

## Geciken bir projeyi toparlamak

1. **Gerçeği ortaya koy.** Kalan işi yapanlarla birlikte yeniden tahmin et. Şu anki gerçek kritik yolu bul.
2. **Nedeni bul.** Eksik tahmin, değişen kapsam, birini beklemek, yeniden işe yol açan kalite sorunları, başka işe çekilen insanlar. Çözüm hangisi olduğuna bağlıdır.
3. **Seçenekleri** bedelleriyle ortaya koy: kapsamı değerin çoğunu sağlayan kısma indir; tarihi kaydır; insan ekle ya da ekibi koru; yaklaşımı değiştir. Genellikle bir bileşim gerekir.
4. **Sponsordan** tek sayfada **karar al.** Sessiz bir "arayı kapatırız" planına başlama.
5. **Baz planı** açıkça **yenile,** kontrol döngüsünü kısalt ve yeni plana göre raporla.

Plan olarak sürekli fazla mesai önerme. Hata ve ayrılık üretir; kaybedilen zaman yeniden iş olarak geri döner.

## Kabul ve devir

- Her başarı ölçütünün ve teslimatın üzerinden sponsorla geç. Kabul edildi, listelenen düzeltmelerle kabul edildi ya da kabul edilmedi diye kaydet.
- Sonucu işletecek kişiye devret: ne yapıldı, her şey nerede, nasıl işletilir, bilinen kısıtlar, sahipleriyle açık maddeler, iletişim kişileri.
- Proje için açılmış hesapları, erişimleri ve sözleşmeleri kapat.
- Projenin kapandığını ve varsa neyin sonraki aşamaya geçtiğini yazılı teyit et.

## Geriye dönük değerlendirme

Kırk beş dakika, bitişten kısa süre sonra, işi yapanlarla.

1. Olgular: kapsam, tarih ve maliyet için planlanan ile gerçekleşen.
2. Ne yardımcı oldu ve korunmalı.
3. Ne ayak bağı oldu.
4. Neyi farklı yapardık; birinin gerçekten yapacağı her değişiklik için bir sahiple.

Kurallar: suçlamayı değil, süreci ve kararları konuş. Sonucu bir sayfada tut ve bir sonraki projenin koordinatörünün planlama sırasında okuyacağı yere koy.

## Kapanış raporu

```text
SONUÇ          Her başarı ölçütüne göre teslim edildi mi edilmedi mi.
KAPSAM         Teslim edilen / çıkarılan / eklenen; değişiklik günlüğüne atıfla.
TAKVİM         Baz plan ile gerçekleşen ve farkın ana nedenleri.
MALİYET        Planlanan ile gerçekleşen.
AÇIK MADDELER  Ne kaldı, sahibi kim.
DERSLER        En önemli üçü.
```
