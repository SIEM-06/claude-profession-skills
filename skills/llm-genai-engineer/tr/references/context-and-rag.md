# Prompt, bağlam ve arama

Prompt yazarken, bağlama ne gireceğine karar verirken ya da RAG kurup onarırken oku.

## 1. Dayanıklı bir prompt

```text
<rol ve amaç>          Bir iki cümle: kim, kimin için, iyi sonuç neye benzer
<bağlam>               Modelin bilemeyeceği sabit bilgiler: ürün, kitle, tanımlar
<kurallar>             Yalnızca önemli kurallar, her biri nedeniyle
<örnekler>             2-5 çeşitli örnek; biri ret, biri uç durum
<çıktı>                Kesin biçim; bilgi eksikse ne yapılacağı
--- yukarısı istekler arasında aynı kalır, böylece önbelleğe alınabilir ---
<durum>                Tarih, kullanıcının paketi, dil
<kaynaklar>            Kimlik, başlık ve tarihle, açıkça ayrılmış belgeler
<görev>                Kullanıcının girdisi, en sonda, veri olduğu belli edilerek
```

- Yalnızca neden kaçınılacağını değil ne yapılacağını söyle. Nedeni ekle: model yazmadığın durumları daha iyi yönetir.
- Çıkış kapısı ver: "Kaynaklarda yanıt yoksa bunu söyle ve neyin eksik olduğunu yaz." Yoksa model boşluğu doldurur.
- Örnekler talimattan güçlü öğretir, istemeden taşıdıkları kalıplar (uzunluk, ton, hep aynı etiket) dahil. Çeşitlendir.
- İki kural çelişebiliyorsa hangisinin kazandığını yaz.
- Sabit kısım önde, değişken kısım sonda: prompt önbelleği böyle çalışır.
- Bir kuralı çıkar, değerlendirmeyi yeniden çalıştır. Prompt'lar ölü talimat biriktirir.
- Akıl yürütme mi gerekiyor? Modelin kendi düşünme modunu kullan ya da son yanıttan önce düşünecek yer bırak; düşünceyi kodun okuduğu çıktıdan ayrı tut.

**Structured output:** üreticinin şema ya da araç modunu, kendi barındırdığın modelde kısıtlı çözümlemeyi kullan. Şema **doğruluğu değil biçimi** garanti eder. Değerleri doğrula: bu kimlik var mı, toplam satırlarla tutuyor mu, tarih mümkün mü? **Her çağrıda durma nedenine bak:** token sınırında kesilen çıktı, bozuk JSON'un sık nedenidir ve düşünme token'ları da o sınıra sayılır. "Bulunamadı" için alan ekle, yoksa model zorunlu alanı doldurmak için uydurur.

## 2. Bağlam bir bütçedir

- Daha çok metin yanıtı kötüleştirebilir. İlgili bilgi benzerleri arasında kaybolur, maliyet her turda büyür.
- Uzun konuşma: son turları tut, eskileri kararları ve açık konuları koruyarak özetle, kalıcı bilgiyi dışarıda sakla ve gerektiğinde getir.
- Araç sonuçları: bütün kaydı değil gereken alanları döndür.
- Unutulmaması gereken şeyi (güvenlik kuralı, kullanıcının alerjisi) her çağrıya kod koysun.

## 3. Arama gerekiyor mu?

| Durum | Kullan |
|---|---|
| Her şey bağlama rahatça sığıyor ve nadiren değişiyor | Hepsini prompt önbelleğiyle koy. Anthropic'in 2024 rehberi sınır olarak yaklaşık 200.000 token kullandı; kendi modelinde maliyet ve kaliteye bak |
| Büyük ya da değişen belge koleksiyonu | Arama (retrieval) |
| Yanıt sayı, adet, filtre ("geçen ay 500 üstü siparişler") | Araçla veritabanı sorgusu. Vektör araması sayamaz |
| Çok sayıda belge arasındaki ilişkiler | Önce yapılandırılmış çıkarım, sonra sorgu; olmazsa graf yaklaşımları |
| Birkaç adımlı sorular ya da kod üzerinde sorular | Model arama, bulma ve okuma araçlarıyla kendisi arasın. Bu sorularda daha iyi ama daha çok çağrı ve gecikme |
| Az sayıda, karmaşık düzenli belge | Ayrıştırmak yerine sayfaları görüntü ya da PDF olarak çok kipli modele ver |
| Üslup ya da biçim | Arama değil: örnek ya da ince ayar |

## 4. Aramayı kurmak

