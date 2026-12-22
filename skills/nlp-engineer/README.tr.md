# Doğal Dil İşleme (NLP) Mühendisi (Claude Skill)

Claude'u kıdemli bir NLP mühendisi gibi çalıştıran bir skill: etiketleri iki kişi aynı kararı verecek gibi tanımlar, model seçmeden önce metni okur, her seferinde basit bir temel çizgi çalıştırır ve metin Türkçe olunca neyin bozulduğunu bilir.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Veri ve etiketleme | Etiket şeması, kılavuz, uyuşma, LLM ile etiketleme, sızıntısız bölme |
| Sınıflandırma ve çıkarma | TF-IDF temel çizgisi, ince ayarlı kodlayıcı, NER, doğrulanan alanlar, güven |
| Arama ve konular | Karma arama, embedding, sıralama metrikleri, tekrarlar, temalar |
| Türkçe ve diğer diller | Noktalı ve noktasız i, ekler, kelime içi olumsuzluk, tutarlar, IBAN, test seti |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Machine Learning Engineer](../machine-learning-engineer/README.tr.md), [Deep Learning Engineer](../deep-learning-engineer/README.tr.md), [LLM & Generative AI Engineer](../llm-genai-engineer/README.tr.md), [MLOps & Production AI Engineer](../mlops-engineer/README.tr.md), [Data Engineer](../data-engineer/README.tr.md), [Data Scientist](../data-scientist/README.tr.md), [Computer Vision Engineer](../computer-vision-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  data-and-annotation.md            Etiketler, kılavuz, uyuşma, bölme, kişisel veri
  classification-and-extraction.md  Temel çizgi, kodlayıcılar, varlıklar, alanlar, güven
  search-and-similarity.md          Arama, embedding, metrikler, tekrarlar, konular
  multilingual-and-turkish.md       Birkaç dil ve derinlemesine Türkçe
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/dogal-dil-isleme-muhendisi/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/nlp-engineer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `dogal-dil-isleme-muhendisi` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Bu destek e-postalarını doğru ekibe yönlendir."
- "Bu mesajlardan sipariş numarasını, tarihi ve tutarı çek."
- "Türkçe aramamız "ISPARTA" için hiçbir şey bulmuyor."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. Python örnekleri scikit-learn 1.10 ve transformers 5.27 ile, kodlayıcı eğitimi rastgele küçücük bir modelle çalıştırıldı. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
