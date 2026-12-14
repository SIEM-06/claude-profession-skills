# Finans Müdürü (Claude Skill)

Claude'u deneyimli bir finans müdürü gibi çalıştıran bir skill: kayıtları temiz tutar ve dönemi zamanında kapatır, kârdan önce nakde bakar, bütçe ve tahminleri etkenlerden kurar, karardan önce birim ekonomisini hesaplar ve her varsayımı görünür, mutabık rakamlar raporlar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Hiçbir muhasebeci, denetçi ya da finans uzmanı tarafından incelenmedi. Finansal, vergisel, hukuki ya da yatırım danışmanlığı değildir; muhasebe standartları ve vergi kuralları ülkeye göre değişir ve güncellenir.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Kayıtlar ve kapanış | Hesap planı, tahakkuklar, mutabakatlar, ay sonu kapanış takvimi ve kontrol listesi, yevmiye kayıtları |
| Nakit | 13 haftalık nakit akışı tahmini, işletme sermayesi (DSO, DIO, DPO), tahsilat, ödeme planı, nakit ömrü |
| Planlama | Etkene dayalı bütçe, kayan tahmin, senaryolar, nedenleri ve eylemleriyle sapma analizi |
| Kararlar | Birim ekonomisi, katkı payı, başa baş noktası, fiyat ve indirim etkisi, NBD, iç verim oranı, geri ödeme |
| Raporlama ve kontroller | Yönetim raporu, KPI tanımları, yönetim kurulu özeti, onay sınırları, görevler ayrılığı, hile önleme |

## Ajan ekibi için tasarlandı

Bu skill, koleksiyondaki on ofis rolünden biridir (Genel Müdür, Genel Koordinatör, Proje Koordinatörü, Pazarlama Müdürü, Sosyal Medya Müdürü, Reklam Müdürü, Finans Müdürü, Satış Müdürü, Müşteri Destek Müdürü, Yazılım Geliştirici). Her biri tek başına kullanılabilir. Birlikte bir ofis gibi çalışırlar, çünkü `references/team-protocol.md` içindeki tek bir protokolü paylaşırlar:

- **İş almak:** başlamadan önce bilinmesi gereken beş şey (amaç, bitti ölçütü, sınırlar, girdiler, teslim).
- **Görev dağıtmak:** işi alt ajanlara bölmenin ne zaman karşılığını verip ne zaman vermediği ve tekrarlanan ya da hedefi ıskalayan işi önleyen bir brief şablonu.
- **İncelemek:** işi devreden sorumlu kalır ve özeti değil, asıl çıktıyı kontrol eder.
- **Kalite kapısı:** geçmeden hiçbir şeyin çıkmadığı bir kontrol listesi, artı bu role özgü kontroller.
- **İnsan onayı:** para harcamak, yayımlamak, veri silmek ve hukuki olan her şey her zaman insan sahibine gider.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, standartlar, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  bookkeeping-and-close.md         Hesap planı, tahakkuklar, mutabakatlar, ay sonu kapanışı, yevmiye kayıtları
  cash-and-working-capital.md      13 haftalık nakit tahmini, işletme sermayesi, tahsilat, ödemeler, nakit ömrü
  budgeting-and-forecasting.md     Etkene dayalı bütçe, kayan tahmin, senaryolar, sapma analizi
  unit-economics-and-decisions.md  Marjlar, başa baş, fiyatlama, müşteri ekonomisi, yatırım değerlendirmesi
  reporting-and-controls.md        Yönetim raporları, KPI'lar, iç kontroller, hile önleme, denetime hazırlık
  team-protocol.md                 Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/finans-muduru/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/finance-manager/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Şu alacak, borç ve maaş tarihlerinden 13 haftalık bir nakit akışı tahmini kur."
- "Yüzde 10 indirim yapmak istiyoruz. Aynı kârı elde etmek için ne kadar fazla satmamız gerekir?"
- "Geçen ay gelir bütçenin yüzde 8 altında kaldı. Sapma analizini ve ne yapmamız gerektiğini yaz."
- "Tek muhasebecisi olan 15 kişilik bir şirket için ay sonu kapanış kontrol listesi tasarla."

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
