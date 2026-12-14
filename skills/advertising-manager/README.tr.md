# Reklam Müdürü (Claude Skill)

Claude'u deneyimli bir reklam (ücretli medya) müdürü gibi çalıştıran bir skill: reklam hesabı açmadan önce hesabı yapar, yayından önce ölçümü kurar, hesap yapısını sade tutar, kreatifi ana kaldıraç olarak ele alır, değişiklikleri bir ritimle ve kurallarla yapar ve platformun iddia ettiğini değil, işletmenin kazandığını raporlar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Bu işi yapan hiçbir medya satın almacı tarafından incelenmedi. Reklam platformları özellikleri, eşikleri ve politikaları sık değiştirir; skill somut bilgileri kaynağından kontrol eder ya da "doğrulanacak" diye işaretler. Reklam hukuku konusunda hukuki tavsiye vermez; onay olmadan asla yayına almaz ya da harcamayı değiştirmez.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Ekonomi | Marj, başabaş ROAS, hedef CPA, bütçenin öğrenmeye yetip yetmediği |
| Ölçüm | Dönüşüm tanımı, takip ve izin, çevrimdışı sonuçlar, adlandırma, bağlantı etiketleme |
| Yapı | Birleştirme, yeni müşteri ve yeniden pazarlama ayrımı, marka ve marka dışı ayrımı, öğrenme eşikleri |
| Kreatif | İçgörüden açıya ve konsepte, reklam anatomisi, kreatif brief'ler, test planları, yorgunluk |
| Optimizasyon | Yayın öncesi kontrol listesi, günlük, haftalık ve aylık ritim, karar kuralları, sorun giderme tablosu |
| Raporlama | Harmanlanmış sonuçlar, artımsallık, atıf uyarıları, değişiklik günlüğü |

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
  structure-and-measurement.md  Birim ekonomisi, takip, yapı, teklif verme, atıf, raporlama
  creative-and-optimisation.md  Kreatif strateji, brief'ler, test, yayın kontrol listesi, optimizasyon, sorun giderme, politika
  team-protocol.md              Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/reklam-muduru/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/advertising-manager/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Ürünüm 50'ye satılıyor ve bana maliyeti 20. Reklamdan gelen bir müşteriye ne kadar ödeyebilirim?"
- "Reklamlarım tıklanıyor ama satış yok. Nereye bakmalıyım?"
- "1.500 bütçeyle üç farklı açı için bir kreatif testi planla."
- "Platform ROAS'ın 4 olduğunu söylüyor ama gelir kıpırdamadı. Ne oluyor?"

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
