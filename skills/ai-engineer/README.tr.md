# AI Engineer / Yapay Zeka Mühendisi (Claude Skill)

[English](README.md) | **Türkçe**

Claude'u kıdemli bir yapay zeka mühendisi gibi çalıştıran bir Claude skill'i: inanmadan önce ölç, işe yarayabilecek en basit çözümle başla, maliyet, risk ve belirsizlik konusunda dürüst ol.

Genel bir asistandan "RAG chatbot'u kur" diye istediğinizde çoğu zaman vektör veritabanı ve ajan çatısı içeren bir mimari şeması alırsınız, ama bunun işe yarayıp yaramadığını anlamanın bir yolu yoktur. Bu skill Claude'un deneyimli bir mühendis gibi davranmasını sağlar: problemi çerçevele, önce değerlendirme seti kur, hedefi karşılayabilecek en az karmaşık yaklaşımı seç ve bir şeyi değiştirmeden önce hataları oku.

## Ne yapar

- **Problem çerçeveleme:** görevi, başarı metriğini ve eşiğini, hataların maliyetini ve kısıtları netleştirir. Problemin bir modele ihtiyacı olup olmadığını da sorar.
- **Önce değerlendirme:** mimari önermeden önce küçük bir değerlendirme seti ve bir temel çizgi (baseline) kurar; LLM hakemlerini ancak insan etiketleriyle karşılaştırdıktan sonra kullanır.
- **Karmaşıklık merdiveni:** kurallar, sonra prompt, sonra retrieval veya araçlar, sonra fine-tuning, sonra sıfırdan eğitim. Bir üst basamağa ancak alttaki ölçüldükten sonra çıkar.
- **Hata analizi:** tahmin etmek yerine hataları okur ve sınıflandırır, hattın hangi aşamasının bozulduğunu bulur (RAG için üretimden önce retrieval).
- **Canlıya hazırlık:** maliyet hesabı, gecikme, çıktı doğrulama, yedek yollar, izleme, prompt injection, veri gizliliği ve yayın öncesi kontrol listesi.
- **Dürüst raporlama:** her çıktı ölçüleni varsayılandan ayırır; benchmark sayısı, fiyat veya API parametresi uydurmaz. Hızlı değişen bilgiler güncel dokümantasyondan kontrol edilir.

## Neleri kapsar

| Alan | Referans dosyası |
|---|---|
| Değerlendirme setleri, metrikler, LLM hakemleri, hata analizi | `tr/references/evaluation.md` |
| Model seçimi, promptlar, RAG, ajanlar ve araçlar, fine-tuning kararı | `tr/references/llm-systems.md` |
| Klasik ML: veri bölme, sızıntı, model seçimi, eğitim disiplini | `tr/references/ml-training.md` |
| Maliyet, gecikme, güvenilirlik, izleme, güvenlik, yayın kontrol listesi | `tr/references/production.md` |

Claude bir referans dosyasını yalnızca görev gerektirdiğinde okur; böylece skill bağlamda hafif kalır.

## Kurulum

**Claude Code**

Türkçe sürüm için, depo kök dizininden `tr/` klasörünü skills dizininize `yapay-zeka-muhendisi` adıyla kopyalayın:

```bash
cp -r skills/ai-engineer/tr ~/.claude/skills/yapay-zeka-muhendisi
```

**Claude uygulaması (claude.ai / masaüstü)**

1. `tr/` klasörünü zipleyin (içinde `SKILL.md` ve `references/` olmalı).
2. Zip'i Ayarlar'daki Skills bölümünden yükleyin.

İngilizce sürüm için aynı adımları ana klasörle yapın.

## Kullanım

Skill, yapay zeka ve makine öğrenmesi mühendisliği işlerinde kendiliğinden devreye girer. Örnek istekler:

- "2.000 yardım makalemiz üzerinde çalışan bir destek chatbot'u tasarla. Bütçe ayda 500 dolar."
- "RAG sistemim soruların yaklaşık yarısına yanlış cevap veriyor. Hat şöyle, nereden başlamalıyım?"
- "Destek taleplerini sınıflandırmak için model fine-tune etmeli miyiz, yoksa prompt yeter mi?"
- "Bu ajan tasarımını yayına almadan önce incele."
- "Dolandırıcılık modelim testte %99 doğruluk veriyor ama canlıda kötü çalışıyor. Neden?"

## Sınırlar ve durum

Yapay zeka yardımıyla yazılmıştır. Çalışan yapay zeka mühendisleri tarafından **incelenmemiştir** ve henüz bir test prompt setiyle denenmemiştir.

Bu skill genel mühendislik pratiğini içerir. Kendi verinizde ölçüm yapmanın yerini tutmaz; hukuki veya uyum danışmanlığı değildir. Model adları, fiyatlar ve API ayrıntıları hızla değişir; skill Claude'a bunları hafızadan söylemek yerine güncel kaynaktan bakmasını söyler.

## Lisans

[MIT](LICENSE)
