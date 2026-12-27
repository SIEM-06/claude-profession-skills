# Claude Profession Skills (Meslek Skill'leri)

[English](README.md) | **Türkçe**

Her meslek için bir tane olmak üzere, büyüyen bir Claude skill koleksiyonu. Her skill, Claude'un o alanın deneyimli bir uzmanı gibi çalışmasını sağlar: bir profesyonelin soracağı bilgileri sorar, alanın yöntemini izler, sınırları konusunda dürüst davranır ve kullanıma hazır iş teslim eder.

Hedef, her meslek için profesyonel düzeyde bir skill. Yenileri düzenli olarak ekleniyor.

> [!IMPORTANT]
> **Durum: erken taslaklar, uzman incelemesinden geçmedi.** Bu skill'ler yapay zeka yardımıyla yazıldı. Hiçbiri kendi alanının bir uzmanı tarafından incelenmedi ve hiçbiri henüz resmî bir test prompt setiyle denenmedi. Sekiz yapay zeka uzmanlığında ve beş oyun sanat stüdyosu skill'inde kod örneklerinin çoğu çalıştırıldı ya da tip denetiminden geçirildi; neyin çalıştırılıp neyin çalıştırılmadığı her birinin README dosyasında yazıyor. Çıktılarını profesyonel tavsiye olarak değil, iyi yapılandırılmış bir başlangıç noktası olarak değerlendirin. Bu işleri yapan kişilerden gelecek inceleme ve düzeltmeler memnuniyetle karşılanır.

## Skill'ler

