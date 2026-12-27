# Oyun 2D Varlık Atölyesi (Claude Skill)

Claude'un oyuna hazır 2D sanatı iki modda üretmesini sağlayan bir Claude skill'i: kodla çizilip bir sonraki çalıştırmada oyunda canlı (piksel buffer'ları, Canvas, SVG) ya da Midjourney, FLUX, Imagen veya ComfyUI için kilitli İngilizce prompt'lar artı yükleme, dilimleme, pivot ve animasyon koduyla hazırlanmış; PNG gelene kadar prosedürel bir yedek çalışır.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış pratiklerden ve motor belgelerinden yararlanılarak, Google Gemini ile hazırlanmış taslaklardan yola çıkılıp yapay zeka yardımıyla yazıldı. Hiçbir profesyonel oyun sanatçısı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Pixel art | Tek yoğunluk, nearest filtreleme, tam sayı ölçekleme, ton kaydırmalı rampalar, sel-out, temiz eğriler |
| Animasyon | Eylem başına kare sayıları ve beklemeler, pivotlar ve taban çizgileri, ikincil hareket |
| Prosedürel | ASCII pixel art'tan PNG'ye ya da çalışma zamanı dokularına (TypeScript, Godot), SVG ikonlar, yaylar |
| Harici üreticiler | Prompt yapısı, Midjourney V9, FLUX.2, Google modelleri, ComfyUI, temizlik, sanatçılar için özellik sayfaları |
| Bağlantı | Phaser 4, PixiJS 8, Godot 4, Unity 2D için yedekli yükleyiciler; atlaslar; manifest girdileri |

## Oyun sanat stüdyosunun parçası

Bu, küçük bir oyun sanat stüdyosu gibi çalışan beş skill'den biridir. Her biri tek başına çalışır. Birlikte, oyunun deposunda üç dosyayı (`docs/art-bible.md`, bir tema token dosyası, `docs/asset-manifest.json`) ve hangi dosyanın kime ait olduğunu ve neyin her zaman size geri geldiğini söyleyen tek bir protokolü, `references/studio-protocol.md` dosyasını paylaşırlar. Önce sanat yönetmenini çalıştırın; diğerleri onun dosyalarını okur. Diğerleri: [Oyun Sanat Yönetmeni](../game-art-director/), [Oyun Arayüz Geliştiricisi](../game-ui-implementer/), [Oyun 3D Hattı](../game-3d-pipeline/), [Oyun Teknik Sanatçısı](../game-tech-artist/).

## Dosyalar

```text
SKILL.md                                 The skill: modes, craft standards, prompt rules, wiring, verification, quality gate
references/pixel-and-2d-craft.md         Ramps, mixels, lines, readability, animation principles, sheets, isometric
references/procedural-2d-recipes.md      ASCII sprites, runtime textures, SVG icons, procedural characters, tiles
references/external-image-prompts.md     Generator notes (checked December 2026), cleanup, rights and disclosure
references/atlas-and-animation.md        Fallback loaders per engine, atlases, manifest example
references/studio-protocol.md            Shared by all five studio skills
scripts/ascii_to_png.py                  ASCII pixel art to PNG frames and sprite strips (standard library only)
scripts/validate_manifest.py             Manifest validator
tr/                                      Bu skill'in Türkçe sürümü (kurulum için bunu kullanın)
```

## Kurulum

**Claude Code:** bu klasörü `~/.claude/skills/game-2d-asset-forge/` konumuna (ya da tek bir oyunun deposundaki `.claude/skills/` içine) kopyalayın. Türkçe sürüm için bunun yerine `tr/` klasörünün içeriğini `~/.claude/skills/oyun-2d-varlik-atolyesi/` konumuna kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** klasörü zip'leyin (içinde `SKILL.md`, `references/` ve `scripts/` olacak şekilde) ve Skills bölümünden yükleyin.

İki dili birden değil, yalnızca birini kurun. Aynı skill'in iki sürümü aynı istekler için birbiriyle yarışır.

## Örnek istekler

- "Oyuncu düz bir dikdörtgenden ibaret. Ona idle ve yürüme animasyonlu düzgün bir sprite ver."
- "Pixel stilimizde 6 envanter ikonu yap."
- "Üç düşman için Midjourney prompt'ları yaz ve PNG'leri oyuna bağla."

## Durum

Sürüm 0.1, Aralık 2026. `ascii_to_png.py` çalıştırıldı ve çıktısı incelendi. TypeScript tarifleri (Phaser 4 ve PixiJS 8 yükleyicileri dahil) tip denetiminden geçti. Godot tarifleri Godot 4.7.2'de, PNG hem eksikken hem mevcutken çalıştırıldı. Unity kodu derlenmedi ve hiçbir prompt bir üreticide denenmedi. Resmi bir değerlendirme setiyle test edilmedi ve oyun sanatçıları tarafından incelenmedi. Bu işi yapanlardan gelecek düzeltmelere açığız.

## Lisans

[MIT](LICENSE)
