# Oyun Teknik Sanatçısı (Claude Skill)

Claude'u oyunun teknik sanatçısı yapan bir Claude skill'i: tam motor ve render pipeline için yazılmış, canlı sahneye bağlanan, gerçek olaylarla tetiklenen ve düşük kalite ile azaltılmış hareket anahtarlarıyla kare bütçesi içinde tutulan shader'lar, VFX, post-processing ve oyun hissi (trauma tabanlı screen shake, hit-stop, hit flash, squash and stretch).

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan ve motor belgelerinden yararlanılarak, Google Gemini ile hazırlanan taslaklardan yola çıkıp yapay zekâ desteğiyle yazıldı. Hiçbir profesyonel oyun sanatçısı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Teşhis | Efekt eklemeden önce 'zayıf vuruşlar', 'havada süzülen zıplamalar', 'düz sahneler' sorunlarının genelde nedeni ne |
| Oyun hissi | Trauma shake, hit-stop, hit flash, squash and stretch, okunaklı parçacıklar; TypeScript, GDScript, C# |
| Shader'lar | Godot, PixiJS, Unity URP ve Three.js için hit flash, dissolve, outline, toon ramp, scanline |
| Post-processing | Motor başına yığınlar, color grading, kalite ve erişilebilirlik anahtarları, bütçeler ve ölçüm |

## Oyun sanat stüdyosunun parçası

Bu, küçük bir oyun sanat stüdyosu gibi çalışan beş skill'den biri. Her biri tek başına çalışır. Birlikte, oyunun deposunda üç dosyayı (`docs/art-bible.md`, bir tema token dosyası, `docs/asset-manifest.json`) ve hangi dosyanın kime ait olduğunu ve neyin her zaman size geri döneceğini belirleyen tek bir protokolü, `references/studio-protocol.md`, paylaşırlar. Önce sanat yönetmenini çalıştırın; diğerleri onun dosyalarını okur. Diğerleri: [Oyun Sanat Yönetmeni](../game-art-director/), [Oyun Arayüz Geliştiricisi](../game-ui-implementer/), [Oyun 2D Varlık Atölyesi](../game-2d-asset-forge/), [Oyun 3D Hattı](../game-3d-pipeline/).

## Dosyalar

```text
SKILL.md                                 Skill: pipeline tespiti, teşhis, standartlar, inşa adımları, doğrulama, kalite kapısı
references/juice-recipes.md              Shake, hit-stop, flash, squash, parçacıklar
references/shader-recipes.md             Motor başına shader'lar
references/postfx-and-budgets.md         Post-processing, kalite ayarları, bütçeler, kare hızı bağımsızlığı
references/studio-protocol.md            Beş stüdyo skill'inin ortak dosyası
scripts/validate_manifest.py             Manifest doğrulayıcı
tr/                                      Bu skill'in Türkçe sürümü (kurulum için bunu kullanın)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/oyun-teknik-sanatcisi/` klasörüne (ya da tek bir oyunun deposundaki `.claude/skills/` içine) kopyalayın. İngilizce sürüm için bunun yerine bu klasörü `~/.claude/skills/game-tech-artist/` konumuna kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` klasörünü (içinde `SKILL.md`, `references/` ve `scripts/` olacak şekilde) zip'leyin ve Skills bölümünden yükleyin.

Yalnızca bir dil kurun, ikisini birden değil. Aynı skill'in iki sürümü aynı istekler için birbiriyle yarışır.

## Örnek istekler

- "Vuruşlar zayıf hissettiriyor. Dövüşü daha juicy yap."
- "Düşmanlar ölünce dissolve efekti ekle."
- "Sahneye atmosfer lazım: sis ve hafif bir color grading, bir de düşük kalite seçeneği olsun."

## Durum

Sürüm 0.1, Aralık 2026. TypeScript tarifleri tip denetiminden geçti; shake, yay ve zamanlama davranışı çalıştırıldı (30 ve 144 fps'te aynı sönüm). Tüm Godot shader'ları derlendi ve GDScript, Godot 4.7.2'de çalıştı. Unity HLSL ve C# kodu, PixiJS filtresinin çalışma zamanı davranışı ve Three.js shader yamasının çalışma zamanı davranışı çalıştırılmadı. Resmi bir değerlendirme setiyle test edilmedi ve oyun sanatçıları tarafından incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
