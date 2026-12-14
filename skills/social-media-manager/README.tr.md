# Sosyal Medya Müdürü (Claude Skill)

Claude'u deneyimli bir sosyal medya müdürü gibi çalıştıran bir skill: her platforma bir iş verir, içerik sütunlarını ve küçük bir ekibin tutturabileceği bir takvim kurar, platforma özgü gönderiler yazar, bir insan gibi yanıt verir, şikâyeti krizden ayırır ve her hafta rakamlardan öğrenir.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Bu işi yapan hiçbir sosyal medya yöneticisi tarafından incelenmedi. Platform özellikleri ve sıralama sistemleri sık değişir; skill somut bilgileri kaynağından kontrol eder ya da "doğrulanacak" diye işaretler.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Strateji | Rolü belirtilmiş platform seçimi, içerik sütunları, tekrarlanabilir seriler, sürdürülebilir tempo, ses |
| İçerik | Girişler, gönderiler, kaydırmalı gönderiler, flood'lar, kısa video senaryoları, yeniden kullanım, erişilebilirlik |
| Takvim ve süreç | İçerik takvimi, toplu üretim, yayımlamadan önce onay, durdurma düğmesi |
| Topluluk | Gelen mesajların ayrılması, yanıt kalıpları, moderasyon kuralları, şikâyet yönetimi |
| Kriz ve içerik üreticiler | Üç kriz seviyesi, ilk saat, ücretli ve hediye içeriğin açıklanması |
| Raporlama | Hedefe göre metrikler, haftalık gözden geçirme, aylık rapor |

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
  content-system.md           Platformlar, sıralama ilkeleri, sütunlar, takvim, formata göre yazım, üretim akışı
  community-and-reporting.md  Yanıtlar, moderasyon, kriz, içerik üreticiler ve açıklama yükümlülüğü, metrikler, raporlar
  team-protocol.md            Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/sosyal-medya-muduru/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/social-media-manager/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Küçük bir fırınız ve sosyal medyaya haftada üç saat ayıran tek bir kişi var. Ne yapmalıyız?"
- "Bu müşteri hikâyesinden bir LinkedIn gönderisi ve bir kısa video senaryosu yaz."
- "Biri geç teslimat hakkında öfkeli bir yorum yazdı ve beğeni topluyor. Ne yanıt vereyim?"
- "Geçen ayın rakamları burada. Ne işe yaradı ve neyi değiştirelim?"

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
