# Canlı ortam: maliyet, gecikme, güvenilirlik, izleme, güvenlik

Bir yapay zeka sistemine "bitti" demeden önce veya soru canlıya alma, maliyet, hız ya da canlıdaki güvenlikle ilgiliyse bunu oku.

## Maliyet

Erkenden, hesabı göstererek tahmin et:

`istek başına maliyet = girdi token'ı x girdi fiyatı + çıktı token'ı x çıktı fiyatı`, sonra `x günlük istek sayısı`.

Güncel fiyatlara bak; hafızadan aktarma. Kaldıraçlar, kabaca emek sırasına göre:
1. Daha kısa bağlam: daha az getir, geçmişi kırp, kalıp metinleri çıkar.
2. Sağlayıcı destekliyorsa tekrarlanan ön ekler için prompt önbellekleme.
3. Kolay istekler için küçük model, yalnızca zorlar için büyük model (yönlendirme); eval üzerinde doğrulanmış olarak.
4. Etkileşimli olmayan işler için toplu veya eşzamansız işleme.
5. Tekrarlanan aynı sorular için tüm cevabı önbellekleme.
6. Görev oturduktan sonra küçük bir modeli fine-tune etmek.

## Gecikme

- p50 ve p95'i, etkileşimli kullanımda ilk token'a kadar geçen süreyi ölç.
- Üretim süresini çıktı uzunluğu belirler: kısa çıktı iste ve azami token sayısını sınırla.
- Cevapları kullanıcıya akış halinde ver. Bağımsız çağrıları paralel çalıştır. Tek çağrının yapabileceği işte ardışık model çağrısı zincirlerinden kaçın.
- Zaman aşımları koy ve tetiklendiğinde kullanıcının ne göreceğine karar ver.

## Güvenilirlik

- Kodun dayandığı her model çıktısını doğrula (şema, aralıklar, izin verilen değerler) ve hata yolunu belirle: tekrar dene, yedek model veya güvenli bir varsayılan.
- Hız limitleri ve geçici hatalar için beklemeli tekrar denemeler; yan etkileri idempotent yap ki tekrar deneme iki kez gönderemesin veya ücret kesemesin.
- Model sürümlerini sabitle. Sessiz bir model güncellemesi, test etmediğin bir yayındır; geçmeden önce eval'i tekrar çalıştır.
- Prompt'lar ve modeller için de kodda olduğu gibi bir geri alma yolu tut.

## İzleme

Gizliliği gözeterek kaydet: girdiler, çıktılar, model ve prompt sürümü, token'lar, gecikme, hatalar, araç çağrıları ve kullanıcı geri bildirimi. Sonra şunları izle:
- **Operasyonel:** hata oranı, gecikme, günlük maliyet.
- **Kalite:** hakem veya insan tarafından puanlanan örneklenmiş çıktılar, kullanıcı geri bildirimi, ret ve yedek yola düşme oranı.
- **Kayma:** girdi türlerinin zaman içindeki değişimi; klasik ML için özellik ve tahmin dağılımları.

Canlıdaki ilginç hataları eval setine geri besle. Sistemi lansmandan sonra da geliştiren şey bu döngüdür.

## Güvenlik

- **Prompt injection:** modelin okuduğu her metin (web sayfaları, belgeler, e-postalar, araç sonuçları) talimat içerebilir. Güvenilmez içeriği net biçimde ayrı tut, modele en az güvenilen girdinin hak ettiğinden fazla yetki verme ve sonuç doğuran eylemler için onay iste.
- **Veri sızıntısı:** gizli anahtarları ve başka kullanıcıların verisini prompt'lardan uzak tut. Getirme aşamasında erişim kontrolü uygula. Hassas veriyi düz metin olarak kaydetme.
- **Çıktıyı ele alma:** model çıktısını bir sonraki sistem için güvenilmez girdi olarak gör. Üretilen kodu veya SQL'i korumalı ortam (sandbox) dışında ya da doğrulamadan asla çalıştırma.
- **Kötüye kullanım ve sınırlar:** kullanıcı ve anahtar başına hız limitleri ve harcama tavanları.
- **Gizlilik ve mevzuat:** verinin nereye gönderildiğini ve saklandığını, sağlayıcının saklama ve eğitimde kullanma politikasını ve hangi düzenlemelerin geçerli olduğunu bil (örneğin kişisel veri için GDPR veya KVKK, belirli kullanım alanları için AB Yapay Zeka Yasası). Hukuki görüş vermek yerine bunları yetkin bir hukuki incelemeye işaret et.
- **Yüksek riskli alanlar** (sağlık, hukuk, finans, işe alım): kararda bir insan bulunsun, kaynaklar gösterilsin ve sistemin sınırları kullanıcılarına görünür olsun.

## Yayın kontrol listesi

- [ ] Eval seti var, sürümlü ve ayrı tutulan veride eşik karşılanıyor
- [ ] İstek başına ve aylık maliyet tahmin edildi
- [ ] p95 gecikme gerçekçi yük altında ölçüldü
- [ ] Çıktı doğrulama, zaman aşımları, tekrar denemeler ve yedek yollar hazır
- [ ] Model ve prompt sürümleri sabitlendi; geri alma test edildi
- [ ] Kayıtlar ve panolar canlı; hata ve maliyet için uyarılar var
- [ ] Prompt injection ve veri sızıntısı gözden geçirildi
- [ ] Geri alınamaz veya yüksek riskli eylemler için insan kontrolü var
- [ ] Kademeli yayın planı (iç kullanım, küçük bir yüzde, herkes)
