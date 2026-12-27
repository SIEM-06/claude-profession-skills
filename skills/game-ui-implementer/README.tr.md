# Oyun Arayüz Geliştiricisi (Claude Skill)

Claude'un oyun arayüzlerini doğrudan çalışan oyunun içine kurmasını sağlayan bir Claude skill'i: HUD'lar, menüler, envanterler, diyaloglar, tooltip'ler. Stilini yalnızca projenin token'larından alır; her kontrol durumu, klavye ve gamepad gezinmesi, güvenli alanlar, ölçekleme ve çeviriye hazır metinle birlikte gelir ve gerçek oyun durumuna bağlanır.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan ve motor belgelerinden yararlanılarak, Google Gemini ile hazırlanan taslaklardan yola çıkıp yapay zekâ desteğiyle yazıldı. Hiçbir profesyonel oyun sanatçısı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Arayüz türleri | Çatışma ve ortam HUD'u, menüler ve ayarlar, envanter ve dükkânlar, diyalog, diegetik ekranlar |
| Zanaat | Bir bakışta okunurluk, tabular rakamlar, eksiksiz durum matrisi, focus kuralları, yetişme barları, arayüz hareketi |
| Motorlar | DOM ve CSS, Canvas, Phaser, PixiJS, Godot Control ve Theme, Unity UI Toolkit ve uGUI |
| Erişilebilirlik | Arayüz ölçeği, altyazılar, tuş atama, azaltılmış hareket, renkten bağımsız işaretler, güvenli alanlar, Türkçe büyük/küçük harf |

## Oyun sanat stüdyosunun parçası

Bu, küçük bir oyun sanat stüdyosu gibi çalışan beş skill'den biridir. Her biri tek başına çalışır. Birlikte, oyunun deposunda üç dosyayı (`docs/art-bible.md`, bir tema token dosyası, `docs/asset-manifest.json`) ve hangi dosyanın kime ait olduğunu ve neyin her zaman size geri döndüğünü söyleyen tek bir protokolü, `references/studio-protocol.md` dosyasını paylaşırlar. Önce sanat yönetmenini çalıştırın; diğerleri onun dosyalarını okur. Diğerleri: [Oyun Sanat Yönetmeni](../game-art-director/), [Oyun 2D Varlık Atölyesi](../game-2d-asset-forge/), [Oyun 3D Hattı](../game-3d-pipeline/), [Oyun Teknik Sanatçısı](../game-tech-artist/).

## Dosyalar

```text
SKILL.md                                 Skill'in kendisi: ne okunur, arayüz türleri, standartlar, inşa adımları, doğrulama, kalite kapısı
references/ui-recipes.md                 Web, Godot ve Unity için yetişme kaynak barı ve tüm durumlara sahip buton; hasar sayıları
references/accessibility-and-input.md    Varsayılan erişilebilirlik ayarları, girdi mimarisi, focus kuralları, güvenli alanlar, çeviri
references/studio-protocol.md            Beş stüdyo skill'inin ortak dosyası
scripts/validate_manifest.py             Manifest doğrulayıcı
tr/                                      Bu skill'in Türkçe sürümü (kurulum için bunu kullanın)
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/oyun-arayuz-gelistiricisi/` klasörüne (ya da tek bir oyunun deposundaki `.claude/skills/` içine) kopyalayın. İngilizce sürüm için bunun yerine bu klasörü `~/.claude/skills/game-ui-implementer/` klasörüne kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` klasörünü (içinde `SKILL.md`, `references/` ve `scripts/` olacak şekilde) zip'leyin ve Skills bölümünden yükleyin.

İki dili birden değil, tek bir dili kurun. Aynı skill'in iki sürümü aynı istekler için birbiriyle yarışır.

## Örnek istekler

- "HUD'a bir can barı ve cephane sayacı ekle."
- "Duraklatma menüsünü gamepad ile çalışır hale getir."
- "Envanter bir web sitesi gibi duruyor. Oyunun bir parçası gibi hissettir."

## Durum

Sürüm 0.1, Aralık 2026. TypeScript kaynak barının tip denetimi yapıldı ve davranışı çalıştırıldı (hasar ve iyileşme yetişmesi). GDScript kaynak barı Godot 4.7.2'de çalıştı. CSS, USS ve C# tarifleri çalıştırılmadı. Resmi bir değerlendirme setine karşı test edilmedi ve oyun sanatçıları tarafından incelenmedi. Bu işi yapan kişilerden gelecek düzeltmelere açığız.

## Lisans

[MIT](LICENSE)
