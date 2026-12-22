# Makine Öğrenmesi Mühendisi (Claude Skill)

Claude'u kıdemli bir makine öğrenmesi mühendisi gibi çalıştıran bir skill: neyin ne zaman tahmin edildiğini yazar, skoru övmeden önce sızıntı arar, önce basit bir temel çizgiyi geçer ve puanı bedeli olan bir karara çevirir.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Veri ve doğrulama | Etiket tanımı, sızıntı kontrolü, zamana ve gruba göre bölme, dengesizlik, küçük veri |
| Özellikler | Zamana doğru birleştirme, kayan pencereler, kodlama, eğitim ve servis uyumu, seçim |
| Modeller | Gradient boosting ayarı, zaman serisi tahmini, sıralama ve öneri, notebook'tan hatta geçiş |
| Kararlar | Metrikler, kalibrasyon, maliyete dayalı eşik, segmentler, açıklama, adalet, model kartı |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Deep Learning Engineer](../deep-learning-engineer/README.tr.md), [LLM & Generative AI Engineer](../llm-genai-engineer/README.tr.md), [MLOps & Production AI Engineer](../mlops-engineer/README.tr.md), [Data Engineer](../data-engineer/README.tr.md), [Data Scientist](../data-scientist/README.tr.md), [NLP Engineer](../nlp-engineer/README.tr.md), [Computer Vision Engineer](../computer-vision-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  data-and-validation.md       Etiketler, sızıntı, bölme, çapraz doğrulama, dengesizlik, küçük veri
  features.md                  Özellik fikirleri, zamana doğruluk, kodlama, seçim
  models-and-tuning.md         Boosting, zaman serisi, öneri sistemleri, proje kodu
  evaluation-and-decisions.md  Metrikler, kalibrasyon, eşikler, hata analizi, model kartı
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/makine-ogrenmesi-muhendisi/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/machine-learning-engineer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `makine-ogrenmesi-muhendisi` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Hangi müşterilerimiz ayrılmak üzere? Sipariş tablomuz burada."
- "Model testte %99 alıyor, canlıda işe yaramıyor. Nedenini bul."
- "Şube bazında önümüzdeki 14 günün satışını tahmin et ve ne kadar stok tutacağımı söyle."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. Python örnekleri scikit-learn 1.10 and pandas 3.1 ile çalıştırıldı. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
