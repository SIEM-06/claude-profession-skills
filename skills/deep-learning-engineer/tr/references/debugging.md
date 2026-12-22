# Eğitimde hata ayıklama

Ağ öğrenmediğinde, ıraksadığında ya da beklenenden farklı davrandığında oku. Her seferinde tek şeyi değiştir, bir dakika süren testleri tercih et.

## 1. Belirti tablosu

| Belirti | Olası nedenler, en yaygından başlayarak | Hızlı test |
|---|---|---|
| Tek batch'i ezberleyemiyor | Kaymış etiket, yanlış kayıp ya da aktivasyon, donmuş parametre, kopmuş graf, çok yanlış öğrenme oranı | Şekil, dtype, en küçük ve en büyük değeri yazdır; `grad`'ı `None` olan parametreleri listele |
| Başlangıç kaybı ln(C)'den uzak | Normalize edilmemiş girdi, kötü başlatılmış çıktı katmanı, yanlış etiket | Logit'leri yazdır: küçük ve birbirine yakın olmalı |
| Başlangıç kaybı ln(C) civarında ama tek batch'te bile sıfırın epey üstünde takılıyor | `CrossEntropyLoss` öncesinde softmax; 10 sınıfta kayıp o zaman 1,46'nın altına inemez | Çıktı satırlarının toplamı 1 olmamalı |
| Kayıp baştan beri düz | Çok düşük ya da aşırı yüksek öğrenme oranı, ölü aktivasyon, ön işlemeden sonra sabit girdi | Oranı 5 büyüklük mertebesinde tara; girdiyi geri çevirip bak |
| Kayıp düşüyor, sonra NaN | Yüksek öğrenme oranı, float16 taşması, `log(0)`, sıfıra bölme, tek bozuk örnek | float32 ile çalıştır; oranı 10 kat düşür; her batch'i `isfinite` ile kontrol et |
| Kayıp ara sıra sıçrıyor | Kötü batch, kırpma yok, ısınma sonunda oran yüksek | Her sıçramadaki örnek numaralarını kaydet ve bak |
| Eğitim iyi, doğrulama kötü | Aşırı öğrenme, doğrulamada farklı ön işleme ya da bölme sorunu | **Eğitim** setini doğrulama kod yolundan geçir |
| Doğrulama eğitimden iyi | Dropout ve artırma yalnızca eğitimde etkin (olağan) ya da sızıntı | Eğitim setini eval modunda değerlendir |
| Doğrulama zıplıyor | Küçük doğrulama seti, yüksek öğrenme oranı, küçük batch'li BatchNorm | Doğrulamayı büyüt; ortalaması alınmış model kullan |
| Eğitimde iyi, yüklenince kötü | Eksik `eval()`, farklı ön işleme ya da yüklenmeyen anahtarlar: derlenmiş model adları `_orig_mod.`, DDP `module.` önekiyle kaydeder, `strict=False` uyuşmazlığı gizler | Kaydetmeden önce ve yükledikten sonra sabit bir girdide çıktıları karşılaştır |
| Hep tek sınıf diyor | Dengesizlik, yüksek öğrenme oranı, bozuk etiket | Sınıf başına tahmin ve etiket say |
| Metrik iyi, kullanıcı mutsuz | Doğrulama verisi gerçeğe benzemiyor | 50 gerçek hatayı oku |

Tablodaki en güçlü test, eğitim örneklerini doğrulama yolundan geçirmektir. Eğitim kaybı 0,1 iken aynı örnekler orada 2,0 veriyorsa sorun aşırı öğrenme değil koddur.

## 2. Hata vermeyen hatalar

- `CrossEntropyLoss`'a logit yerine olasılık vermek. Log-softmax'i kendisi uygular. İkili ya da çok etiketli işte ham logit üzerinde `BCEWithLogitsLoss` kullan.
- Broadcasting: `MSELoss` içinde (N, 1) şekilli `pred` ile (N) şekilli `target` N×N karşılaştırma yapar. PyTorch bir kez uyarır. Şekillerin eşitliğini assert et.
- `permute` ya da `transpose` gerekirken `view` ya da `reshape`: şekiller tutar, içerik karışır.
- `zero_grad` eksik ya da biriktirme adımlarının arasında çağrılıyor.
- Optimizer kurulduktan sonra oluşturulan parametreler ya da `nn.ModuleList` yerine düz Python listesinde tutulan katmanlar: hiç eğitilmezler.
- Ters çevrilmiş dikkat ya da dolgu maskesi. PyTorch modüllerinde `True` hep aynı anlama gelmez: `scaled_dot_product_attention` içinde "bakabilir", `nn.MultiheadAttention` maskelerinde "yok say" demektir. Test et: dolgu token'ını değiştirmek çıktıyı değiştirmemeli; nedensel modelde gelecekteki token'ı değiştirmek önceki çıktıları değiştirmemeli.
- Görüntü ve etiketleri ayrı ayrı karıştırmak.
- Etiketi bozan artırma: rakam veya yazıyı çevirmek, "sol ok"u döndürmek.
- F1 ya da AUC gibi metriği batch'ler üzerinden ortalamak. Bütün tahminleri topla, bir kez hesapla.
- Bir kez önbelleğe alınmış rastgele kırpma: her epoch aynı "rastgele" örneği görür.
- Veri yükleyici işçilerinin aynı rastgele sayıları tekrarlaması. PyTorch her işçide `random` ve NumPy'nin global durumunu tohumlar, ama veri setinin `__init__` içinde oluşturulan `np.random.default_rng()` nesnesi hepsine kopyalanır. Onu işçinin içinde oluştur. Her işçiden birkaç örnek çekip karşılaştır.