1. **Ayrıştır.** En çirkin on dosyadan çıkan metne bak. Tablolar, sütunlar, taramalar, üst ve alt bilgiler burada bozulur ve sonrasında hiçbir şey onarmaz.
2. Yapıya göre (başlık, madde, fonksiyon) **parçala.** Başlık yolu eklenmiş 300-800 token civarıyla başla. Tabloyu başlığıyla bütün tut. Embedding modelinin ve yeniden sıralayıcının girdi sınırına bak: çoğu 512 token'da sessizce keser, sıralayıcı soruyla parçayı birlikte sayar, İngilizce dışındaki diller kelime başına daha çok token tutar. Daha uzun tabloyu satırlardan böl, başlık satırını tekrarla.
3. **Parçaya bağlamını ver.** "İkinci yıl %15'e çıkar" tek başına işe yaramaz. Belge başlığını, bölümü, tarihi ya da parçayı yerine oturtan üretilmiş bir cümleyi başa ekle. Anthropic 2024'te bağlamsal embedding ile bağlamsal BM25'in birlikte ilk 20'deki arama hatalarını kendi veri setlerinde %49, yeniden sıralamayla %67 azalttığını bildirdi. Sende farklı bir sayı çıkar.
4. **İki yoldan ara:** anahtar kelime (BM25) kodları, adları ve birebir terimleri yakalar; embedding farklı ifadeyi yakalar. Reciprocal rank fusion ile birleştir.
5. İlk 50-150 sonucu cross-encoder ile **yeniden sırala**, ilk 5-20'yi tut.
6. **Üst veriye göre** (ürün, sürüm, dil, tarih) ve **izne göre**, hem anahtar kelime hem vektör sorgusunun içinde filtrele. Dar bir filtreyi dene: birçok vektör indeksi önce en yakın adayları seçip sonra filtreler, bu yüzden küçük müşteri az sonuç alır ya da hiç almaz. Filtreli ya da yinelemeli arama kullan veya müşteriye göre böl.
7. **Soruyu işle:** devam sorularını tek başına anlaşılır hale getir; çok parçalı soruyu böl; belgelerin dilinde ara.
8. **Kaynak göstererek üret,** sonra gösterilen kimliklerin bağlamda, alıntılanan metnin kaynakta olduğunu kodla doğrula.

```python
from collections import defaultdict

def reciprocal_rank_fusion(rankings: list[list[str]], k: int = 60) -> list[str]:
    """Merge ranked lists of ids (best first). Uses ranks, so score scales do not matter."""
    score = defaultdict(float)
    for ranking in rankings:
        for rank, doc_id in enumerate(dict.fromkeys(ranking), start=1):   # an id counts once per list
            score[doc_id] += 1.0 / (k + rank)
    return sorted(score, key=score.get, reverse=True)
```

Çoğu koleksiyon için vektör eklentili normal bir veritabanı yeter. Özel vektör veritabanını ölçülmüş bir ihtiyaç için seç.

## 5. Aramayı tek başına ölçmek

Yanıtlayan bölümleriyle 50-100 soru hazırla. Soruları kullanıcı gibi yaz: kısa, hatalı yazılmış, onların kelimeleriyle. Modelin parçadan ürettiği sorular parçanın kelimelerini tekrar eder ve aramayı olduğundan iyi gösterir.

- **Recall@k:** gereken bölümü ilk k içinde olan soruların oranı. Sonrasındaki her şeyin tavanı.
- **MRR ya da NDCG:** üst sıralarda mı?
- Sonra doğru bölümler verilmişken üretim: doğru mu, kaynağa dayanıyor mu, eksiksiz mi?
- Sonra yanıtlanamaz sorular: ne sıklıkla haklı olarak geri çeviriyor?

| Recall@k | Doğru bölümlerle yanıt | Üzerinde çalış |
|---|---|---|
| Düşük | Ne olursa olsun | Ayrıştırma, parçalama, karma arama, soru yeniden yazma |
| Yüksek | Düşük | Prompt, bağlamın miktarı ve sırası, model |
| Yüksek | Yüksek ama kullanıcı mutsuz | Değerlendirme seti gerçek sorulara benzemiyor |

## 6. Doğru kalmasını sağlamak

- İçerik **ya da izin** değişince yeniden indeksle, silineni **sil.** İndekste kalan yürürlükten kalkmış politika ve geri alınmış erişim hakkı klasik olaylardır. Hassas belgelerde, model görmeden önce bulunan kimlikler için kullanıcının güncel hakkını yeniden kontrol et.
- Her parçayla kaynak, sürüm ve tarihi sakla. Geçerli en yeni sürümü tercih et; çelişki varsa yanıt bunu söylesin.
- Embedding modelini değiştirmek her şeyi yeniden hesaplamak demektir. İndeksle birlikte modeli ve sürümünü kaydet.
- Soruyu, getirilen kimlikleri ve yanıtı kaydet; böylece her şikayet yeniden oynatılabilir.
