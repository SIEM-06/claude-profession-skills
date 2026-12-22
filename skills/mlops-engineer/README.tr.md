# MLOps ve Canlı Yapay Zeka Mühendisi (Claude Skill)

Claude'u kıdemli bir MLOps mühendisi gibi çalıştıran bir skill: güvenli olan en küçük kurulumu seçer, her tahmini izlenebilir yapar, denenmiş geri alma yoluyla aşama aşama yayınlar ve sağlıklı görünürken yanılan modelleri yakalar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Hatlar ve yayın | Sürümleme, registry, CI/CD, yayın kapıları, shadow, canary, geri alma |
| Sunum | Toplu ya da çevrimiçi, FastAPI servisi, kapasite hesabı, Kubernetes, GPU, maliyet |
| İzleme | Geç gelen etiketler, kayma, alarmlar, yeniden eğitim, olay inceleme |
| LLM işletme ve yönetişim | Yayın birimi, izler, maliyet sınırları, güvenlik, kayıtlar, mevzuat |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Machine Learning Engineer](../machine-learning-engineer/README.tr.md), [Deep Learning Engineer](../deep-learning-engineer/README.tr.md), [LLM & Generative AI Engineer](../llm-genai-engineer/README.tr.md), [Data Engineer](../data-engineer/README.tr.md), [Data Scientist](../data-scientist/README.tr.md), [NLP Engineer](../nlp-engineer/README.tr.md), [Computer Vision Engineer](../computer-vision-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  pipelines-and-release.md      Sürümleme, testler, kapılar, registry, yayın, geri alma
  serving-and-reliability.md    Sunum biçimleri, servis kodu, kapasite, arıza, maliyet
  monitoring-and-retraining.md  Sinyaller, kayma, alarmlar, yeniden eğitim, inceleme
  llmops-and-governance.md      Canlıda LLM uygulamaları, güvenlik, denetim, mevzuat
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/mlops-muhendisi/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/mlops-engineer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `mlops-muhendisi` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Bu notebook'u nasıl canlıya alırım?"
- "Model ekimde kötüleşti, kimse fark etmedi. Bizi ne uyarmalıydı?"
- "Dolandırıcılık modelimiz için otomatik geri almalı bir yayın süreci tasarla."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. Kapı, kayma, registry ve servis örnekleri çalıştırıldı (MLflow 3.19, FastAPI). Kubernetes ya da bulut yayını denenmedi. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
