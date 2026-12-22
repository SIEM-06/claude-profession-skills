# Bilgisayarlı Görü Mühendisi (Claude Skill)

Claude'u kıdemli bir bilgisayarlı görü mühendisi gibi çalıştıran bir skill: ağ seçmeden önce hedefin görünüp görünmeyeceğini hesaplar, soruyu yanıtlayan en basit görevi seçer, kareye değil sahaya göre böler ve kamerayı sistemin parçası sayar.

English: [README.md](README.md)

> **Uzman incelemesinden geçmedi.** Bu skill, yayımlanmış uygulamalardan yararlanılarak yapay zeka yardımıyla yazıldı. Alanın çalışan hiçbir uzmanı tarafından incelenmedi.

## Ne yapar

| Alan | Örnekler |
|---|---|
| Görüntüler ve veri | Çözünürlük hesabı, ışık, toplama, etiketleme kuralları, veri artırma |
| Görevler | Tespit, bölütleme, küçük nesne, kusur, takip, sayım, ölçüm |
| Değerlendirme | IoU, mAP, eşikler, olay metrikleri, hata analizi, sahada kabul |
| Yayına alma ve OCR | Canlı video, uç cihaz, kamera sağlığı, belgeler, lisanslar |

## Yapay zeka uzmanlarının parçası

Bu skill, koleksiyondaki sekiz yapay zeka uzmanlığından biridir. Her biri tek başına çalışır. Birlikte kurulduklarında her birinin açıklaması, hangi durumda komşusunun daha uygun olduğunu söyler; Claude da doğru olanı seçer. Diğerleri: [AI Engineer](../ai-engineer/README.tr.md), [Machine Learning Engineer](../machine-learning-engineer/README.tr.md), [Deep Learning Engineer](../deep-learning-engineer/README.tr.md), [LLM & Generative AI Engineer](../llm-genai-engineer/README.tr.md), [MLOps & Production AI Engineer](../mlops-engineer/README.tr.md), [Data Engineer](../data-engineer/README.tr.md), [Data Scientist](../data-scientist/README.tr.md), [NLP Engineer](../nlp-engineer/README.tr.md). Sistemin türü henüz belli değilse başlangıç noktası, genel bakışlı AI Engineer skill'idir.

## Dosyalar

```text
SKILL.md        İngilizce skill: yöntem, varsayılanlar, standartlar, teslimler, kalite kapısı, sınırlar
references/     İngilizce referanslar
tr/SKILL.md     Türkçe skill
tr/references/
  images-and-data.md                  Görünürlük, ışık, toplama, etiketler, bölme, artırma
  detection-segmentation-tracking.md  Seçim ve eğitim, küçük nesne, kusur, sayım, poz
  evaluation.md                       Metrikler, eşikler, olaylar, hata türleri, kabul
  deployment-and-ocr.md               Video akışı, uç cihaz, kamera sağlığı, OCR, lisanslar
```

## Kurulum

**Claude Code:** Türkçe sürüm için `tr/` klasörünün içeriğini `~/.claude/skills/bilgisayarli-goru-muhendisi/` altına kopyalayın. İngilizce sürüm için bu klasörü `~/.claude/skills/computer-vision-engineer/` altına kopyalayın.

**Claude uygulaması (claude.ai veya masaüstü):** `tr/` içeriğini `bilgisayarli-goru-muhendisi` adlı bir klasöre koyup zipleyin (`SKILL.md` ve `references/` klasörün içinde) ve Skills bölümünden yükleyin.

İki dili birden değil birini kurun. Aynı skill'in iki sürümü aynı istekler için yarışır.

## Örnek istekler

- "Videoda bu çizgiyi geçen arabaları say."
- "0,3 mm'lik çiziği görmek için hangi kamera gerekir?"
- "Bende çalışıyor, sahada çalışmıyor."

## Kaynaklar

Skill bir yöntem öğretir, eserleri kopyalamaz. Rakamlar ve sürüme bağlı ayrıntılar çabuk eskir, yeniden kontrol edilmelidir. Yazarken açılan kaynaklar ve ek okuma listesi için [README.md](README.md) dosyasına bakın.

## Durum

Sürüm 0.1, Aralık 2026. Python örnekleri torchvision ve OpenCV 5.1 ile, sentetik görüntüler ve yerel bir video dosyasıyla çalıştırıldı. Canlı kamera ya da uç cihaz denenmedi. Metin, yapay zeka eleştirmenleri (Claude Opus 5.6, Claude Fable 5.2 ve Gemini Neon 4) tarafından üç turda eleştirilip düzeltildi. Resmî bir test setiyle sınanmadı ve uzmanlarca incelenmedi. Bu işi yapan kişilerden gelecek düzeltmeler memnuniyetle karşılanır.

## Lisans

[MIT](LICENSE)
