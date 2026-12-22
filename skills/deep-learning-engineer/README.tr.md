# Derin Öğrenme Mühendisi (Claude Skill)

Claude'u kıdemli bir derin öğrenme mühendisi gibi çalıştıran bir skill: küçük ve doğrulanmış adımlarla kurar, uzun çalıştırmadan önce ağa tek batch ezberletir, bozuk eğitimi hızlı testlerle teşhis eder ve donanım istemeden önce bellek, süre ve maliyeti hesaplar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Eğitim | Eksiksiz PyTorch döngüsü, öğrenme oranı, ince ayar, düzenlileştirme, checkpoint |
| Hata ayıklama | Belirti tablosu, sessiz hatalar, NaN izleği, tekrarlanabilirlik |
| Performans | Bellek hesabı, bellek yetmemesi, profilleme, compile, DDP ve FSDP |
| Yayına alma | Gövdeler ve kayıplar, uyum testiyle ONNX, kuantizasyon, damıtma, gecikme |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Machine Learning Engineer](../machine-learning-engineer/README.tr.md), [LLM & Generative AI Engineer](../llm-genai-engineer/README.tr.md), [MLOps & Production AI Engineer](../mlops-engineer/README.tr.md), [Data Engineer](../data-engineer/README.tr.md), [Data Scientist](../data-scientist/README.tr.md), [NLP Engineer](../nlp-engineer/README.tr.md), [Computer Vision Engineer](../computer-vision-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  training-recipe.md               Referans döngü, öğrenme oranı, ince ayar, checkpoint, ayar
  debugging.md                     Belirtiler, sessiz hatalar, aletler, NaN, tekrarlanabilirlik
  performance-and-scaling.md       Bellek, darboğazlar, compile, birden çok GPU
  architectures-and-deployment.md  Model aileleri, kayıplar, dışa aktarma, küçültme, gecikme
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/derin-ogrenme-muhendisi/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/deep-learning-engineer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `derin-ogrenme-muhendisi` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Loss'um 2.000 adımdan sonra NaN oluyor. Önce neye bakmalıyım?"
- "Bu model 24 GB kartta eğitilir mi, ne kadar sürer?"
- "PyTorch eğitim döngümü incele."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. Eğitim döngüsü ve ONNX aktarımı PyTorch 2.16 ile, yalnızca CPU'da çalıştırıldı. GPU'da ya da birden çok GPU'da hiçbir şey çalıştırılmadı. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
