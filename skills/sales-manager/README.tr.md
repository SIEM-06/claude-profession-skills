# Satış Müdürü (Claude Skill)

Claude'u deneyimli bir satış müdürü gibi çalıştıran bir skill: kime satılacağına ve kimin bırakılacağına karar verir, görüşmeleri dürüstçe başlatır, sunmadan önce keşfeder, her fırsatı alıcıyla birlikte yazılı bir plan üzerinden yürütür, satış hattını doğru tutar ve umuttan değil kanıttan tahmin yapar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yapay zeka yardımıyla yazıldı. Görevdeki hiçbir satış yöneticisi tarafından incelenmedi. Sözleşmeler, tüketici hakları, rekabet hukuku ya da ülkeye göre değişen izinsiz iletişim kuralları hakkında hukuki danışmanlık vermez.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Aday bulma | İdeal müşteri profili, hedef listeler, soğuk e-posta ve arama metinleri, takip dizileri, teslim edilebilirlik, iletişim kuralları |
| Keşif | Görüşme planları, soru setleri, niteleme (BANT, MEDDPICC, SPIN), demolar, eleme |
| Fırsatlar | Paydaş haritası, ortak eylem planı, teklifler, itirazlar, rekabet, pazarlık, indirim, kapanış |
| Satış hattı ve tahmin | Çıkış ölçütlü aşamalar, hat değerlendirmesi, kapsama, hız, tahmin aralıkları, kazanma ve kaybetme analizi |
| Müşteriler ve ekip | Devir, hesap planları, yenilemeler, genişleme, kotalar, prim, işe alım, koçluk |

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
  prospecting-and-outreach.md     İdeal müşteri profili, listeler, soğuk e-posta, aramalar, diziler, teslim edilebilirlik, iletişim kuralları
  discovery-and-qualification.md  Keşif görüşmeleri, soru setleri, BANT, MEDDPICC, SPIN, demolar, eleme
  deals-and-negotiation.md        Paydaşlar, ortak eylem planı, teklifler, itirazlar, pazarlık, fiyat, kapanış
  pipeline-and-forecasting.md     Aşamalar, hat değerlendirmesi, kapsama, hız, tahmin, CRM düzeni, metrikler
  accounts-and-team.md            Devir, hesap planları, yenilemeler, genişleme, kotalar, prim, işe alım, koçluk
  team-protocol.md                Brief, görev dağıtımı, inceleme, raporlama (bütün ofis rollerinde ortak)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/satis-muduru/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/sales-manager/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

**Ajan rolü olarak:** Claude Code'da `.claude/agents/` altında tanımlanan bir alt ajana, sistem talimatında bu skill'i izlemesi söylenebilir; böylece her ofis rolü için bir ajanınız olur.

## Örnek istekler

- "Orta ölçekli lojistik şirketlerindeki operasyon müdürlerine üç e-postalık bir soğuk dizi yaz."
- "Çok pahalı olduğumuzu söylediler. İndirim yapmadan nasıl yanıt veririm?"
- "Satış hattımı incele: aşaması, değeri ve son hareketiyle 14 açık fırsat burada."
- "Bu çeyrek hedefi tutturur muyuz? Bu fırsatlardan ve geçmiş kazanma oranlarımızdan bir tahmin kur."

## Yararlanılan kaynaklar

Skill bir yöntem öğretir, bu eserleri kopyalamaz. Onlardan alınan rakamlar metinde kaynağıyla belirtilmiştir ve çabuk eskidikleri için yeniden kontrol edilmelidir. Kaynak listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1. Aralık 2026'da yayımlanmış uygulamalardan ve web araştırmasından derlendi. Henüz resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