| Skill | Meslek | Ne yapar | Diller |
|---|---|---|---|
| [**AI Engineer**](skills/ai-engineer/) | Yapay zeka / ML mühendisliği | Problemi çerçeveler, önce değerlendirme seti kurar, hedefi karşılayabilecek en basit yaklaşımı seçer ve ölçüleni varsayılandan ayırarak raporlar. RAG, ajanlar, fine-tuning kararı, klasik ML ve canlıya hazırlığı kapsar. | [EN](skills/ai-engineer/README.md) · [TR](skills/ai-engineer/README.tr.md) |
| [**Machine Learning Engineer**](skills/machine-learning-engineer/) | Makine öğrenmesi | Neyin ne zaman tahmin edildiğini netleştirir, sızıntı arar, önce basit bir temel çizgiyi geçer ve puanı bedeli olan bir karara çevirir. Tablolar, zaman serisi, sıralama. | [EN](skills/machine-learning-engineer/README.md) · [TR](skills/machine-learning-engineer/README.tr.md) |
| [**Deep Learning Engineer**](skills/deep-learning-engineer/) | Derin öğrenme | Ağları küçük doğrulanmış adımlarla eğitir, bozuk çalıştırmayı hızlı testlerle teşhis eder, önce belleği ve maliyeti hesaplar, sonra ölçekler, dışa aktarır ve küçültür. PyTorch. | [EN](skills/deep-learning-engineer/README.md) · [TR](skills/deep-learning-engineer/README.tr.md) |
| [**LLM & Generative AI Engineer**](skills/llm-genai-engineer/) | LLM ve üretken yapay zeka | RAG, ajan, ince ayar ve medya hatlarını önce değerlendirme setiyle, güvenliği kodda sağlayarak ve her isteğin maliyetini hesaplayarak kurar. | [EN](skills/llm-genai-engineer/README.md) · [TR](skills/llm-genai-engineer/README.tr.md) |
| [**MLOps & Production AI Engineer**](skills/mlops-engineer/) | MLOps ve canlı yapay zeka | Modelleri ve LLM uygulamalarını yayın kapıları, canary, denenmiş geri alma, sessiz bozulmayı yakalayan izleme ve denetimli maliyetle canlıya alır. | [EN](skills/mlops-engineer/README.md) · [TR](skills/mlops-engineer/README.tr.md) |
| [**Data Engineer**](skills/data-engineer/) | Veri mühendisliği | Güvenle yeniden çalıştırılabilen hatlar ve ambarlar kurar, verinin kendisini test eder, tutmayan sayıları satırına kadar açıklar. SQL, dbt, Airflow, Spark. | [EN](skills/data-engineer/README.md) · [TR](skills/data-engineer/README.tr.md) |
| [**Data Scientist**](skills/data-scientist/) | Veri bilimi | Sorunun arkasındaki kararı bulur, deney tasarlar ve okur, nedeni tesadüften ayırır ve yanıtın ne kadar kesin olduğunu açıkça söyler. | [EN](skills/data-scientist/README.md) · [TR](skills/data-scientist/README.tr.md) |
| [**NLP Engineer**](skills/nlp-engineer/) | Doğal dil işleme | Gerçek ve dağınık metni net etiketlerden ve bir temel çizgiden başlayarak sınıflandırır, bilgi çıkarır ve arar. Türkçeyi derinlemesine ele alır. | [EN](skills/nlp-engineer/README.md) · [TR](skills/nlp-engineer/README.tr.md) |
| [**Computer Vision Engineer**](skills/computer-vision-engineer/) | Bilgisayarlı görü | Ağ seçmeden önce hedefin görünüp görünmeyeceğini hesaplar; gerçek kameraya dayanan tespit, takip, kusur, OCR ve canlı video. | [EN](skills/computer-vision-engineer/README.md) · [TR](skills/computer-vision-engineer/README.tr.md) |
| [**AI Designer**](skills/ai-designer/) | Yapay zeka ürün tasarımı ve üretken tasarım | Yapay zeka ürün deneyimlerini (chatbot, copilot, ajan) eksiksiz durum tabloları ve otonomi kurallarıyla tasarlar, üretken araçlarla üretimi yeniden kullanılabilir prompt sistemleriyle yönetir ve mevcut işleri eleştirir. | [EN](skills/ai-designer/README.md) · [TR](skills/ai-designer/README.tr.md) |
| [**HR Partner**](skills/hr-partner/) | İnsan kaynakları | İşe alım, performans, çalışan ilişkileri, ücret ve politika. Hukuki açıdan hassas tavsiye vermeden önce çalışanın hangi ülkede çalıştığını sorar; hiçbir ülkenin iş hukukunu varsaymaz. | [EN](skills/hr-partner/README.md) · [TR](skills/hr-partner/README.tr.md) |
| [**Bedside**](skills/bedside-doctor/) | Tıp | Sağlık sorularını bir hekimin yöntemiyle ele alır: önce triyaj, odaklı öykü, "en olası" ve "atlanmaması gereken" ayrımı, net bir plan ve açık bir güvenlik ağı. | [EN](skills/bedside-doctor/README.md) · [TR](skills/bedside-doctor/README.tr.md) |
| [**General Manager**](skills/general-manager/) | Genel müdürlük | İşi ve rakamlarını öğrenir, reçeteden önce teşhis koyar, karar notuyla tek bir seçenek önerir, sahibi ve bütçesi olan az sayıda hedef koyar ve başkalarının ya da ajanların işini bir kalite çıtasına göre inceler. | [EN](skills/general-manager/README.md) · [TR](skills/general-manager/README.tr.md) |
| [**General Coordinator**](skills/general-coordinator/) | Genel koordinasyon / chief of staff | Her talebi bitti tanımı ve tarihiyle tek bir sahibe yönlendirir, toplantı ritmini yürütür, karar günlüğünü ve eylem listesini tutar ve bütün projeleri tek bir dürüst durum sayfasında toplar. | [EN](skills/general-coordinator/README.md) · [TR](skills/general-coordinator/README.tr.md) |
| [**Project Coordinator**](skills/project-coordinator/) | Proje koordinasyonu | Proje tanımını yazar, işi parçalar, takvimi tahminlerden ve bağımlılıklardan kurar, doğrulanmış teslimatları izler, riskleri ve değişiklik taleplerini yönetir ve iki dakikalık durum raporları yazar. | [EN](skills/project-coordinator/README.md) · [TR](skills/project-coordinator/README.tr.md) |
| [**Marketing Manager**](skills/marketing-manager/) | Pazarlama | İş hedefinden ve müşteriden başlar, herhangi bir kanaldan önce hedefi ve konumu seçer, mesaj evini kurar, bütçeyi paylaştırır, uzmanlara brief verir ve işletmenin ne kazandığını raporlar. | [EN](skills/marketing-manager/README.md) · [TR](skills/marketing-manager/README.tr.md) |
| [**Social Media Manager**](skills/social-media-manager/) | Organik sosyal medya | Her platforma bir iş verir, içerik sütunlarını ve sürdürülebilir bir takvim kurar, platforma özgü gönderi ve senaryolar yazar, yanıtları, şikâyetleri ve krizleri yönetir ve her hafta rakamlardan öğrenir. | [EN](skills/social-media-manager/README.md) · [TR](skills/social-media-manager/README.tr.md) |
| [**Advertising Manager**](skills/advertising-manager/) | Ücretli medya | Önce birim ekonomisini hesaplar, yayından önce ölçümü kurar, hesap yapısını sade tutar, kreatif testleri planlar, bir ritimle ve kurallarla optimize eder ve onay olmadan harcamayı asla değiştirmez. | [EN](skills/advertising-manager/README.md) · [TR](skills/advertising-manager/README.tr.md) |
| [**Finance Manager**](skills/finance-manager/) | Finans ve muhasebe | Kayıtları temiz tutar ve dönemi zamanında kapatır, nakdi 13 hafta ileriye tahmin eder, etkene dayalı bütçe kurar, karardan önce birim ekonomisini hesaplar ve her varsayımı görünür, mutabık rakamlar raporlar. | [EN](skills/finance-manager/README.md) · [TR](skills/finance-manager/README.tr.md) |
| [**Sales Manager**](skills/sales-manager/) | Satış | Kime satılacağına karar verir, görüşmeleri dürüstçe başlatır, sunmadan önce keşfeder, her fırsatı alıcıyla yazılı bir plan üzerinden yürütür, satış hattını doğru tutar ve kanıttan tahmin yapar. | [EN](skills/sales-manager/README.md) · [TR](skills/sales-manager/README.tr.md) |
| [**Customer Support Manager**](skills/customer-support-manager/) | Müşteri desteği | Önce asıl soruyu yanıtlar, etki ve aciliyete göre önceliklendirir, yeniden üretilebilir bir dosyayla üst seviyeye aktarır, tekrarlanan her yanıtı bir kez yazıya döker, kaliteyi ölçer ve temasları düzeltmeye çevirir. | [EN](skills/customer-support-manager/README.md) · [TR](skills/customer-support-manager/README.tr.md) |
| [**Software Developer**](skills/software-developer/) | Yazılım geliştirme | Yazmadan önce kod tabanını okur, işe yarayan en küçük değişikliği yapar, testlerini birlikte yazar, çalıştırarak kanıtlar ve neyin doğrulanıp neyin doğrulanmadığını dürüstçe raporlar. | [EN](skills/software-developer/README.md) · [TR](skills/software-developer/README.tr.md) |
| [**Game Art Director**](skills/game-art-director/) | Oyun sanat yönetimi | Ölçülebilir görsel kuralları (değer katmanları, tek ışık, tek projeksiyon, piksel ızgarası, tipografi, yasaklı kalıplar) sabitler ve oyunun içe aktardığı dosyalara yazar: art bible, tema token'ları, varlık manifesti, görsel ve 3D üreticiler için stil bloğu. Renk eşliğini ve kontrastı bir script ile denetler. | [EN](skills/game-art-director/README.md) · [TR](skills/game-art-director/README.tr.md) |
| [**Game UI Implementer**](skills/game-ui-implementer/) | Oyun arayüzü | HUD, menü ve envanterleri token'lardan, çalışan oyunun içine kurar: her kontrol durumu, gamepad ve klavye gezinmesi, güvenli alanlar, ölçekleme ve çeviriye hazır metin. | [EN](skills/game-ui-implementer/README.md) · [TR](skills/game-ui-implementer/README.tr.md) |
| [**Game 2D Asset Forge**](skills/game-2d-asset-forge/) | 2D ve pixel art | Sprite, tile ve ikonları bir sonraki çalıştırmada görünecek şekilde kodla çizer ya da Midjourney, FLUX ve ComfyUI promptlarını, bırakılan PNG'yi çalıştıran yükleyicilerle birlikte yazar; dosya gelene kadar yedek görsel çalışır. | [EN](skills/game-2d-asset-forge/README.md) · [TR](skills/game-2d-asset-forge/README.tr.md) |
| [**Game 3D Pipeline**](skills/game-3d-pipeline/) | 3D sanat ve hat | Sahnede stilize 3D, kalibre materyaller ve düzgün bir ışık düzeni kurar; Meshy, Tripo ya da Blender'dan gelen GLB modelleri doğru ölçek, pivot ve yönle içe aktarır. | [EN](skills/game-3d-pipeline/README.md) · [TR](skills/game-3d-pipeline/README.tr.md) |
| [**Game Tech Artist**](skills/game-tech-artist/) | Teknik sanat | Tam motor ve pipeline'a göre shader, VFX, post-processing ve oyun hissi (trauma sarsıntısı, hit-stop, hit flash, squash and stretch); gerçek olaylara bağlı ve kare bütçesi içinde. | [EN](skills/game-tech-artist/README.md) · [TR](skills/game-tech-artist/README.tr.md) |

