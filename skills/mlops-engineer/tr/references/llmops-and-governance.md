# Canlıda LLM uygulamaları, güvenlik ve yönetişim

Dil modeli üzerine kurulu bir uygulamayı işletirken ya da erişim, denetim ve mevzuat önemliyse oku.

## 1. LLM uygulamalarında farklı olan

| Klasik model | LLM uygulaması |
|---|---|
| Sürüm = model dosyası | Sürüm = prompt + model kimliği + parametreler + araçlar + indeks + korumalar, **tek yayın** olarak |
| Çağrı başına sabit maliyet | Maliyet token'a göre değişir; tek döngü medyanın yüz katı tutabilir |
| Sayısal metrik | Kod kontrolü, hakem model ve insanla değerlendirme |
| Güncellemeyi sen yönetirsin | Sağlayıcı modeli değiştirir ve emekli eder |
| Kötü girdi kötü skor verir | Kötü girdi bir **işlem** tetikleyebilir |

**Yayın birimi:**

```yaml
release: support-assistant-2.7.0
prompt: prompts/support/answer.md@4f2c1e9
model: <provider model id, pinned>
params: {max_output_tokens: 800}
tools: [search_kb@3, get_order@2]
index: kb-2026-01-14            # build id, with embedding model
evals: {suite: support-v9, passed: 188, total: 200, critical_failures: 0}
rollback_to: support-assistant-2.6.3
```

**Prompt için CI:** prompt, araç ya da modeldeki her değişiklikte küçük ve hızlı değerlendirme seti; yayından önce tam set. Çıktı değişken olduğundan kapıyı toleranslı geçme oranına ve birkaç kez çalıştırılan kritik sette sıfır hataya bağla. Değerlendirme maliyetini bütçele, değişiklik okunabilsin diye sonuçları vaka bazında sakla.

## 2. İzler (trace)

Kullanıcı isteği başına bir iz, adım başına (arama, model çağrısı, araç, koruma) bir span: sürümler, model, giren, çıkan ve önbellekten gelen token, maliyet, gecikme, ilk token'a kadar süre, durum, getirilen kimlikler, araç adı, nihai sonuç. Araçların destekliyorsa üretken yapay zeka için OpenTelemetry kurallarını tercih et; böylece sağlayıcı değiştirebilirsin. Bu kurallar hâlâ gelişiyor, durumuna bak.

İçerik hassastır: prompt ve yanıtı yalnızca bir amaçla sakla, önce maskele, kimin okuyabildiğini kısıtla, takvimle sil. Yukarıdaki metrikler daha uzun tutulabilir.

**Pano:** çözülen iş başına maliyet, gecikme yüzdelikleri, hata ve yeniden deneme oranı, yedek oranı, biçim hatası, boş arama, ret oranı, olumsuz oy, insana devir, rastgele örnekte hakem skoru.

## 3. Güvenilirlik ve maliyet denetimi

- Kullanıcı, müşteri, gün ve istek başına sınır (token, adım). Yalnızca aylık toplamda değil harcama hızında da alarm ver.
- Sağlayıcı sınırları: kuyruğa al ya da yük at, retry-after değerine uy, toplu işi canlı kotadan uzak tut.
- Büyük tasarruflar: prompt önbelleği, çıktı ve düşünme sınırı, kolay isteği küçük modele yönlendirme, bekleyebilen işte batch arayüzü. Önbellek isabet oranını diğer metrikler gibi izle. Ayrıntılar `llm-uretken-yz-muhendisi` skill'inde.
- Kendi barındırdığın model: kapasiteyi gecikme sınırında saniyedeki token ile planla, kuyruk uzunluğuna ve ilk token süresine göre ölçekle, sürekli batch'leme yapan çıkarım motoru kullan.
- Yedek olarak ikinci sağlayıcı ya da model: **kendi prompt'u ve değerlendirme sonucu** olmalı, yoksa yedeğin kendisi yeni olaydır.
- Yazma yapan her araç için bir kapatma düğmesi, bütün özellik için bir tane daha.
- Her model emeklilik tarihi için takvim kaydı.

## 4. ML sisteminin güvenliği

- Model dosyaları kod çalıştırabilir: yalnızca kendi registry'nden yükle, güvenli biçimleri tercih et, tara, hash ya da imzayı doğrula.
- Eğitim, yayın ve sunum için ayrı hesaplar. Sunum hesabı registry'ye yazamaz.
- Notebook'ta canlı veri: maskeli ya da süreli, erişimi kayıtlı.
- Uçlar: kimlik doğrulama, hız sınırı, girdi boyutu sınırı. Açık çıkarım uçları ve notebook sunucuları saatler içinde bulunur.
- Bağımlılıkları ve temel imajları sabitle, tara.
- Kullanıcıların etkileyebildiği eğitim verisi zehirlenebilir: tek kaynağın ağırlığını sınırla, ani büyümeyi izle.
- **Arama:** çağıranın müşteri ve belge haklarını arama sorgusunun içinde uygula. Prompt, modelin zaten aldığını gizleyemez.
- **Araçlar:** kullanıcı metnini, belgeleri ve araç sonuçlarını güvenilmez say. Araçları ortak yönetici anahtarıyla değil çağıran kullanıcının haklarıyla çalıştır, argümanları kodda kontrol et, geri alınamayanı bir insan onaylasın.
- **Model sağlayıcıları:** müşteri verisi göndermeden önce saklama ve eğitim koşullarına bak, sırları ve kişisel veriyi önce çıkar, sistemin hangi adreslere ulaşabildiğini kısıtla.

## 5. Kayıtlar

Her canlı model için: sahip, amaç, risk sınıfı, veri kaynakları ve hukuki dayanak, model kartı, alt gruplarla değerlendirme, onaylayan, yayın geçmişi, izleme, olay geçmişi, emeklilik planı. Üretebildiğini hattan üret; elle yazılan kayıt bayatlar.

**Değiştirmek ya da emekli etmek:** tüketicileri erişim kayıtlarından listele, duyur, paralel çalıştır, durdur, modeli ve kayıtları denetimin istediği süre sakla, artık durmaması gereken veriyi sil.

## 6. Mevzuat

Kurallar ülkeye, sektöre ve kullanıma bağlıdır. Hukuki durumu hafızadan söyleme: konuyu adlandır, güncel resmi metne bak, kararı hukukçuya gönder.

- **AB Yapay Zeka Yasası:** yükümlülük kullanıma göredir (yasak, yüksek riskli, şeffaflık, genel amaçlı modeller). Yüksek riskli sistemlerin tarihleri 2026 değişiklikleriyle ("Digital Omnibus") ertelendi; ikincil kaynaklar bağımsız sistemler için 2 Aralık 2027, ürüne gömülü yüksek riskli sistemler için 2 Ağustos 2028 veriyor. Plan yapmadan önce AB Resmi Gazetesi'nden doğrula.
- **Veri koruma** (GDPR, Türkiye'de KVKK ve diğerleri): hukuki dayanak, en aza indirme, eğitim seti ve kayıtlar dahil silme, otomatik karar, yurt dışına aktarım.
- **Sektör kuralları:** bankacılıkta model riski yönetimi, tıbbi cihaz kuralları, ürün güvenliği gibi.

Hepsinde işe yarayan: izlenebilirlik, itiraz etmeye vakti ve yetkisi olan insan denetimi, belgelenmiş değerlendirme, kayıt ve olay yönetimi.
