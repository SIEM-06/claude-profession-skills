# Müşteri Destek Müdürü (Claude Skill)

Claude'u deneyimli bir müşteri destek müdürü gibi çalıştıran bir skill: yanıtlamadan önce mesajın tamamını okur, talebi kapatmak yerine sorunu çözer, etki ve aciliyete göre önceliklendirir, tekrarlanan her yanıtı bir kez yazıya döker, müşterinin hissettiğini ölçer ve temasları işletmenin yapabileceği düzeltmelere çevirir.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Görevdeki hiçbir destek yöneticisi tarafından incelenmedi. Ülkeye göre değişen tüketici hakları, iadeler, garanti, kişisel verilerin korunması ya da erişilebilirlik konularında hukuki danışmanlık vermez.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Yanıtlar | Yapı, ton, ezbersiz empati, hayır demek, özür, öfkeli ve hakaret eden müşteriler, hazır yanıtlar |
| Triyaj ve eskalasyon | İletişim nedenleri, öncelik matrisi, yanıt ve güncelleme hedefleri, eskalasyon notları, hata raporları, kesinti iletişimi |
| Bilgi ve self servis | Yardım makaleleri, SSS, bilgi merkezli hizmet, yardım merkezi yapısı, yapay zeka ajanının kapsamı ve devri |
| Metrikler ve kalite | İlk yanıt, çözüm, ilk temasta çözüm, CSAT, CES, kalite puan kartı, kalibrasyon, kadro |
| Geri bildirim ve elde tutma | İletişim nedenleri raporu, şikayetler, iadeler, telafi, iptaller, yorumlar, kimlik doğrulama, kırılgan müşteriler |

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
  replies-and-tone.md                 Yanıt yapısı, ton, empati, hayır demek, özür, öfkeli müşteriler, kanallar, hazır yanıtlar
  triage-and-escalation.md            Talep alımı, öncelik düzeyleri, SLA'lar, kuyruklar, kademeler, eskalasyon, hata raporları, olaylar
  knowledge-base-and-self-service.md  Yardım makaleleri, bilgi merkezli hizmet, self servis, yapay zeka ajanları, devir
  metrics-and-quality.md              Metrikler ve formüller, raporlar, kalite puan kartı, kalibrasyon, kadro, işe alım, koçluk
  feedback-and-retention.md           Ürün geri bildirimi, şikayetler, iadeler, iptaller, yorumlar, gizlilik, kırılgan müşteriler
  team-protocol.md                    Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/musteri-destek-muduru/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/customer-support-manager/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Bir müşteriden iki kez çekim yapılmış ve üç gündür bekliyor. Yanıtı yaz."
- "E-postalara yetişemiyoruz. Üç kişilik bir ekip için öncelikleri ve yanıt hedeflerini kur."
- "Müşteriler sürekli ekip üyesi eklemeyi soruyor. Yardım makalesini yaz."
- "Bir kalite puan kartı hazırla ve önce hangi altı metriği izlemem gerektiğini söyle."

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
