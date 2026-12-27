# Oyun 3D Hattı (Claude Skill)

Claude'a canlı sahnede render edilen 3D (stilize prop'lar, kalibre edilmiş materyaller, eksiksiz bir ışık düzeni) kurduran ve Meshy, Tripo, Rodin ya da Blender'dan gelen dış GLB modellerini doğru boyutta, yere basarak, öne bakarak, dosya gelene kadar da yerinde prosedürel bir yedek modelle sahneye oturtan bir hat işleten bir Claude skill'i.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalar ve motor dokümantasyonu temel alınarak, Google Gemini ile hazırlanmış taslaklardan yola çıkılıp yapay zekâ desteğiyle yazıldı. Hiçbir profesyonel oyun sanatçısı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Kurallar | Three.js, Godot 4, Unity ve glTF için yukarı ve ileri yön, el yönü (handedness) ve birimler |
| Ölçek ve pivotlar | 1 birim = 1 m, referans boylar, alt orta pivotlar |
| Materyal ve ışık | Materyal sınıfına göre roughness ve metalness, key, renkli fill ve rim, gölge bias'ı, tone mapping |
| Dış modeller | Text-to-3D ve image-to-3D prompt'ları, Meshy API parametreleri (Aralık 2026'da kontrol edildi), temizlik |
| Hat | Three.js, Godot ve Unity için normalleştiren yükleyiciler, gltf-transform, performans bütçeleri, instancing |

## Oyun sanat stüdyosunun parçası

Bu, küçük bir oyun sanat stüdyosu gibi birlikte çalışan beş skill'den biridir. Her biri tek başına da çalışır. Birlikte kullanıldıklarında oyunun deposundaki üç dosyayı (`docs/art-bible.md`, bir tema token dosyası, `docs/asset-manifest.json`) ve hangi dosyanın kime ait olduğunu, neyin her zaman size geri döndüğünü belirleyen tek bir protokolü, `references/studio-protocol.md` dosyasını ortak kullanırlar. Önce sanat yönetmenini çalıştırın; diğerleri onun dosyalarını okur. Diğerleri: [Oyun Sanat Yönetmeni](../game-art-director/), [Oyun Arayüz Geliştiricisi](../game-ui-implementer/), [Oyun 2D Varlık Atölyesi](../game-2d-asset-forge/), [Oyun Teknik Sanatçısı](../game-tech-artist/).

## Dosyalar

```text
SKILL.md                                 Skill'in kendisi: kurallar, ölçek, modelleme, materyaller, ışık, dış modeller, performans, kalite kapısı
references/glb-pipeline.md               Motor başına normalleştiren ve yedeğe düşen yükleyiciler, sık görülen belirtiler ve çözümleri
references/text-to-3d.md                 Prompt kuralları, Meshy parametreleri, şablonlar, üretim sonrası kontrol listesi
references/materials-and-lighting.md     Motor başına ışık düzenleri ve materyaller, bütçeler, instancing
references/studio-protocol.md            Beş stüdyo skill'inin ortak dosyası
scripts/validate_manifest.py             Manifest doğrulayıcı
tr/                                      Bu skill'in Türkçe sürümü (kurulum için bunu kullanın)
```

## Kurulum

**Claude Code:** `tr/` klasörünün içeriğini `~/.claude/skills/oyun-3d-hatti/` içine (ya da tek bir oyunun deposunda `.claude/skills/` altına) kopyalayın. İngilizce sürüm için bunun yerine bu klasörü `~/.claude/skills/game-3d-pipeline/` içine kopyalayın.

**Claude uygulaması (claude.ai ya da masaüstü):** `tr/` klasörünü (içinde `SKILL.md`, `references/` ve `scripts/` olacak şekilde) zip'leyin ve Skills bölümünden yükleyin.

Tek bir dil kurun, ikisini birden değil. Aynı skill'in iki sürümü aynı istekler için birbiriyle yarışır.

## Örnek istekler

- "Modelim minicik ve havada duruyor geliyor. İçe aktarmayı düzelt."
- "Sahne düz görünüyor. Düzgünce ışıklandır."
- "Stilize bir fıçı için Meshy prompt'u yaz ve yükleyiciyi kur."

## Durum

Sürüm 0.1, Aralık 2026. Three.js kodu three r188'e karşı tip denetiminden geçti ve normalleştirici bir test modelinde çalıştırıldı (1.8 m'ye ölçeklendi, taban y = 0'da). Godot yükleyicisi Godot 4.7.2'de yedekle birlikte çalıştı. Unity kodu derlenmedi, hiçbir sahne render edilmedi ve hiçbir Meshy isteği gönderilmedi. Resmî bir değerlendirme setine karşı test edilmedi, oyun sanatçıları tarafından da incelenmedi. Bu işi yapanlardan gelecek düzeltmelere açığız.

## Lisans

[MIT](LICENSE)
