# İzleme, kayma ve yeniden eğitim

Neyin izleneceğine karar verirken, kaymayla uğraşırken, yeniden eğitim planlarken ya da kötüleşen modeli incelerken oku.

## 1. Beş katman

| Katman | Sinyaller | Hız |
|---|---|---|
| Servis | Hata oranı, gecikme yüzdelikleri, trafik, doluluk, yedek oranı | Saniyeler |
| Veri | Varış zamanı, satır sayısı, boşlar, aralıklar, yeni kategoriler, şema | Dakikalar |
| Tahminler | Skor dağılımı, eşik üstü pay, varsayılan çıktı payı | Dakikalar ile saatler |
| Sonuç | Etiket gelince segment bazında kesinlik, duyarlılık, kalibrasyon, hata | Günler ile aylar |
| İş ve maliyet | Yapılan işlemler, insanların bozduğu kararlar, şikayetler, tahmin başına maliyet | Günlük |

Gerçek olayların çoğunu ilk üçü yakalar, çünkü olağan neden değişen dünya değil bozuk girdidir. Önce onları kur.

## 2. Gerçek geç geldiğinde

- Erken uyarı olarak **tahmin dağılımını** ve girdileri izle.
- Düzenli olarak küçük bir etiketli örnek al: haftada bir insanın baktığı 100-200 rastgele vaka. Eşiğe yakın ek vakalar koy, ama oranları rastgele kısımdan ya da ağırlıklandırarak hesapla.
- Erken göstergeleri (açıldı, iade edildi, temsilci düzeltti), nihai sonucu izlediklerini eski veride kontrol ettikten sonra kullan.
- Etik ve karşılanabilir olduğu yerde modelin dokunmadığı küçük bir grup tut. Yoksa model, yargılanacağı etiketleri kendisi değiştirir: yüksek ayrılma puanı yüzünden aranıp kalan müşteri yanlış alarm gibi görünür.

## 3. Kaymaya soğukkanlı bakış

| Tür | Değişen | Zarar |
|---|---|---|
| Girdi kayması | Kimin ya da neyin geldiği | Belki hiç |
| Önsel kayma | Pozitif payı | Kalibrasyon ve eşik şaşar |
| Kavram kayması | Girdi ile sonuç arasındaki ilişki | Gerçek; yalnızca etiket gösterir |
| Bozuk hat | Birimler, kodlama, eksik akış | Çoğu zaman ağır; kayma gibi görünür |

```python
import numpy as np

def psi(reference, current, bins=10, eps=1e-4):
    """Population stability index for a numeric feature, with quantile bins from the reference."""
    reference, current = (np.asarray(a, float) for a in (reference, current))
    ref, cur = reference[np.isfinite(reference)], current[np.isfinite(current)]
    if len(ref) == 0 or len(cur) == 0:
        raise ValueError("no finite values to compare")
    qs = np.quantile(ref, np.linspace(0, 1, bins + 1))
    spikes = qs[1:][qs[1:] == qs[:-1]]                        # a value so frequent that it fills a whole bin
    edges = np.unique(np.r_[qs[1:-1], spikes, np.nextafter(spikes, -np.inf)])     # gets a bin of its own
    p = np.bincount(np.searchsorted(edges, ref, side="left"), minlength=len(edges) + 1) / len(ref)
    q = np.bincount(np.searchsorted(edges, cur, side="left"), minlength=len(edges) + 1) / len(cur)
    p, q = np.clip(p, eps, None), np.clip(q, eps, None)
    return float(np.sum((q - p) * np.log(q / p)))
```

- Alışılmış yorum (0,1 altı kararlı, 0,1-0,25 bak, 0,25 üstü araştır) yasa değil alışkanlıktır. Sınırı, özelliğin normal haftalar arasında ne kadar oynadığından belirle.
- **Küçük örnek kayma gibi görünür.** Hiçbir değişiklik yokken beklenen değer yaklaşık (bölme − 1) × (1/n_referans + 1/n_güncel) olur: 50 güncel satırda 0,2 civarı (boş bölmeler formülün üstüne iter), 200 satırda 0,045. Pencere başına birkaç yüz satır ya da daha az bölme kullan.
- Büyük örnekte istatistik testleri her küçük değişikliğe anlamlı der. Etki büyüklüğü kullan.
- 200 özellikte bazıları hep oynar. Öneme göre ağırlıklandır, önemli birkaçında ve skorun kendisinde alarm kur.
- Eksik ve sonsuz değer payını ayrıca izle; bu fonksiyon onları yok sayar.
- Yalnızca eğitim setiyle değil aynı haftanın günü ya da mevsimle karşılaştır.

