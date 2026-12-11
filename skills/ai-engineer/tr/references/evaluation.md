# Değerlendirme

Eval seti kurarken, metrik seçerken, LLM hakemi hazırlarken veya bir değişikliğin gerçek bir iyileşme olup olmadığına karar verirken bunu oku.

## Değerlendirme seti kurmak

- **Kaynak:** gerçek kullanıcı girdileri uydurulmuş olanlardan iyidir. Henüz yoksa kullanıcıyla birlikte elle örnek yaz, gerçek trafik gelir gelmez onlarla değiştir.
- **Boyut:** başlamak için 20-50 örnek, sistem önem kazandığında birkaç yüz. Küçük ve güvenilir, büyük ve gürültülüden iyidir.
- **Kapsam:** tipik durumlar, uç durumlar, kötü niyetli girdiler ve doğru cevabın "bilmiyorum" ya da ret olduğu girdiler.
- **Etiketler:** her örneğin beklenen cevabı veya net geçme ölçütü olmalı. İki kişi etikette anlaşamıyorsa sorun görev tanımındadır; önce onu düzelt.
- **Bölme:** serbestçe baktığın bir geliştirme seti ve yalnızca son kontroller için kullanılan ayrı bir test seti. Zamana bağlı veride rastgele değil zamana göre böl.
- **Sürümle.** Seti depoda sakla. Set değişince eski skorlar karşılaştırılamaz olur; her skorun yanına set sürümünü yaz.

## Metrik seçmek

| Görev | Başlangıç |
|---|---|
| Sınıflandırma | Sınıf bazında precision, recall, F1; karışıklık matrisi. Dengesiz veride tek başına accuracy yanıltır. |
| Bilgi çıkarma / yapılandırılmış çıktı | Alan bazında tam eşleşme, şemaya uygunluk oranı |
| Retrieval | Recall@k (doğru belge ilk k içinde mi), sıralama kalitesi için MRR veya nDCG |
| RAG cevapları | Retrieval recall, getirilen metne sadakat, cevap doğruluğu; her biri ayrı ölçülür |
| Üretim (özet, yazı) | İnsan veya doğrulanmış LLM hakemiyle puanlanan rubrik; ROUGE/BLEU gibi örtüşme metrikleri zayıf sinyaldir |
| Regresyon / tahmin | Basit bir baseline'a (son değer, ortalama) karşı MAE veya RMSE |
| Ajanlar | Görev başarı oranı, adım sayısı, görev başına maliyet, zararlı veya geri alınamaz yanlış eylem oranı |

Kaliteyle birlikte her zaman şunları da raporla: gecikme (p50 ve p95) ve istek başına maliyet. Bir sistem tek bir skor değil, kalite, hız ve maliyet dengesinde bir noktadır.

## Hakem olarak LLM

Çıktı serbest metin olduğunda ve tam eşleşme uygulanamadığında işe yarar. Dikkatli kullan:

1. Her hakem çağrısında tek ölçüt olan belirli bir rubrik yaz ("Cevaptaki her iddia bağlam tarafından destekleniyor mu? evet/hayır"). İkili veya küçük ölçekler 1-10 puanlardan daha güvenilirdir.
2. Hakemden karardan önce gerekçesini iste ve yapılandırılmış çıktı şart koş.
3. Hakemi doğrula: 30-50 örneği elle etiketle ve uyumu ölç. Uyum zayıfsa herhangi bir skora güvenmeden önce rubriği düzelt.
4. Bilinen yanlılıklara dikkat et: uzun cevapları tercih etme, ikili karşılaştırmada ilk seçeneği tercih etme (sırayı rastgele yap) ve aynı model ailesinin yazdığı metni tercih etme.
5. Hakem modelini ve prompt'unu sabit ve sürümlü tut; değiştirmek skorun anlamını değiştirir.

## Fark gerçek mi?

- 50 örnekte 2 puanlık değişim gürültüdür. Kabaca, bir farkın aynı sistemin çalıştırmadan çalıştırmaya değişiminden belirgin biçimde büyük olması gerekir. Bu değişimi görmek için aynı yapılandırmayı birkaç kez çalıştır.
- Aynı örnekler üzerinde karşılaştır (eşli karşılaştırma) ve yalnızca ortalamaya değil hangi örneklerin sonuç değiştirdiğine bak.
- Canlıdaki değişiklikler için metriği ve örneklem boyutu önceden belirlenmiş bir A/B testi kullan.

## Hata analizi yöntemi

1. 20-30 hata örnekle (yalnızca en kötüleri değil).
2. Her biri için neyin yanlış gittiğini tek satırla yaz.
3. Satırları kategorilere ayır ve say.
4. En büyük kategoriyi düzelt, tekrar çalıştır, tekrarla.

Bu döngü çoğu zaman herhangi bir mimari değişikliğinden daha fazla iyileşme bulur ve kategoriler sıklıkla yeni eval örneklerine dönüşür.
