# Oyun Sanat Yönetmeni (Claude Skill)

Claude'un bir oyun sanat yönetmeni gibi çalışmasını sağlayan bir Claude skill'i: projeyi inceler, ölçülebilir görsel kuralları sabitler (değer hiyerarşisi, tek ışık, tek projeksiyon, piksel ızgarası, tipografi, yasak kalıplar) ve bunları işin geri kalanının okuyacağı dosyalar olarak yazar: `docs/art-bible.md`, oyunun içe aktardığı bir tema token dosyası, `docs/asset-manifest.json` ve dış üreticiler için bir `STYLE_TOKEN_BLOCK`.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, Google Gemini ile hazırlanan taslaklardan yola çıkılarak, yayımlanmış uygulamalar ve motor belgelerine dayanılarak yapay zekâ yardımıyla yazıldı. Hiçbir profesyonel oyun sanatçısı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Görsel kurallar | Temel ilkeler, 60-30-10 değer katmanları, gri tonlama testi, renk körlüğüne uygunluk, ışık ve gölge rengi, projeksiyon ve ölçek |
| Pixel art ölçeği | Tam sayı katlarla ölçeklenen temel çözünürlükler, ızgara boyutları, filtreleme |
| Kod | TypeScript ve CSS, Godot 4 (Theme oluşturucuyla), Unity C# için tema token dosyaları; oyuna bağlanmış olarak |
| Denetimler | `check_art_tokens.py`: bible ile kod arasında HEX eşleşmesi, WCAG metin ve metin dışı kontrast, değer basamakları |
| Hazır stiller | Denetlenmiş altı başlangıç paleti: cozy pixel, gotik korku, low-poly 3D, izometrik, terminal UI, neon arcade |

## Oyun sanat stüdyosunun parçası

Bu, küçük bir oyun sanat stüdyosu gibi çalışan beş skill'den biridir. Her biri tek başına çalışır. Birlikte, oyunun deposunda üç dosyayı (`docs/art-bible.md`, bir tema token dosyası, `docs/asset-manifest.json`) ve hangi dosyanın kime ait olduğunu ve neyin her zaman size geri döndüğünü söyleyen tek bir protokolü, `references/studio-protocol.md` dosyasını paylaşırlar. Önce sanat yönetmenini çalıştırın; diğerleri onun dosyalarını okur. Diğerleri: [Oyun Arayüz Geliştiricisi](../game-ui-implementer/), [Oyun 2D Varlık Atölyesi](../game-2d-asset-forge/), [Oyun 3D Hattı](../game-3d-pipeline/), [Oyun Teknik Sanatçısı](../game-tech-artist/).

## Dosyalar

```text
SKILL.md                                 Skill'in kendisi: neyin inceleneceği, neyin sorulacağı, yasalar, üç dosya, doğrulama, kalite kapısı
references/art-bible-template.md         Doldurulacak art bible, temel ilkelerin ve renk kurallarının nasıl yazılacağıyla birlikte
references/theme-token-templates.md      Web, Godot, Unity ve diğer motorlar için token dosyaları
references/style-presets.md              STYLE_TOKEN_BLOCK'larıyla birlikte kontrastı denetlenmiş altı başlangıç noktası
references/studio-protocol.md            Beş stüdyo skill'inin ortak dosyası: dosya sahipliği, manifest şeması, devirler
scripts/check_art_tokens.py              Eşleşme ve kontrast denetleyicisi (yalnızca standart kütüphane)
scripts/validate_manifest.py             Manifest doğrulayıcısı (yalnızca standart kütüphane)
tr/                                      Bu skill'in Türkçe sürümü (kurulum için bunu kullanın)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/oyun-sanat-yonetmeni/` klasörüne (ya da tek bir oyunun deposundaki `.claude/skills/` içine) kopyalayın. İngilizce sürüm için bunun yerine bu klasörü `~/.claude/skills/game-art-director/` klasörüne kopyalayın.

**Claude uygulaması (claude.ai ya da masaüstü):** `tr/` klasörünü (içinde `SKILL.md`, `references/` ve `scripts/` olacak şekilde) zip'leyin ve Skills bölümünden yükleyin.

Yalnızca bir dili kurun, ikisini birden değil. Aynı skill'in iki sürümü aynı istekler için birbiriyle yarışır.

## Örnek istekler

- "Yeni bir oyuna başlıyoruz: cozy bir çiftlik simülasyonu, pixel art, Godot 4."
- "Renkler karmakarışık ve oyuncu arka planda kayboluyor. Paleti düzelt."
- "Her şey uyumlu olsun diye Midjourney'e ve Meshy'ye yapıştırabileceğim bir stil bloğu ver."

## Durum

Sürüm 0.1, Aralık 2026. İki script hem düzgün hem de bilerek bozulmuş dosyalar üzerinde çalıştırıldı. Token şablonlarının denetleyiciyle eşleştiği kontrol edildi; GDScript şablonu Godot 4.7.2'de çalıştı ve TypeScript şablonu TypeScript 5.9 ile tür denetiminden geçti. C# ve Love2D şablonları derlenmedi. Resmi bir değerlendirme kümesiyle test edilmedi ve oyun sanatçıları tarafından incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
