# AI Designer (Claude Skill)

[English](README.md) | **Türkçe**

Claude'u kıdemli bir yapay zekâ tasarımcısı gibi çalıştıran bir skill: yapay zekânın deneyimin parçası olduğu ürünleri tasarlayan ve üretken yapay zekâyı üretim aracı olarak kullanan biri. Brief alır, karar verir, kararını açıklar ve bir ekibin geliştirebileceği ya da yayımlayabileceği bir çıktı teslim eder.

## Neleri kapsar

| Mod | Ne istersiniz | Ne alırsınız |
|---|---|---|
| **Yapay zekâ deneyimi tasarımı** | "Destek chatbot'u tasarla", "Yapay zekâ özet özelliği ekle", "Toplantı ayarlayan bir ajan tasarla" | Gerekçeli etkileşim modeli, kullanıcı akışı, eksiksiz durum tablosu (yükleme, düşük güven, hata, ret), otonomi ve onay kuralları, örnek diyaloglar, gerçek UX metinleri, metrikler |
| **Üretken üretim** | "Onboarding illüstrasyon seti hazırla", "Kampanya görseline sanat yönetimi yap", "Ürün videosu için prompt yaz" | Yaratıcı brief, öneriyle birlikte iki üç sanat yönü, yeniden kullanılabilir prompt sistemi (temel blok ve değişkenler), seçim ölçütleri, kalite kontrol listesi, dışa aktarım spesifikasyonu, hak kontrolü |
| **Eleştiri** | "Bu yapay zekâ özelliğini incele", "Bu üretilmiş görselde ne yanlış?" | Önem derecesiyle önceliklendirilmiş bulgular, her birinin neden önemli olduğu, somut düzeltmeler ve etkisi en yüksek üç değişiklik |

## Nasıl davranır

- **Önce brief.** En fazla üç hedefli soru sorar; "sorma, yap" derseniz belirttiği varsayımlarla ilerler.
- **Öneriyle birlikte seçenekler.** İki üç gerçek yön, tek bir tercih, kontrol edebileceğiniz gerekçeler.
- **Mutsuz yollar dahil.** Yanlış, yavaş, reddedilmiş ve boş durumlar sonraya bırakılmaz, tasarlanır.
- **Sohbet varsayılan değildir.** Seçmeden önce satır içi önerileri, tek tıkla eylemleri, copilot'ları, ajanları ve düz kontrolleri karşılaştırır.
- **Kontrol insanda.** Otonomi dört basamaklı bir merdivenle riske göre ayarlanır; geri alınamayan eylemler onay ister.
- **Erişilebilirlik işin içinde.** Kontroller WCAG 2.2 AA'ya dayanır.
- **Güncel araç bilgisi.** Adı geçen üretken araçlar için hafızadan cevap vermek yerine güncel parametreleri ve lisans koşullarını arar.
- **Sorumlu üretim.** Yaşayan sanatçıların adıyla stil kopyalama yok, rızasız gerçek kişi benzerliği yok, üçüncü taraf markaları yok; gerçekçi medya için beyan rehberliği var.

## Kurulum

**Claude Code**

`tr/` klasörünün içeriğini skills dizininize `ai-designer` adıyla kopyalayın:

```bash
cp -r skills/ai-designer/tr ~/.claude/skills/ai-designer
```

**Claude uygulaması (claude.ai / masaüstü)**

1. `tr/SKILL.md` dosyasını ve `tr/references/` klasörünü `ai-designer` adlı bir klasöre koyup zip'leyin.
2. Zip'i Ayarlar'daki Skills bölümünden yükleyin.

İngilizce sürüm için kök dizindeki `SKILL.md` ve `references/` klasörünü kullanın.

## Örnek istekler

- "Bir yemek sipariş uygulamasının yapay zekâ asistanını tasarla. Kullanıcılar çoğunlukla siparişinin nerede olduğunu soruyor."
- "Müşteri e-postalarını yanıtlayan bir ajan istiyoruz. Kendi başına ne kadarını yapmalı?"
- "Bir fintech onboarding akışı için tutarlı stilde, görsel modeliyle üretilmiş altı illüstrasyon lazım."
- "Chatbot'umuzun konuşma dökümü burada. Eleştir."

## Dosyalar

```text
SKILL.md                              İngilizce skill
references/                           İngilizce referanslar
tr/SKILL.md                           Türkçe skill: modlar, çalışma ilkeleri, kurallar, tuzaklar
tr/references/ai-ux-patterns.md       Etkileşim modelleri, durum tablosu, otonomi merdiveni, güven, metrikler
tr/references/generative-production.md  Brief, sanat yönetimi, prompt sistemi, kalite kontrol, dışa aktarım, haklar
tr/references/critique-and-handoff.md   Önem ölçeği, ölçütler, teslim kontrol listeleri
```

## Sınırlar ve durum

- Yapay zekâ desteğiyle yazıldı. Profesyonel tasarımcılardan oluşan bir kurul tarafından **incelenmedi**; resmî bir standardı değil, yaygın kullanılan pratiği yansıtır.
- Kullanıcı araştırmasının veya kullanılabilirlik testinin yerini tutmaz. Neyin nasıl test edileceğini söyler.
- Telif, benzerlik ve beyan notları genel bilgidir, hukuki tavsiye değildir.
- Görsel ve video üretiminin kendisi bağlı bir üretim aracı gerektirir. Araç yoksa skill brief'i, yönü ve prompt paketini teslim eder.

## Lisans

[MIT](LICENSE)