## 3. Aletler

```python
def report(model):
    """Call after backward(), before the optimiser step."""
    for name, p in model.named_parameters():
        if not p.requires_grad:
            continue
        if p.grad is None:
            print(f"{name:50s} NO GRAD"); continue
        g, w = p.grad.norm().item(), p.detach().norm().item()
        print(f"{name:50s} grad={g:.2e} weight={w:.2e} ratio={g / (w + 1e-12):.1e}")
```

- `torch.autograd.set_detect_anomaly(True)` **geri geçişi** NaN üreten işlemi söyler. İleri geçiş çıktılarına ve sonsuzlara bakmaz. Yavaştır; yalnızca birkaç adım için aç.
- Katman başına aktivasyonun ortalamasını, standart sapmasını ve sıfır oranını kaydeden forward hook'lar.
- **Bağımlılık testi:** kaybı yalnızca `i` numaralı çıktının toplamı yap, girdiye kadar geri yay ve yalnızca `i` örneğinin gradyanı olduğunu doğrula. `eval()` modunda yap, çünkü BatchNorm eğitimde örnekleri meşru olarak karıştırır. Batch boyutunda karışmayı ortaya çıkarır.
- Doğru olduğu bilinen bir uygulamayla karşılaştır: aynı ağırlık, aynı girdi, ilk farka kadar katman katman.

## 4. NaN izleği

1. Son sağlam checkpoint'ten, aynı batch ile yeniden üret.
2. Girdi sonlu mu? Hedef aralıkta mı? Sınıf sayısını aşan indeks CPU'da anlaşılır hata verir; okunur mesaj için oraya geç.
3. İleri geçişte mi, geri geçişte mi? `backward()` öncesinde `torch.isfinite(loss)` kontrol et. Sonlu değilse ilk bozuk katmanı forward hook ile bul. Kayıp sonlu, gradyan değilse işlemi anomali modu söyler.
4. float32 dene. Kayboluyorsa neden sayı aralığıdır: daha erken normalize et, kaybı ve softmax'i float32'de tut ya da bfloat16 kullan.
5. Sıfırda `sqrt`, `log`, bölme ve `norm` ara (`sqrt(0)` gradyanı sonsuzdur). Epsilon'u fonksiyonun **içine** ekle.
6. Öğrenme oranını düşür, ısınmayı uzat, kırp. Yalnızca bu yardımcı oluyorsa neyin büyüdüğünü bul: gradyan normunu kaydet.

## 5. Tekrarlanabilirlik

Seed, en iyi ihtimalle tek makineyi ve tek yazılım sürümünü sabitler. `torch.use_deterministic_algorithms(True)` belirlenimci olmayan işlemlerde hata verdirir, hız bedeli vardır. Farklı donanım, batch düzeni ya da kütüphane sürümü yine son haneleri değiştirir ve eğitim bunu büyütür. Bu yüzden hata ayıklarken sabit seed, sonuç çıkarırken birkaç seed ile ortalama ve yayılım. Seed yayılımından küçük kazanç, kazanç değildir.

## 6. Öğreniyor ama yetmiyorsa

Çare seçmeden önce hangi farkın baskın olduğunu bul:

- **Eğitim hatası hedefin üstünde:** daha büyük ya da daha iyi önceden eğitilmiş model, daha uzun eğitim, daha az düzenlileştirme, daha iyi optimizasyon ya da daha iyisine izin vermeyecek kadar gürültülü etiket (insanların uyuşma oranını ölç).
- **Eğitim iyi, doğrulama zayıf:** daha çok ya da daha iyi veri, artırma, düzenlileştirme.
- **Doğrulama iyi, gerçek kullanım zayıf:** doğrulama seti gerçeği temsil etmiyor. Yeniden kur.
- Sonra hataları okuyup grupla. En kötü sınıfın etiketlerini düzeltmek çoğu zaman bir haftalık mimari işinden iyidir.
