# Veri Bilimci (Claude Skill)

Claude'u kıdemli bir veri bilimci gibi çalıştıran bir skill: hangi kararın açık olduğunu sorar, onu değiştirebilecek kanıtı seçer, deneyleri kendini kandırmadan tasarlayıp okur ve yanıtın ne kadar kesin olduğunu sade sözlerle söyler.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Keşif ve metrikler | Veriyle ilk saat, metrik sözleşmesi, huni, kohort, sayının neden oynadığı |
| Deneyler | A/B testi planı, örneklem büyüklüğü, oran kontrolü, aralıklar, yaygın tuzaklar |
| Nedensel sorular | Deneysiz tasarımlar ve varsayımları, regresyon, test seçimi |
| Anlatım | Önce yanıt, belirsizliği anlatmak, grafikler, zor konuşmalar |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Machine Learning Engineer](../machine-learning-engineer/README.tr.md), [Deep Learning Engineer](../deep-learning-engineer/README.tr.md), [LLM & Generative AI Engineer](../llm-genai-engineer/README.tr.md), [MLOps & Production AI Engineer](../mlops-engineer/README.tr.md), [Data Engineer](../data-engineer/README.tr.md), [NLP Engineer](../nlp-engineer/README.tr.md), [Computer Vision Engineer](../computer-vision-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  exploration-and-metrics.md  İlk bakış, metrikler, huniler, kohortlar, düşüşler, segmentler
  experiments.md              Plandan karara A/B testleri
  causal-and-statistics.md    Nedensel tasarımlar, regresyon, testler, küçük sayılar
  communication.md            Yapı, belirsizlik, grafikler, dinleyenler
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/veri-bilimci/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/data-scientist/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `veri-bilimci` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Nisan kampanyası gerçekten işe yaradı mı?"
- "Bu A/B testini ne kadar çalıştırmalıyız?"
- "Satışlar geçen ay %12 düştü. Nedenini söyle."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. Python örnekleri SciPy, pandas 3.1, and statsmodels 0.15 ile çalıştırıldı. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
