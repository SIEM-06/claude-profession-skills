# Performans ve ölçekleme

Bellek yetmediğinde, eğitim yavaş olduğunda, bellek ve süre hesaplarken, mixed precision, derleme ya da birden çok GPU söz konusuyken oku. Dağıtık eğitim ve compile API'leri sık değişir: o kodu yazmadan önce kurulu sürümün belgesini aç.

## 1. Kiralamadan önce hesapla

float32 ağırlık ve AdamW ile parametre başına **eğitim belleği:** 4 bayt ağırlık + 4 gradyan + 8 optimizer durumu = **16 bayt**, artı aktivasyonlar. bfloat16 autocast bu rakamı değil aktivasyonları küçültür.

| Parametre | Yalnızca ağırlık, 16 bit (çıkarım) | AdamW ile tam eğitim, aktivasyonlar hariç |
|---|---|---|
| 100 milyon | 0,2 GB | 1,6 GB |
| 1 milyar | 2 GB | 16 GB |
| 7 milyar | 14 GB | 112 GB |

Yani 7 milyar parametreli model tek bir 24 GB kartta tam eğitilmez. Çoğunu dondur (LoRA), donmuş kısmı kuantize et ya da birkaç karta böl.

Aktivasyonlar batch × uzunluk veya piksel sayısı × derinlikle büyür; görüntünün kenarı iki katına çıkınca dört katına çıkar. Tahmin etme: iki batch boyutunun her birinde tam bir adım çalıştır, `torch.cuda.reset_peak_memory_stats()` çağır, ikinci adımı çalıştır ve `torch.cuda.max_memory_allocated()` oku. İkinci adım önemlidir, çünkü AdamW durumunu ancak ilk adımın sonunda oluşturur. Doğruyu uzat, parçalanma için %10-15 pay bırak.

**Süre:** ısınmadan sonra 200 adımda saniyedeki adımı ölç. Saat = adım ÷ hız ÷ 3600. Maliyet = saat × GPU × fiyat. Güncel fiyata bak, hesabı göster.

## 2. Bellek yetmiyor: bu sırayla

1. Bir şey saklanıyor: `losses.append(loss)` her grafı tutar. `loss.item()` ya da `loss.detach()` kullan. Değerlendirmede `inference_mode` kullan: onsuz aktivasyonlar hiç gelmeyecek geri geçiş için tutulur, saklanan çıktılar da bütün grafını taşır.
2. bfloat16 autocast.
3. Gradient accumulation ile daha küçük batch.
4. Daha kısa dizi ya da düşük çözünürlük; örnekleri uzunluğa göre grupla.
5. Activation checkpointing, diğer adıyla gradient checkpointing (saklamak yerine yeniden hesapla): çok daha az bellek, belirgin yavaş adım.
6. `scaled_dot_product_attention` ile bellek dostu dikkat.
7. Daha az eğitilen parametre: dondur, LoRA, 8 bit optimizer.
8. GPU'lara bölme (sharding).

Adımlar boyunca düzenli artan bellek sızıntıdır (1. durum). Rastgele bir adımda biten bellek genelde tek bir çok uzun örnektir.

## 3. Darboğazı bul

```python
from torch.profiler import ProfilerActivity, profile, schedule

acts = [ProfilerActivity.CPU] + ([ProfilerActivity.CUDA] if torch.cuda.is_available() else [])
with profile(activities=acts, schedule=schedule(wait=5, warmup=3, active=5, repeat=1)) as prof:
    for step, batch in zip(range(13), loader):        # needs at least 13 batches
        train_step(batch)
        prof.step()
print(prof.key_averages().table(sort_by="self_cpu_time_total", row_limit=15))   # data loading, waiting
if torch.cuda.is_available():
    print(prof.key_averages().table(sort_by="self_device_time_total", row_limit=15))
```

Daha hızlı ilk test: **önbelleğe alınmış tek batch üzerinde döngüde eğit.** Normalden çok hızlıysa sınır veri hattıdır ve hiçbir GPU değişikliği işe yaramaz.

- **Veri sınırlıyor:** daha çok işçi, `pin_memory=True`, `persistent_workers=True`, daha küçük görüntü çözme, önceden boyutlandırılmış veri, çok sayıda küçük dosyayı parçalara paketleme, artırmayı GPU'ya taşıma.
- **Hesap sınırlıyor:** autocast, `torch.compile`, daha büyük batch, fused optimizer (`AdamW(..., fused=True)`), hızlı dikkat, hâlâ float32 kalan kısımlar için `torch.set_float32_matmul_precision("high")`, konvolüsyonel ağda `channels_last` bellek düzeni.
- **Gizli eşzamanlama:** döngüdeki `.item()`, `print(tensor)` ve `if tensor > 0` CPU'yu GPU'yu beklemeye zorlar. Her N adımda bir kaydet.
- `torch.cuda.synchronize()` olmadan yapılan GPU süre ölçümü işin bitişini değil kuyruğa girişini ölçer.
- Yüksek "GPU kullanımı" yalnızca bir şeyin çalıştığını söyler. İyileştirilecek sayı saniyedeki örnektir.