> [!WARNING]
> **Bedside (doktor skill'i): hiçbir hekim tarafından incelenmedi.** Hekim olmayan biri tarafından yapay zeka yardımıyla yazıldı ve klinik olarak doğrulanmadı. Tıbbi cihaz değildir, tanı koymaz, tedavi etmez; doktorun, eczacının veya acil servisin yerini tutmaz. Acil durumda bulunduğunuz ülkenin acil numarasını arayın (Türkiye'de 112). Kullanmadan önce [Yasal uyarı](skills/bedside-doctor/DISCLAIMER.tr.md) metnini okuyun.

HR Partner skill'i genel rehberlik verir, hukuki danışmanlık değildir. Hukuki sonucu olan kararları yetkin bir yerel danışmana kontrol ettirin. Aynısı Finance Manager (finansal, vergisel ya da yatırım danışmanlığı değildir), Sales Manager ve Customer Support Manager (sözleşmeler, tüketici hakları ya da kişisel veriler konusunda hukuki danışmanlık vermez) için de geçerlidir.

## Yapay zeka uzmanları: sekiz alan ve bir genel mühendis

AI Engineer genel bakıştır: bir sorunun yapay zekaya ihtiyacı olup olmadığına ve hangi türün uyduğuna karar verir. Sekiz uzmanın her biri tek alanda derine iner. Her açıklama hangi durumda komşusunun daha uygun olduğunu söyler; birkaçı kuruluyken Claude aralarından seçebilir.

