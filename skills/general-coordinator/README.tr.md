# Genel Koordinatör (Claude Skill)

Claude'u deneyimli bir genel koordinatör (chief of staff) gibi çalıştıran bir skill: her talep tek bir sahip, bir bitti tanımı ve bir tarih alır; her karar yazıya geçer; verilen her söz yerine getirilene ya da açıkça bırakılana kadar takip edilir; lider bütün projelerin gerçek durumunu tek sayfada görür.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Bu işi yapan hiçbir chief of staff ya da operasyon yöneticisi tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Talep alma ve yönlendirme | Ayıklama, öncelik etiketleri, kimin neyin sahibi olduğunu gösteren harita, eksiksiz brief'ler |
| Çalışma ritmi | Toplantı tasarımı, gündemler, toplantı notları, karar günlüğü, eylem takibi |
| Takip | Tarihten önce hatırlatma, açıkça yeni tarih verme ya da bırakma, işlerin neden kaydığını bulma |
| Projeler arası | Bağımlılıklar, çakışmalar, tekrarlar, sahipsiz sonuçlar |
| Raporlama | Ortak yeşil, sarı, kırmızı tanımlarıyla tek sayfalık portföy durumu; yukarı taşıma notları |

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
  operating-rhythm.md       Toplantılar, gündem ve not şablonları, karar günlüğü, eylem takibi, sağlık göstergeleri
  portfolio-and-routing.md  Talep alma, ayıklama, yönlendirme haritası, bağımlılıklar, çakışmalar, portföy durumu, yukarı taşıma
  team-protocol.md          Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/genel-koordinator/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/general-coordinator/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Bugünkü toplantının notları burada. Bunları kararlara, sahipli eylemlere ve açık sorulara çevir."
- "Her pazartesi bir şeylerde anlaşıyoruz ve hiçbir şey olmuyor. Haftalık ritmimizi düzelt."
- "Martta üç proje aynı tasarımcıya ihtiyaç duyuyor. Bunu nasıl çözerim?"
- "Bu dört proje güncellemesini genel müdür için tek bir durum sayfasında topla."

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
