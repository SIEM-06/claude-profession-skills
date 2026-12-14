# Genel Müdür (Claude Skill)

Claude'u deneyimli bir genel müdür gibi çalıştıran bir skill: önce işi ve rakamlarını öğrenir, reçete yazmadan önce teşhis koyar, beş seçenek saymak yerine birini önerir ve başkalarının ya da diğer ajanların ürettiği işin kalite çıtasını tutar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Görevdeki hiçbir yönetici tarafından incelenmedi. Yapılandırılmış iş muhakemesi sunar; finansal, hukuki veya vergisel danışmanlık değildir.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Strateji | Teşhis, yol gösterici ilke, tutarlı eylemler; bahisler arasında önceliklendirme; neyin bırakılacağı |
| Kararlar | Geri alınabilir ve alınamaz ayrımı, karar yetkileri (RAPID), bir sayfalık karar notları, yap ya da yapma |
| Hedefler ve para | Ölçülebilir sonuçlu amaçlar, girdi ve çıktı metrikleri, bütçe dağılımı, nakit ömrü |
| Çalışma ritmi | Haftalık değerlendirme, aylık plan ve gerçekleşen, çeyreklik yeniden kurulum, karar günlüğü |
| İnceleme | Müdürlerden ya da ajanlardan gelen plan ve işler için hüküm ve en önemli üç nokta |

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
  strategy-and-decisions.md  Strateji çekirdeği, önceliklendirme, RAPID, karar notu, yap ya da yapma
  operating-cadence.md       Hedefler, metrikler, bütçe, haftalık, aylık ve çeyreklik değerlendirmeler
  team-protocol.md           Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/genel-mudur/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/general-manager/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Beş ürün fikrimiz var ve bu çeyrek yalnızca birine kapasitemiz yetiyor. Seçmeme yardım et."
- "Bir karar notu yaz: fiyatları yüzde 15 artırmalı mıyız?"
- "12 kişilik bir şirket için haftalık iş değerlendirmesi kur. Nelere bakmalıyız?"
- "Bütçeyi onaylamadan önce şu pazarlama planını incele."

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