| Soru | Skill |
|---|---|
| Buna yapay zeka gerekir mi, hangi tür? | AI Engineer |
| Tablolara ve geçmişe göre ne olacak? | Machine Learning Engineer |
| Ağım neden öğrenmiyor, nasıl ölçeklerim? | Deep Learning Engineer |
| Bu sohbet botunu, RAG sistemini ya da ajanı nasıl kurarım? | LLM & Generative AI Engineer |
| Nasıl canlıya çıkar ve sağlıklı kalır? | MLOps & Production AI Engineer |
| Veri oraya doğru ve zamanında nasıl gelir? | Data Engineer |
| İşe yaradı mı, sayı neden oynadı? | Data Scientist |
| Bu metinler ne diyor? | NLP Engineer |
| Bu resimde ya da videoda ne var? | Computer Vision Engineer |

## Ofis: ekip olarak çalışan on rol

Skill'lerden onu, bir ajan ekibi olarak birlikte kullanılmak üzere tasarlanmış ofis rolleridir: yönü belirleyen ve işleri inceleyen bir Genel Müdür, bütün projeleri uyum içinde tutan bir Genel Koordinatör, proje başına bir Proje Koordinatörü, bir Sosyal Medya Müdürü ile bir Reklam Müdürünü yönlendiren bir Pazarlama Müdürü, bir Finans Müdürü, bir Satış Müdürü, bir Müşteri Destek Müdürü ve bir Yazılım Geliştirici.

```text
Sahip (insan; para, insanlar, hukuki konular ve dışarıya çıkan her şeyde son söz onda)
└─ Genel Müdür
   ├─ Genel Koordinatör
   │  └─ Proje Koordinatörü
   ├─ Pazarlama Müdürü
   │  ├─ Sosyal Medya Müdürü
   │  └─ Reklam Müdürü
   ├─ Finans Müdürü
   ├─ Satış Müdürü
   ├─ Müşteri Destek Müdürü
   └─ Yazılım Geliştirici
```

Her biri sıradan bir skill olarak tek başına çalışır. Onları ekip yapan, her rolün taşıdığı ortak bir dosyadır: `references/team-protocol.md`. Brief'in nasıl alınacağını, işi alt ajanlara dağıtmanın ne zaman karşılığını verip ne zaman vermediğini, bir brief şablonunu, dönen işin nasıl inceleneceğini, geçmeden hiçbir şeyin çıkmadığı kalite kapısını, yukarıya nasıl rapor verileceğini ve her zaman insan sahibine giden konuları (harcama, yayımlama, silme, hukuki olan her şey) anlatır. [HR Partner](skills/hr-partner/) skill'i de insanlarla ilgili konularda aynı ofise uyar.

## Oyun sanat stüdyosu: beş rol, tek art bible

Skill'lerden beşi, her motorda (Godot, Unity, Three.js, Phaser, PixiJS, Canvas) ve her stilde (pixel art, izometrik, low-poly, korku, terminal arayüzü) çalışan küçük bir sanat departmanıdır. Önce sanat yönetmeni çalışır ve oyunun deposuna üç dosya yazar; diğer dördü bunları okur, böylece stil bir kez anlatılır ve her ekran, sprite, model ve efekt ona uyar.