## 4. torch.compile

Model onsuz çalıştıktan sonra `model = torch.compile(model)` ekle. İlk adımlar yavaştır. Değişen girdi şekilleri yeniden derleme getirir: birkaç sabit boyuta doldur. Veriye bağlı Python akışı grafı böler. Asıl modelin ağırlıklarını kaydet (`getattr(model, "_orig_mod", model).state_dict()`), yoksa adlar sonra tutmaz. Hata ayıklarken kapatacak bir anahtar bırak, kayıp eğrisini derlenmemiş haliyle karşılaştır, yalnızca ölçülen kazanç gerçekse tut.

## 5. Birden çok GPU

| Durum | Kullan |
|---|---|
| Model ve optimizer tek GPU'ya sığıyor | `DistributedDataParallel` (DDP) |
| Sığmıyor | Bölme: FSDP2 (`fully_shard`) ya da DeepSpeed |
| Çok büyük model | Yerleşik bir kütüphaneyle tensor, pipeline ve veri paralelliğinin birleşimi |

Aksi için neden yoksa kütüphane kullan (Accelerate, Lightning, TorchTitan ve benzeri). Eski `nn.DataParallel` yeni iş için iyi seçim değildir.

**DDP kontrol listesi**

- `torchrun` ile başlat; GPU başına bir süreç. Önce her birini kendi kartına bağla: `torch.cuda.set_device(int(os.environ["LOCAL_RANK"]))`, DDP'ye de `device_ids=[local_rank]` ver. Yoksa bütün süreçler GPU 0'a yığılır.
- `DistributedSampler` kullan ve her epoch'ta `sampler.set_epoch(epoch)` çağır, yoksa sıra hep aynı olur.
- Etkin batch = GPU başına batch × GPU × biriktirme. Öğrenme oranını yeniden gözden geçir.
- Metrikler: pay ve sayıları süreçler arasında `all_reduce` ile topla, sonra böl. `DistributedSampler` tekrar eden örnekle doldurur; kesin sayı için her rank'e `Subset(data, range(rank, len(data), world_size))` ver ve sarmalanmamış `model.module` ile çalıştır. Yalnızca rank 0'da değerlendirmek diğerlerini bekletir, uzun bekleyiş zaman aşımıyla biter.
- `model.module.state_dict()` değerini yalnızca rank 0'dan kaydet; diğerleri okumadan önce barrier koy, `map_location="cpu"` ya da rank'in kendi GPU'su ile yükle.
- Güncelleme yapmayan biriktirme adımlarında `no_sync()` kullan.
- Takılma çoğu zaman rank'lerin farklı yola girmesidir: biri çöktü, birinin batch'i az kaldı ya da biri ortak çağrıyı atladı. **Bütün** rank'lerin kayıtlarına bak.
- GPU başına batch küçükse BatchNorm'u SyncBatchNorm'a çevir.

**FSDP2 işlem sırası** (güncel eğitimle doğrula): modeli kur, süreç başına tam kopya sığmıyorsa `meta` aygıtında kur; `fully_shard`'ı her büyük bloğa, sonra köke uygula; `meta` üzerinde kurduysan `to_empty(device="cuda")` çağırıp ağırlıkları yükle ya da başlat; optimizer'ı bölünmüş parametreleri tutsun diye **ondan sonra** oluştur. Hassasiyeti her şeyi autocast'e sararak değil kendi mixed precision politikasıyla belirle. `clip_grad_norm_` bölünmüş parametrelerde çalışır. Dağıtık checkpoint API'siyle kaydet, uzun çalıştırmadan önce yüklemeyi dene.

## 6. Dürüst ölçekleme

İki GPU hiçbir zaman tam iki kat hız vermez. Ölçekleme verimini yaz: N kartta hız ÷ (N × tek karttaki hız). Yaklaşık %70'in altındaysa kart eklemeden önce iletişime ve veri yüklemeye bak. Etkin batch büyüdükçe bir noktadan sonra aynı kalite için daha çok örnek de gerekir; bu yüzden yalnızca saniyedeki örneği değil **hedef kaliteye ulaşma süresini** ölç.
