# Arama, benzerlik ve konular

Arama kurarken, metinleri eşleştirirken ya da tekrarları ayıklarken veya temaları bulurken oku. Arama üzerinde soru yanıtlama için `llm-uretken-yz-muhendisi` skill'ine bak.

## 1. Adım adım arama

1. **Sorgulara bak.** En sık 100, rastgele nadir 100 ve sonuçsuz kalanların hepsi.
2. Dile uygun çözümleyici, alan ağırlıkları (başlık gövdeden önemli), gerçek sorgulardan eş anlamlılar ve yazım hoşgörüsüyle **anahtar kelime araması (BM25).** Temel çizgi budur; birçok proje burada durabilir.
3. Farklı ifade ve diller arası için **embedding.**
4. **Karma:** ikisini sıraya göre, reciprocal rank fusion ile birleştir: skor = Σ ağırlık ÷ (60 + sıra). Ağırlıkları etiketli sorgularda ayarla, yoksa gürültülü embedding listesi birebir tutan parça numarasını aşağı iter.
5. İlk 50-150 sonucu cross-encoder ile **yeniden sırala.**
6. **İş sinyalleri:** stok, tazelik, popülerlik. Bunları açıkça ayarla.

Embedding tek başına parça numaralarında, adlarda, yeni kelimelerde ve olumsuzlukta zayıftır. Anahtar kelime tek başına, metin "üniversiteye yakın uygun fiyatlı daire" derken "kampüse yakın ucuz ev" aramasında zayıftır.

## 2. Embedding modeli seçmek

- Üçünü **kendi** sorgularında dene. Genel sıralamalar (MTEB gibi) aday seçmeye yarar; dil sütununa dikkat et.
- En fazla uzunluğa (aşan metin sessizce yok sayılır), gereken öneklere, boyuta, lisansa ve hıza bak.
- Vektörleri normalize et; o zaman iç çarpım kosinüs benzerliğine eşit olur.
- **0,8 kosinüsün sabit bir anlamı yoktur.** Her modelin kendi ölçeği vardır. Eşiği etiketli çiftlerden belirle.
- **Uzun belgeler:** başlıklara göre sığan parçalara böl, parçaları ara, yeniden sıralamadan ve ölçmeden önce belge başına en iyi parçayı tut.
- **Filtreler** (müşteri, dil, stokta) vektör aramasının içinde olmalı. Hazır ilk k sonucu filtrelemek, filtre darsa az sonuç verir ya da hiç vermez. Recall'ı gerçek filtreler açıkken ölç.
- Birkaç yüz bin vektörde kesin arama yeterince hızlıdır. Yaklaşık indeksler bazı sonuçları kaçırır: recall'ı kesin sonuca karşı ölç.
- İki modelin ya da sürümün vektörlerini aynı indekste karıştırma.

## 3. Aramayı ölçmek

Sık, nadir ve zor 50-200 sorgu için sorgu, belge ve ilgi derecesi (0-3) topla. Karşılaştırdığın **bütün** sistemlerin ilk sonuçlarını havuzlayıp değerlendir; değerlendirilmemiş belge ilgisiz değil bilinmeyendir. Aşağıdaki fonksiyon onu 0 sayar ve payını bildirir: yeni sistemde çoksa, karşılaştırmadan önce onları değerlendir.

| Metrik | Yanıtladığı soru |
|---|---|
| Recall@k | Adaylar arasında mı? |
| MRR | İlk iyi sonuç ne kadar aşağıda? |
| NDCG@k | Dereceli ilgiyle sıralama iyi mi? |
| Sonuçsuz kalma oranı | Arama nerede gözle görülür biçimde çöküyor? |

```python
import numpy as np

def ndcg_at_k(ranked_ids, relevance: dict, k=10) -> tuple[float, float]:
    """(NDCG, share of the top k that nobody judged). Average queries with np.nanmean."""
    top = list(ranked_ids[:k])
    if len(set(top)) < len(top):
        raise ValueError("the same document twice: merge its chunks first")
    gain = lambda rels: sum((2**r - 1) / np.log2(i + 2) for i, r in enumerate(rels))
    ideal = gain(sorted(relevance.values(), reverse=True)[:k])
    score = gain([relevance.get(d, 0) for d in top]) / ideal if ideal else float("nan")
    return score, sum(d not in relevance for d in top) / max(1, len(top))
```

Tıklamalar konuma göre yanlıdır. Fikir için ve canlı testte kullan, etiket olarak dikkatle.

Alanın kendi dili varsa arama modeline **ince ayar** karşılığını verir: sorgu ve iyi belge çiftleri, zor negatiflerle (üst sırada ama yanlış). Önce sahte negatifleri çıkar, yoksa iyi sonuçları kaçırmayı öğretirsin.

## 4. Tekrarlar ve eşleştirme

1. Normalleştirdikten sonra birebir.
2. Ortak parçalarla yakın tekrar: locality-sensitive hashing ile MinHash.
3. Aynı anlam: aday bulmak için embedding, karar için daha katı model ya da insan.
4. Kayıtlarda (şirket, kişi): ucuz bir anahtarla daralt, alan alan karşılaştır, kural ya da modelle karar ver, belirsiz bandı incelemeye bırak.

Bütün çiftleri karşılaştırmak kareyle büyür: 100.000 metin 5 milyar çift eder. Bu yüzden önce adaylar. Zincirlere dikkat: A, B'ye, B, C'ye benzer ama A, C'ye benzemez. Asla otomatik silme; işaretle ve bağla.

## 5. "İnsanlar ne konuşuyor?"

1. 100 metin oku ve temaları elle yaz. Çoğu zaman yanıt zaten budur.
2. Hacim için: embedding çıkar, boyut indir, kümele (HDBSCAN gibi), her kümeyi tipik kelimeleriyle ve en merkezdeki metinleriyle anlat.
3. Uzaktakiler dahil 20 üyeyi okuyarak kümelere ad ver. LLM örneklerden ad önerebilir; insan onaylar.
4. Kararlılığı kontrol et: başka seed, verinin yarısı. Kaybolan tema, tema değildir.
5. Düzenli raporda **temaları tanımlı bir sınıflandırıcıya çevir.** Kümeler çalıştırmadan çalıştırmaya değişir, dolayısıyla kümeler üzerinden eğilim, eğilim değildir.

Payı **ve** sayıyı, dönemi, kişisel veri içermeyen örnek alıntıları ve ne kadarının atanmadığını yaz. Yazan, etkilenen demek değildir: şikayetler şikayet edenleri anlatır.

## 6. Anahtar kelime ve özet

- Çıkarımsal özet (seçilmiş cümleler) doğrulanabilir; üretilmiş özet daha iyi okunur ama yanlış olabilir. Önemli kullanımda sayıları, adları ve olumsuzluğu kaynakla karşılaştır.
- ROUGE doğruluğu değil kelime örtüşmesini ölçer. Ölçütlerle değerlendir: ana noktalar var mı, her şey destekleniyor mu, yanıltan bir şey var mı?
