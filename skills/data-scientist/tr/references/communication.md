# Sonuçları anlatmak

Grafik yaparken, rapor yazarken ya da karar verenlere sunarken oku.

## 1. Yapı

Yanıt, gerekçe, kanıt, sınırlar, sonraki adım. İlk iki cümle tek başına iş görmeli, çünkü okuyanların çoğu orada durur.

> **Zayıf:** "1,2 milyon oturumu karma modelle analiz ettik. Etki anlamlıydı (p = 0,02)."
> **Daha iyi:** "Yeni ödeme sayfası tutmaya değer. Tamamlanan siparişi %5,0'dan %5,4'e çıkardı; bugünkü trafikte ayda yaklaşık 800 sipariş fazla. 150 ile 1.450 arasındaki her değer veriye uyuyor. İadeler +0,05 puan, en kötü +0,2 puan oynadı; anlaştığımız 0,5 sınırının içinde."

Böyle çevirileri hesapla doğrula: ayda 200.000 ödeme × 0,4 puan = 800.

## 2. Sade sözlerle belirsizlik

| Kanıt | Söyle | Söyleme |
|---|---|---|
| Güçlü deney, dar aralık | "Satışı yaklaşık %4 artırdı; 3 ile 5 arası veriye uyuyor" | "Kanıtlandı" |
| Sıfırı içeren geniş aralık | "Henüz söyleyemeyiz. −%2 ile +%6 arası her şey veriye uyuyor" | "Etkisi yok" |
| Gözlemsel, kontroller geçti | "Kanıt şunu düşündürüyor; başlıca kuşku ..." | "Yol açıyor" |
| Arayarak bulunmuş örüntü | "Denemeye değer" | "Keşfettik" |

- Sıklık, olasılıktan iyi anlaşılır: "yaklaşık 20'de 1".
- Göreli risk taban ister: yalnızca "ikiye katlandı" değil "10.000'de 1'den 2'ye".
- Nedeniyle birlikte tek bir genel güven düzeyi ver (yüksek, orta, düşük).
- Tahminler aralıktır. Tek sayı söze dönüşür.

## 3. Grafikler

| Mesaj | Grafik |
|---|---|
| Zamanla değişim | Çizgi |
| Tutar karşılaştırma | Sıralı, sıfırdan başlayan yatay çubuk |
| Dağılım | Histogram, kutu grafiği; az veride tek tek noktalar |
| İlişki | Saçılım; çok noktada saydam ya da gruplanmış |
| Bütünün parçaları | Az parçalı yığılmış çubuk |
| Değişime katkılar | Şelale (waterfall) |
| Tahminler | Aralıklı nokta |

- Başlık mesajı söyler: "Aylara göre tekrar oranı" değil "Mart fiyat değişikliğinden sonra tekrar alışveriş düştü".
- Açıklama kutusu yerine doğrudan etiketle. Tek vurgu rengi, gerisi gri. Renk körü okuyabilsin; yalnızca renge güvenme.
- İki dikey eksen sahte ilişki çağırır. İki panel kullan.
- Çizgi grafik, belli edildiyse sıfırın üstünden başlayabilir; çubuk başlayamaz.
- Olayları, tamamlanmamış dönemleri ve değişen tanımları grafikte işaretle.
- Altına kaynağı, dönemi ve vaka sayısını yaz.

## 4. Dinleyene uydurmak

- **Yönetici:** karar, tutar, risk. Bir sayfa.
- **Ürün ya da pazarlama:** neyi, kimin için değiştirmeli, nasıl anlayacağız.
- **Analist:** tanımlar, kod, kontroller.

Ayrıntıyı sun, dayatma. Kararı değiştirmeyen şeyi eke koy.

## 5. Zor anlar

- **"Bunu anlamlı yapabilir misin?"** "Veri bunu desteklemiyor. Doğru olarak söyleyebileceğim ... Önemliyse şu test üç haftada sonuca bağlar."
- **Sonuç yöneticiyle çelişiyor.** Önce veri kontrolünü tekrarla. Sonra tutan bilinen toplamı, basit anlatımı ve öbür görüş için neyin doğru olması gerektiğini göster.
- **"Bana tek sayı ver."** En iyi tahmini aralığıyla ve neye bağlı olduğuyla ver.
- **Kendi hatanı buldun.** Hemen söyle: ne yanlıştı, ne değişiyor, ne aynı kalıyor.
- **Bitmeyen yeni kırılımlar.** "Bu hangi kararı değiştirir?"

## 6. Tekrarlanabilir iş

```text
README      soru, yanıt, nasıl çalıştırılır, veri kaynağı ve tarihi
data/       ham veri hiç değişmez; kişiselse Git'te değil
src/        fonksiyonlar, mantığın zor olduğu yerde testli
notebooks/  numaralı, paylaşmadan önce baştan sona çalıştırılmış
reports/    kodun ürettiği çıktı
```

Göndermeden önce her şeyi yeniden başlatıp çalıştır. Paket sürümlerini, seed'i ve verinin çekilme zamanını kaydet. Karar günlüğü tut: hariç tutulanlar, değişen tanımlar, hiçbir yere çıkmayan yollar; çünkü birisi soracak.
