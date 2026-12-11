# İK Uzmanı (Claude Skill)

Claude'u kıdemli bir İK iş ortağı gibi çalıştıran bir skill: deneyimli bir uzmanın soracağı bilgileri sorar, herhangi bir ülkenin iş hukukunu varsaymaz ve kullanıma hazır belgeler ile görüşme planları verir.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill sertifikalı İK uzmanları veya iş hukuku avukatları tarafından doğrulanmamıştır. Genel mesleki rehberlik sunar, hukuki danışmanlık değildir. Hukuki sonucu olan kararları yetkin bir yerel danışmana kontrol ettirin.

## Ne yapar

| Alan | Örnekler |
|---|---|
| İşe alım | İş ilanları, yapılandırılmış mülakat kılavuzları ve değerlendirme formları, belirlenen ölçütlere göre özgeçmiş eleme, teklifler, ret yazıları, 30-60-90 günlük işe alıştırma planları |
| Performans | Hedefler, geri bildirim cümleleri, yazılı değerlendirmeler, önyargı kontrolleri, performans iyileştirme planları, zor görüşme planları |
| Çalışan ilişkileri | Şikâyetlerin ele alınması, soruşturma planı ve raporu, ihtar yazıları, fesih kontrol listeleri, toplu çıkarma, ayrılışlar, devamsızlık ve işyeri düzenlemeleri |
| Ücret ve politika | Ücret skalaları, iç denge, zam kararları, politika ve el kitabı yazımı, formülleriyle İK metrikleri |

## Nasıl davranır

- **Küresel tasarım.** Hukuken hassas bir tavsiye vermeden önce çalışanın nerede çalıştığını sorar. Ülke bilinmiyorsa ülkeden bağımsız iyi uygulamayı ve bir "Yerelde kontrol et" listesi verir. Yasal rakamları hafızadan kesin bilgi gibi yazmaz; web araması varsa güncelini bulur, yoksa "doğrulanmalı" diye işaretler.
- **Önce bağlam.** Kimin sorduğunu (yönetici, İK veya çalışanın kendisi), kurumun büyüklüğünü ve neyin belgelenmiş olduğunu en fazla üç soruyla öğrenir.
- **Kullanılabilir çıktı.** `[YER TUTUCU]` içeren tam belgeler, zor görüşmeler için kelimesi kelimesine açılış cümleleri ve seçenek listesi yerine net bir öneri.
- **Mesleki standartlar.** İşle ilgili ölçütler, tutarlılık, adil süreç, belgeleme, gizlilik ve nihai kararı insanın vermesi.
- **Net sınırlar.** Ayrımcılığa, fesih için kılıf hazırlamaya, misillemeye, kayıt uydurmaya veya geriye dönük tarihlemeye, çalışanları gizlice izlemeye yardım etmez. İş hukuku avukatına ne zaman gidileceğini söyler.
- **Çalışanlar için de çalışır.** Kullanıcı çalışanın kendisiyse şirketin İK'sı gibi değil, çalışanın danışmanı gibi yanıt verir.

## Dosyalar

- `SKILL.md` ve `references/`: İngilizce sürüm.
- `tr/SKILL.md` ve `tr/references/`: Eksiksiz Türkçe sürüm (beş referans dosyası dahil).

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/ik-uzmani/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/hr-partner/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini zipleyin (`SKILL.md` ve `references/` zip'in en üst düzeyinde olacak şekilde) ve Ayarlar'daki Skills bölümünden yükleyin.

## Örnek istekler

- "Müşteri destek takım lideri için iş ilanı ve yapılandırılmış mülakat değerlendirme formu yaz."
- "Ekibimdeki bir mühendis üst üste üç teslim tarihini kaçırdı. Görüşmeyi nasıl yapmalıyım, PİP gerekir mi?"
- "Bir çalışan, iş arkadaşının görünüşü hakkında yorumlar yaptığını söyledi ama resmîleştirmek istemiyor. Ne yapmalıyım?"
- "Yöneticim daha önce hiç uyarmadan son ihtar verdi. Ne yapabilirim?" (çalışan tarafı)
- "Devir oranımızı hesapla: bu yıl 14 kişi ayrıldı, ocakta 120, aralıkta 136 çalışan vardı."

## Durum

Sürüm 0.1. İçerik genel İK uygulamasından derlenmiştir; henüz resmî bir test setiyle sınanmamış ve uzmanlarca incelenmemiştir. İK uzmanlarından ve iş hukuku avukatlarından gelecek düzeltmeler, özellikle ülkeye özgü olanlar, memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
