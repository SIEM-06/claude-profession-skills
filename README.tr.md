# Claude Profession Skills (Meslek Skill'leri)

[English](README.md) | **Türkçe**

Her meslek için bir tane olmak üzere, büyüyen bir Claude skill koleksiyonu. Her skill, Claude'un o alanın deneyimli bir uzmanı gibi çalışmasını sağlar: bir profesyonelin soracağı bilgileri sorar, alanın yöntemini izler, sınırları konusunda dürüst davranır ve kullanıma hazır iş teslim eder.

Hedef, her meslek için profesyonel düzeyde bir skill. Yenileri düzenli olarak ekleniyor.

> [!IMPORTANT]
> **Durum: erken taslaklar, uzman incelemesinden geçmedi.** Bu skill'ler yapay zeka yardımıyla yazıldı. Hiçbiri kendi alanının bir uzmanı tarafından incelenmedi ve hiçbiri henüz resmî bir test prompt setiyle denenmedi. Çıktılarını profesyonel tavsiye olarak değil, iyi yapılandırılmış bir başlangıç noktası olarak değerlendirin. Bu işleri yapan kişilerden gelecek inceleme ve düzeltmeler memnuniyetle karşılanır.

## Skill'ler

| Skill | Meslek | Ne yapar | Diller |
|---|---|---|---|
| [**AI Engineer**](skills/ai-engineer/) | Yapay zeka / ML mühendisliği | Problemi çerçeveler, önce değerlendirme seti kurar, hedefi karşılayabilecek en basit yaklaşımı seçer ve ölçüleni varsayılandan ayırarak raporlar. RAG, ajanlar, fine-tuning kararı, klasik ML ve canlıya hazırlığı kapsar. | [EN](skills/ai-engineer/README.md) · [TR](skills/ai-engineer/README.tr.md) |
| [**AI Designer**](skills/ai-designer/) | Yapay zeka ürün tasarımı ve üretken tasarım | Yapay zeka ürün deneyimlerini (chatbot, copilot, ajan) eksiksiz durum tabloları ve otonomi kurallarıyla tasarlar, üretken araçlarla üretimi yeniden kullanılabilir prompt sistemleriyle yönetir ve mevcut işleri eleştirir. | [EN](skills/ai-designer/README.md) · [TR](skills/ai-designer/README.tr.md) |
| [**HR Partner**](skills/hr-partner/) | İnsan kaynakları | İşe alım, performans, çalışan ilişkileri, ücret ve politika. Hukuki açıdan hassas tavsiye vermeden önce çalışanın hangi ülkede çalıştığını sorar; hiçbir ülkenin iş hukukunu varsaymaz. | [EN](skills/hr-partner/README.md) · [TR](skills/hr-partner/README.tr.md) |
| [**Bedside**](skills/bedside-doctor/) | Tıp | Sağlık sorularını bir hekimin yöntemiyle ele alır: önce triyaj, odaklı öykü, "en olası" ve "atlanmaması gereken" ayrımı, net bir plan ve açık bir güvenlik ağı. | [EN](skills/bedside-doctor/README.md) · [TR](skills/bedside-doctor/README.tr.md) |

> [!WARNING]
> **Bedside (doktor skill'i): hiçbir hekim tarafından incelenmedi.** Hekim olmayan biri tarafından yapay zeka yardımıyla yazıldı ve klinik olarak doğrulanmadı. Tıbbi cihaz değildir, tanı koymaz, tedavi etmez; doktorun, eczacının veya acil servisin yerini tutmaz. Acil durumda bulunduğunuz ülkenin acil numarasını arayın (Türkiye'de 112). Kullanmadan önce [Yasal uyarı](skills/bedside-doctor/DISCLAIMER.tr.md) metnini okuyun.

HR Partner skill'i genel rehberlik verir, hukuki danışmanlık değildir. Hukuki sonucu olan kararları yetkin bir yerel danışmana kontrol ettirin.

## Skill'lerin ortak yanları

