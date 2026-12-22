# LLM ve Üretken Yapay Zeka Mühendisi (Claude Skill)

Claude'u kıdemli bir LLM ve üretken yapay zeka mühendisi gibi çalıştıran bir skill: kalite çıtasını gerçek örneklerle koyar, modeli güvenilmeyen bir bileşen sayar, prompt'u rastgele yazmak yerine aşama aşama teşhis eder ve her isteğin maliyetini hesaplar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Bağlam ve RAG | Prompt yapısı, structured output, karma arama, yeniden sıralama, kaynak gösterme, arama metrikleri |
| Ajanlar ve araçlar | İş akışı mı ajan mı, araç tasarımı, sınırlı ajan döngüsü, onaylar, MCP |
| Değerlendirme ve güvenlik | Değerlendirme setleri, güvenilir hakem model, prompt injection, korumalar |
| Modeller ve maliyet | Model seçimi, LoRA, SFT ve DPO, açık ağırlık sunumu, maliyet ve gecikme |
| Medya | Görsel, video ve ses hatları, kalite kontrolü, haklar |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Machine Learning Engineer](../machine-learning-engineer/README.tr.md), [Deep Learning Engineer](../deep-learning-engineer/README.tr.md), [MLOps & Production AI Engineer](../mlops-engineer/README.tr.md), [Data Engineer](../data-engineer/README.tr.md), [Data Scientist](../data-scientist/README.tr.md), [NLP Engineer](../nlp-engineer/README.tr.md), [Computer Vision Engineer](../computer-vision-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  context-and-rag.md            Prompt, bağlam bütçesi, arama, aramayı ölçme
  agents-and-tools.md           Kalıplar, araçlar, ajan döngüsü, izinler, MCP
  evals-and-safety.md           Değerlendirme setleri, hakemler, tehditler, korumalar
  models-tuning-and-serving.md  Model seçimi, ince ayar, sunum, maliyet
  media-generation.md           Görsel, video, konuşma, kalite, haklar
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/llm-uretken-yz-muhendisi/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/llm-genai-engineer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `llm-uretken-yz-muhendisi` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Destek botumuz iade kuralı uyduruyor. Düzelt."
- "Modele ince ayar mı yapalım, 3.000 PDF'imiz üzerinde RAG mi kuralım?"
- "Kaliteyi düşürmeden token faturamızı yarıya indir."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. Sıra birleştirme ve ajan döngüsü örnekleri çalıştırıldı; ince ayar örneği TRL 1.20 ile küçücük bir modelde çalıştırıldı. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