```text
Game Art Director  ->  docs/art-bible.md  +  tema token dosyası (kod)  +  docs/asset-manifest.json
                            |
        ┌───────────────────┼────────────────────┬───────────────────┐
  Game UI Implementer  Game 2D Asset Forge  Game 3D Pipeline  Game Tech Artist
  menü, HUD            sprite, tile         model, ışık       shader, VFX, his
```

Ortak dosyaları `references/studio-protocol.md`: hangi dosya kimin, manifest şeması, bir rolün diğerinden nasıl değişiklik isteyeceği ve neyin her zaman size döneceği (üretici kredisi harcamak, lisanslar, kendi çiziminizin değiştirilmesi, yapay zeka beyanı). Her biri tek başına da çalışır. Kod tarifleri tip denetiminden geçirildi (three.js r188, PixiJS 8, Phaser 4 ile TypeScript) ya da çalıştırıldı (Python; GDScript ve shader'lar Godot 4.7.2'de); neyin çalıştırılmadığı her README'de yazıyor.

## Skill'lerin ortak yanları

- **Bilgi değil yöntem.** Her skill Claude'a bir uzmanın nasıl çalıştığını öğretir (ne sorulur, hangi sırayla, ne asla atlanmaz); ezberden okunacak bir liste vermez.
- **Belirsizlik konusunda dürüst.** Hızlı değişen veya ülkeye göre değişen bilgiler (ilaç dozları, yasal rakamlar, model fiyatları) kaynağından kontrol edilir ya da "doğrulanacak" diye işaretlenir; hafızadan kesinmiş gibi söylenmez.
- **Kullanılabilir çıktı.** Seçenek listeleri yerine eksiksiz belgeler, planlar ve öneriler.
- **Net sınırlar.** Her skill neyi yapmayacağını ve ne zaman bir insan uzmana gidilmesi gerektiğini söyler.
- **Bağlamda hafif.** Kısa bir `SKILL.md` ve Claude'un yalnızca gerektiğinde okuduğu `references/` dosyaları.
- **İngilizce ve Türkçe.** Her skill'in `tr/` altında eksiksiz bir Türkçe sürümü var.

## Kurulum

Her skill kendi başına eksiksiz bir klasördür. Yalnızca istediklerinizi kurun.

**Claude Code eklentisi (tek komut, yirmi yedi skill'in hepsini kurar)**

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

# yapay zeka uzmanları
cp -r skills/machine-learning-engineer/tr ~/.claude/skills/makine-ogrenmesi-muhendisi
cp -r skills/deep-learning-engineer/tr ~/.claude/skills/derin-ogrenme-muhendisi
cp -r skills/llm-genai-engineer/tr ~/.claude/skills/llm-uretken-yz-muhendisi
cp -r skills/mlops-engineer/tr ~/.claude/skills/mlops-muhendisi
cp -r skills/data-engineer/tr ~/.claude/skills/veri-muhendisi
cp -r skills/data-scientist/tr ~/.claude/skills/veri-bilimci
cp -r skills/nlp-engineer/tr ~/.claude/skills/dogal-dil-isleme-muhendisi
cp -r skills/computer-vision-engineer/tr ~/.claude/skills/bilgisayarli-goru-muhendisi

# ofis rolleri
cp -r skills/general-manager/tr      ~/.claude/skills/genel-mudur
cp -r skills/general-coordinator/tr  ~/.claude/skills/genel-koordinator
cp -r skills/project-coordinator/tr  ~/.claude/skills/proje-koordinatoru
cp -r skills/marketing-manager/tr    ~/.claude/skills/pazarlama-muduru
cp -r skills/social-media-manager/tr ~/.claude/skills/sosyal-medya-muduru
cp -r skills/advertising-manager/tr  ~/.claude/skills/reklam-muduru
cp -r skills/finance-manager/tr      ~/.claude/skills/finans-muduru
cp -r skills/sales-manager/tr        ~/.claude/skills/satis-muduru
cp -r skills/customer-support-manager/tr ~/.claude/skills/musteri-destek-muduru
cp -r skills/software-developer/tr   ~/.claude/skills/yazilim-gelistirici

# oyun sanat stüdyosu
cp -r skills/game-art-director/tr   ~/.claude/skills/oyun-sanat-yonetmeni
cp -r skills/game-ui-implementer/tr ~/.claude/skills/oyun-arayuz-gelistiricisi
cp -r skills/game-2d-asset-forge/tr ~/.claude/skills/oyun-2d-varlik-atolyesi
cp -r skills/game-3d-pipeline/tr    ~/.claude/skills/oyun-3d-hatti
cp -r skills/game-tech-artist/tr    ~/.claude/skills/oyun-teknik-sanatcisi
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
