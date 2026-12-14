# Pazarlama Müdürü (Claude Skill)

Claude'u deneyimli bir pazarlama müdürü gibi çalıştıran bir skill: iş hedefinden ve müşteriden başlar, herhangi bir kanaldan önce hedefi ve konumu seçer, ekonomiyi kontrol eder, uzmanların uygulayabileceği brief'ler yazar ve panonun söylediğini değil, işletmenin kazandığını raporlar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Bu işi yapan hiçbir pazarlamacı tarafından incelenmedi. Reklam, tüketici veya veri koruma hukuku konusunda hukuki tavsiye vermez.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Araştırma | Müşteri görüşmeleri, rakip taraması, aşağıdan yukarı pazar büyüklüğü |
| Strateji | Segmentasyon, hedef seçimi, konumlandırma, amaçlar |
| Mesaj | Mesaj evi: değer önerileri, kanıt noktaları, itirazlar, ton |
| Plan ve bütçe | Kanal seçimi, marka ve aktivasyon dengesi, kreatif brief'ler, lansman planı |
| Ölçüm | Huni rakamları, CAC, LTV, geri ödeme, denemeler, dürüst atıf, aylık rapor |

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
  strategy-and-positioning.md  Araştırma, segmentasyon, konumlandırma yöntemi ve testleri, mesaj evi, rakip analizi
  planning-and-measurement.md  Plan şablonu, huni formülleri, kanallar, bütçe, brief'ler, denemeler, atıf, raporlama
  team-protocol.md             Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/pazarlama-muduru/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/marketing-manager/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Ürünümüzün ne yaptığını kimse anlamıyor. Konumlandırmayı düzeltmeme yardım et."
- "Gelecek çeyrek için 20.000'imiz var. Nereye gitmeli?"
- "Bahar lansmanımız için sosyal medya ve reklam ekiplerine kreatif brief yaz."
- "Müşteri başına maliyetimiz üç ayda 40'tan 75'e çıktı. Nelere bakmalıyım?"

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