- **Bilgi değil yöntem.** Her skill Claude'a bir uzmanın nasıl çalıştığını öğretir (ne sorulur, hangi sırayla, ne asla atlanmaz); ezberden okunacak bir liste vermez.
- **Belirsizlik konusunda dürüst.** Hızlı değişen veya ülkeye göre değişen bilgiler (ilaç dozları, yasal rakamlar, model fiyatları) kaynağından kontrol edilir ya da "doğrulanacak" diye işaretlenir; hafızadan kesinmiş gibi söylenmez.
- **Kullanılabilir çıktı.** Seçenek listeleri yerine eksiksiz belgeler, planlar ve öneriler.
- **Net sınırlar.** Her skill neyi yapmayacağını ve ne zaman bir insan uzmana gidilmesi gerektiğini söyler.
- **Bağlamda hafif.** Kısa bir `SKILL.md` ve Claude'un yalnızca gerektiğinde okuduğu `references/` dosyaları.
- **İngilizce ve Türkçe.** Her skill'in `tr/` altında eksiksiz bir Türkçe sürümü var.

## Kurulum

Her skill kendi başına eksiksiz bir klasördür. Yalnızca istediklerinizi kurun.

**Claude Code eklentisi (tek komut, dört skill'in hepsini kurar)**

```text
/plugin install profession-skills --marketplace SIEM-06/claude-profession-skills
```

Ya da marketplace'i bir kez ekleyip oradan kurun: `/plugin marketplace add SIEM-06/claude-profession-skills`, ardından `/plugin install profession-skills@siem-skills`. Aynı marketplace diğer skill'lerimi de listeler: `fresh-code`, `prompt-engineer` ve `turkish-law`.

**Claude Code (elle kopyalama)**

```bash
git clone https://github.com/SIEM-06/claude-profession-skills.git
cd claude-profession-skills

# Türkçe sürümler (istediklerinizi seçin)
cp -r skills/ai-engineer/tr    ~/.claude/skills/yapay-zeka-muhendisi
cp -r skills/ai-designer/tr    ~/.claude/skills/ai-designer
cp -r skills/hr-partner/tr     ~/.claude/skills/ik-uzmani
cp -r skills/bedside-doctor/tr ~/.claude/skills/bedside-doktor
```

İngilizce sürümler için `tr/` yerine skill'in ana klasörünü kopyalayın (ayrıntılar [İngilizce README](README.md) içinde).

**Claude uygulaması (claude.ai / masaüstü)**

1. Skill'in `tr/` klasörünü, `SKILL.md` ve `references/` içinde olacak şekilde zipleyin.
2. Zip'i Ayarlar'daki Skills bölümünden yükleyin.

## Depo yapısı

```text
.claude-plugin/             Eklenti tanımı ve marketplace dosyası (Claude Code)
skills/
  <skill-id>/              Her meslek için, skill kimliğiyle adlandırılmış bir klasör
    SKILL.md               Skill'in kendisi (İngilizce)
    references/            İhtiyaç olduğunda okunan ayrıntılı rehberler
    tr/                    Eksiksiz Türkçe sürüm (SKILL.md + references/)
    README.md              Skill ne yapar, nasıl kurulur, sınırları neler
    README.tr.md           Aynısının Türkçesi
CONTRIBUTING.md            Yeni meslek ekleme veya mevcut olanı düzeltme rehberi
LICENSE                    MIT
```

## Katkı

En değerli iki katkı türü:

- **Uzman incelemesi.** Bu alanlardan birinde çalışıyorsanız ve yanlış, eksik ya da güvensiz bir şey görürseniz lütfen bir issue veya pull request açın. Ülkeye özgü düzeltmeler özellikle değerlidir.
- **Yeni meslekler.** Klasör yapısı ve yeni bir skill'in karşılaması gereken kontrol listesi için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bakın.

## Lisans

[MIT](LICENSE). Lisans skill metinlerini kapsar; tıbbi, hukuki veya mesleki doğruluk dahil hiçbir garanti vermez.