## 4. İnsanların ciddiye aldığı alarmlar

- Birini ancak kullanıcı şu an zarar görüyorsa ve bir insan bir şey yapabiliyorsa uyandır. Gerisi iş kaydına ya da günlük özete gider.
- Her alarm ne olduğunu, ne kadar kötü olduğunu, panoyu ve runbook'un ilk adımını söyler.
- Hizmet hedefleri kullan: "28 günde isteklerin %99,5'i 300 ms içinde yanıtlanır" ve hata bütçesinin ne hızla tükendiğinde alarm ver.
- Her ay gözden geçir: üç kez yok sayılan alarm düzeltilir ya da silinir.

**Toplu model için başlangıç seti:** son saatte bölüm yok; girdi satırı aynı haftanın gününe göre ±%30; kilit özellikte boşlar olağanın üstünde; eşik üstü pay normal aralığın dışında; aylık metrik tabanın altında; maliyet bütçenin üstünde.

## 5. Yeniden eğitim

Ritim seçmeden önce bozulmayı ölç: M ayına kadarki veriyle eğit, M+1, M+2, M+3'te test et. Eğri, modelin ne kadar iyi kaldığını gösterir.

| Tetikleyici | Neye iyi | Tehlike |
|---|---|---|
| Takvim | Düzenli bozulma | Bozuk veriyle eğitir |
| Başarı düştü | Etiket hızlı geliyor | Yavaş etikette geç kalır |
| Kayma | Erken işaret | Gürültü |
| Bilinen olay (yeni ürün, fiyat, yasa) | Planlı değişim | Sana haber verecek insanlar gerekir |

- Yeniden eğitilen model yenisiyle aynı kapılardan geçer. Asla doğrudan canlıya gitmez.
- Düşüşten sonra yeniden eğitmeden önce nedeni bul. Bozuk akışla eğitim hatayı öğretir.
- Veri penceresine (hepsi, kayan, ağırlıklı) karar ver. Varsayma, dene.
- Etiket gecikmesinden genç satırları dışarıda bırak. **Henüz** ayrılmamış müşteri kalmış gibi görünür ve her otomatik döngü modele daha çok kaçırmayı öğretir.
- Modelin kendi aksiyonu sonucu değiştiriyorsa (engellenen ödeme, aranan müşteri) dokunulmayan kontrol grubunda öğren ve ölç ya da aksiyonun etkisini düzelt. Yoksa model kendi geçmiş kararlarını öğrenir.
- Yeniden eğitim artık yardım etmiyorsa hedef, özellikler ya da kullanım değişmiştir. Problemin tanımına dön.

## 6. "Model kötüleşti": inceleme sırası

1. **Gerçek mi?** Yeterli vaka var mı? Etiketler tamam mı? Metriğin tanımı değişti mi?
2. **Ne zaman başladı?** Ani ise yayın ya da veri akışı, yavaş ise dünya. Yayınları, şema değişikliklerini, kaynaktaki olayları üst üste koy.
3. **Nerede?** Kaynağa, bölgeye, sürüme, müşteri türüne göre böl. Tek segmentteki düşüş neredeyse teşhistir.
4. **Girdiler:** özellikleri tek tek iyi bir dönemle karşılaştır. Boşlar, birimler, kategoriler.
5. **Uyum:** 100 canlı tahmini ham veriden offline yeniden hesapla. Fark varsa hat hatasıdır.
6. **Sonra model:** gerçek kavram değişimi; yeniden eğit ya da özellikleri değiştir.

Önce zararı azalt (geri al, yedeğe geç, eşiği yükselt, otomatik işlemleri durdur), sonra araştır.
