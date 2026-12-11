# LLM sistemleri: prompt, RAG, ajanlar, fine-tuning

Büyük dil modeli üzerine kurulu herhangi bir şeyi tasarlarken veya hata ayıklarken bunu oku.

## Model seçimi

- Geliştirmeye erişebildiğin en yetenekli modelle başla; böylece hatalar modelin zayıflığından değil yaklaşımdan kaynaklanır. Kaliteye ulaşınca aynı eval üzerinde daha küçük ve ucuz modelleri dene, geçen en ucuzunu tut.
- Kararı herkese açık sıralamalara göre değil, kendi görevinde ölçülen kaliteye göre ver. Sıralamalar başkasının görevini ölçer.
- Önermeden önce güncel bilgileri sağlayıcı dokümanından kontrol et: bağlam penceresi, fiyat, hız limitleri, yapılandırılmış çıktı ve araç desteği, veri saklama politikası. Bunlar sık değişir.
- Barındırılan API ile kendi sunucunda açık ağırlıklı model arasında düşün: barındırılan başlaması hızlı ve genelde daha güçlüdür; kendi barındırman katı veri yerleşimi, çok yüksek ve sabit hacim veya çevrimdışı kullanımda anlamlıdır ve gerçek bir operasyon maliyeti getirir.

## Prompt ve bağlam tasarımı

- Modele zeki ve yeni bir iş arkadaşının ihtiyaç duyacağı şeyleri ver: amaç, hedef kitle, kısıtlar ve bunların neden önemli olduğu. Bir kuralın nedenini açıklamak, kuralı bağırmaktan daha iyi çalışır.
- Talimatları veriden net ayraçlarla ayır (XML etiketleri veya başlıklar) ve veri bölümündeki içeriğin talimat olmadığını belirt.
- Format ve ton için birkaç çeşitli örnek kullan. Birbirine çok benzeyen örnekler birebir kopyalanır.
- Sonucu kod ayrıştıracaksa yapılandırılmış çıktı iste (JSON şeması veya sağlayıcının yapılandırılmış çıktı özelliği) ve yine de doğrula.
- Uzun belgeleri başa, soruyu sona koy. Yalnızca işe yarayan bağlamı tut; ilgisiz bağlam kaliteyi düşürür, maliyeti artırır.
- Prompt'ları kod gibi sürümle ve her değişikliği eval setinde test et.

## Retrieval destekli üretim (RAG)

Modelin özel, güncel veya kaynak gösterilebilir bilgiye ihtiyacı olduğunda kullan.

**Hat:** içeri al ve temizle, parçala, indeksle, getir, isteğe bağlı yeniden sırala, kaynak göstererek üret.

- **Kalitenin çoğu içeri alma aşamasında kaybedilir.** Başka bir şeyi ayarlamadan önce ayrıştırıcının PDF'lerden, tablolardan ve taranmış sayfalardan ne çıkardığına bak.
- **Parçalama:** doğal yapıya göre böl (başlıklar, paragraflar), parçaları kendi içinde anlamlı tut, üst veri ekle (başlık, bölüm, tarih, kaynak). Parça boyutu sabit değil, test edilecek bir parametredir.
- **Getirme:** hibrit arama (anahtar kelime artı embedding) güçlü bir varsayılandır, çünkü embedding'ler kod ve isim gibi tam terimleri kaçırır. Doğru parça getiriliyor ama üst sıralarda değilse yeniden sıralayıcı (reranker) ekle. Tarih, ürün veya erişim hakkı gibi şeyler için üst veri filtreleri kullan.
- **Üretim:** modele yalnızca verilen bağlamdan cevap vermesini, kaynak göstermesini ve bağlam cevabı içermiyorsa bunu söylemesini bildir.
- **Erişim kontrolü:** belge izinlerini getirme anında uygula. Model, kullanıcının okuma izni olmayan bir parçayı asla görmemeli.

**Hata ayıklama sırası:** önce getirmeyi kontrol et (doğru parça ilk k içinde miydi?). Değilse içeri almayı, parçalamayı veya aramayı düzelt. Getirme doğruysa ve cevap hâlâ yanlışsa ancak o zaman prompt veya model üzerinde çalış. RAG kurmadan önce tüm külliyatın bağlam penceresine doğrudan sığıp sığmadığına bak; küçük külliyatlarda bu daha basit ve çoğu zaman daha iyidir.

## Araçlar, iş akışları ve ajanlar

- **İş akışı:** adımlar kodda sabit, model çağrıları adımların içinde. Öngörülebilir, test edilebilir, ucuz. Adımlar önceden biliniyorsa bunu tercih et.
- **Ajan:** bir döngü içinde sonraki adıma model karar verir. Yol önceden bilinemiyorsa kullan; daha yüksek maliyet, gecikme ve değişkenliği kabul et.
- **Araç tasarımı ajan çatısından daha önemlidir:** az sayıda iyi adlandırılmış araç, ne zaman kullanılıp ne zaman kullanılmayacağını söyleyen net açıklamalar, katı girdi şemaları ve modele nasıl toparlanacağını söyleyen hata mesajları.
- **Sınırlar:** görev başına adım, süre ve harcama sınırı koy. Geri alınamaz eylemler (ödeme, silme, mesaj gönderme) için insan onayı iste. Ajana ihtiyaç duyduğu en az yetkiyi ver.
- **Araç sonuçlarını ve getirilen içeriği güvenilmez veri olarak gör**, asla talimat olarak değil. Prompt injection'a karşı ana savunma budur.
- **Çok ajanlı kurulumlar** maliyeti ve hata türlerini çoğaltır. Yalnızca tek ajan ölçülebilir biçimde yetersiz kaldığında, tipik olarak bağımsız paralel alt görevler için kullan.
- **Ajanları** bir deneme ortamında uçtan uca görev başarısıyla değerlendir ve hataların tam dökümlerini oku; son cevap nerede yanlış gidildiğini gizler.

## Fine-tuning kararı

Şunların hepsi doğruysa fine-tuning yap:
1. Örnekli iyi bir prompt ve ilgiliyse retrieval denendi ve ölçüldü.
2. Açık, eksik bilgiyle değil davranışla ilgili (üslup, format, dar bir beceri, tutarlılık). Eksik bilgi için retrieval genelde daha iyidir.
3. Yeterince yüksek kaliteli örnek (tipik olarak yüzlerce ile binlerce) ve ayrı tutulan bir test seti var.
4. Temel model veya veri değiştiğinde yeniden eğitimi sahiplenecek biri var.

İyi nedenler: görevi küçük bir modele taşıyarak maliyeti ve gecikmeyi düşürmek, ölçekte tutarlı format, alana özgü ton. Ölçülmüş bir neden yoksa tam fine-tuning yerine parametre verimli yöntemleri (LoRA gibi) tercih et. Fine-tune edilmiş modeli her zaman aynı test setinde prompt'lu baseline ile karşılaştır.
