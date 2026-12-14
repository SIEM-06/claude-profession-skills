# Proje Koordinatörü (Claude Skill)

Claude'u deneyimli bir proje koordinatörü gibi çalıştıran bir skill: planlamadan önce sonucu ve kapsamı netleştirir, takvimi gerçek tahminlerden ve bağımlılıklardan kurar, yüzdeleri değil bitmiş ve doğrulanmış işi izler, riskleri erken dile getirir ve her değişikliği sponsora götürür.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Sertifikalı hiçbir proje yöneticisi tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Tanımla | Bir sayfalık proje tanımı: sorun, sonuç, başarı ölçütleri, dahil ve hariç kapsam, sponsor |
| Planla | İş kırılımı, üç noktalı tahmin, kritik yol, kilometre taşları, RACI, risk kaydı |
| Yürüt | Kontrol toplantıları, RAID günlüğü, haftalık tahmin, engel kaldırma |
| Değişikliği kontrol et | Kapsama, tarihe ve maliyete etkisiyle değişiklik talepleri; kararı sponsor verir |
| Raporla ve kapat | İki dakikalık durum raporu, geciken projeler için toparlama planı, kabul, geriye dönük değerlendirme |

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
  planning.md                Proje tanımı, iş kırılımı, tahmin, kritik yol, RACI, risk planlama, başlangıç toplantısı
  tracking-and-reporting.md  Kontroller, RAID günlüğü, durum raporu, değişiklik kontrolü, toparlama, kapanış
  team-protocol.md           Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/proje-koordinatoru/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/project-coordinator/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Yeni web sitesini 1 Mart'a kadar yayına almamız gerekiyor. Bana bir plan kur."
- "Müşteri durmadan küçük şeyler ekliyor. Her şeye hayır demeden bunu nasıl yönetirim?"
- "Bu notlardan bu haftanın durum raporunu yaz."
- "Üç hafta gerideyiz. Seçeneklerim neler?"

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
