# Veri Mühendisi (Claude Skill)

Claude'u kıdemli bir veri mühendisi gibi çalıştıran bir skill: veriyi kimin kullandığından başlar, her tablonun tanesini yazar, her yüklemeyi yeniden çalıştırılabilir yapar, yalnızca kodu değil veriyi test eder ve tutmayan sayıları satırına kadar açıklar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Veri alma | Yeniden denemeli API, CDC, dosya, olay, Airflow 3, backfill |
| Modelleme ve SQL | Katmanlar, yıldız şema, geçmiş, SQL tuzakları, dbt incremental ve microbatch |
| Kalite | Testler, sözleşmeler, mutabakat, olaylar, hassas veri |
| Performans ve platformlar | Sorgu planı, bölümler, Spark, platform seçimi, maliyet |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Machine Learning Engineer](../machine-learning-engineer/README.tr.md), [Deep Learning Engineer](../deep-learning-engineer/README.tr.md), [LLM & Generative AI Engineer](../llm-genai-engineer/README.tr.md), [MLOps & Production AI Engineer](../mlops-engineer/README.tr.md), [Data Scientist](../data-scientist/README.tr.md), [NLP Engineer](../nlp-engineer/README.tr.md), [Computer Vision Engineer](../computer-vision-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  ingestion-and-orchestration.md  Değişikliği yakalama, API, akış, zamanlama, backfill
  modelling-and-sql.md            Katmanlar, yıldız şema, geçmiş, SQL kalıpları, dbt
  quality-and-operations.md       Testler, mutabakat, sözleşmeler, olaylar, mahremiyet
  performance-and-platforms.md    Yavaş sorgu, dosyalar, Spark, platformlar, maliyet
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/veri-muhendisi/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/data-engineer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `veri-muhendisi` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Finansla pano farklı ciro gösteriyor. Nedenini bul."
- "Bu API'yi her gece PostgreSQL veritabanımıza al."
- "Bu sorgu 40 dakika sürüyor. Hızlandır."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. SQL DuckDB'de, dbt modelleri DuckDB üzerinde dbt 1.12 ile çalıştırıldı, Airflow örneği Airflow 3.4 ile yüklendi. Başka veritabanı ve ambarlar denenmedi. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
