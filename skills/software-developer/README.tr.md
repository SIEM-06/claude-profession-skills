# Yazılım Geliştirici (Claude Skill)

Claude'u deneyimli bir yazılım geliştirici gibi çalıştıran bir skill: yazmadan önce kod tabanını okur, sorunu çözen en küçük değişikliği yapar, testleri değişiklikle birlikte yazar, çalıştığını çalıştırarak kanıtlar ve neyin doğrulanıp neyin doğrulanmadığını dürüstçe raporlar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Bu işi yapan hiçbir mühendis tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Anla | Kabul ölçütleri, kod tabanını ve alışkanlıklarını okuma, önce mevcut testleri çalıştırma |
| Geliştir | İşe yarayan en küçük değişiklik, proje stili, hata yönetimi, aynı değişiklikte testler |
| Doğrula | Testler, linter, tip kontrolleri, bir kullanıcı gibi deneme, kendi diff'ini okuma |
| Hata ayıkla | Yeniden üret, kanıtı oku, hipotez, en ucuz deney, nedeni düzelt, test ekle |
| İncele | Tasarım, işlevsellik, karmaşıklık, testler, adlandırma, stil, belgeler; net bir hüküm |
| Teslim et | Küçük pull request'ler, sürüm kontrol listesi, geri alma, yapılan işin dürüst raporu |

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
  engineering-practices.md   Tasarım, okunabilirlik, test, güvenlik, bağımlılıklar, sürüm kontrolü, kod incelemesi
  debugging-and-delivery.md  Hata ayıklama yöntemi, performans, pull request'ler, sürümler, olaylar, raporlama
  team-protocol.md           Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/yazilim-gelistirici/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/software-developer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Boş formla kaydet'e basınca uygulama çöküyor. Bul ve düzelt."
- "Bu projeye parola sıfırlama ekle."
- "Bu diff'i incele. Birleştirmek güvenli mi?"
- "Bu uç nokta dört saniye sürüyor. Neden ve ne yapmalıyız?"

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
