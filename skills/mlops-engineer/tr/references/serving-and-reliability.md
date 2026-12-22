# Sunum, güvenilirlik ve maliyet

Tahminlerin kullanıcıya nasıl ulaşacağına karar verirken, servis boyutlandırırken ya da maliyeti düşürürken oku.

## 1. Biçimi seç

| Biçim | Ne zaman | Ana risk |
|---|---|---|
| Tabloya toplu | Bilinen varlıklar için yanıt, saatlik tazelik yeter | Bayat ya da eksik çalıştırma |
| İstek üzerine | Girdi ancak istek anında var | Gecikme, erişilebilirlik |
| Akış | Sürekli olay, saniyeler içinde tepki | İşletme maliyeti, sıra, tekrar |
| Cihaz üstü | Çevrimdışı, mahremiyet, çok düşük gecikme | Güncelleme, çok cihaz türü |
| Karma | Çoğunu önceden hesapla, kalanını canlı | Eşit tutulacak iki yol |

## 2. Doğru yapılmış toplu iş

- Girdi ve çıktı çalışma tarihine göre bölümlenir; bir tarihi yeniden çalıştırmak o bölümü tek transaction'da değiştirir.
- Geçici yere yaz, kontrol et (satır sayısı, boşlar, dağılım), sonra yayımla. Okuyan asla yarım sonuç görmez.
- Çıktı sütunları: varlık, skor, model sürümü, çalışma tarihi, oluşturulma zamanı.
- Bugünün bölümü kararlaştırılan saatte yoksa alarm ver.
- Tüketiciler "geçerli son"u okur ve çok eskiyse ne yapacağını bilir.

## 3. Doğru yapılmış çevrimiçi servis

```python
import logging, math, os, time, uuid
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field

log = logging.getLogger("scoring")
state: dict = {}

class Features(BaseModel):
    model_config = ConfigDict(extra="forbid")               # unknown fields are an error; needs a versioned path
    tenure_days: int = Field(ge=0, le=36500)
    orders_30d: int = Field(ge=0)

class Score(BaseModel):
    request_id: str
    score: float
    model_version: str
    fallback: bool = False

@asynccontextmanager
async def lifespan(app: FastAPI):
    state["model"], state["version"] = load_model(os.environ["MODEL_URI"])   # fail at start, not at request
    state["model"].score(tenure_days=1, orders_30d=0)                        # warm up
    yield
    state.clear()

app = FastAPI(lifespan=lifespan)

@app.get("/livez")
async def livez(): return {"ok": True}                      # the process runs; async, so never queued behind /score

@app.get("/readyz")
async def readyz(response: Response):                       # it can take traffic
    if "model" not in state:
        response.status_code = 503
    return {"ready": "model" in state}

@app.post("/v1/score")
def score(f: Features) -> Score:                            # plain def: runs in a thread, does not block the loop
    rid, start = str(uuid.uuid4()), time.perf_counter()
    try:
        value, fallback = float(state["model"].score(**f.model_dump())), False
        if not math.isfinite(value):
            raise ValueError("model returned a non-finite score")
    except Exception:
        log.exception("scoring failed", extra={"request_id": rid})
        if (default := os.getenv("FALLBACK_SCORE")) is None:
            raise HTTPException(503, "scoring unavailable")
        value, fallback = float(default), True              # visible, so it can be counted and alerted on
    log.info("scored", extra={"request_id": rid, "model_version": state["version"], "score": value,
                              "features": f.model_dump(), "fallback": fallback, "ms": 1000 * (time.perf_counter() - start)})
    return Score(request_id=rid, score=value, model_version=state["version"], fallback=fallback)
```

`load_model` sana aittir: `score` metodu olan bir nesne ve sürüm döndürür.

- **Probe'lar.** `async` kalsınlar: düz `def` probe, skorlamayla aynı thread havuzunda sıra bekler; yük altında Kubernetes sağlıklı kopyaları yeniden başlatır ve yükü ağırlaştırır. Uvicorn portu ancak `lifespan` modeli yükledikten sonra açar; yavaş yüklemeye startup probe ver, trafik süreçten önce kesilsin diye kısa bir `preStop` gecikmesi ekle.
- **Kayıtları ayarla.** Python varsayılan olarak INFO satırlarını ve `extra` alanlarını atar. INFO düzeyinde JSON handler kullan, tahmin kaydının gerçekten ulaştığını kontrol et. Kişisel özellikleri maskele.
- **Thread'ler.** Düz `def` uçlar işçi başına 40 thread'lik havuzda çalışır; NumPy, PyTorch ya da boosting kütüphanesi kendi thread'lerini açar. Bir işçinin aynı anda skorladığı isteği sınırla (semafor, fazlasına 429) ve `OMP_NUM_THREADS` ya da kütüphanenin ayarıyla işçi × aynı anda istek × kütüphane thread'i sayısını çekirdek sayısı içinde tut. İstek başına bir kütüphane thread'i iyi bir başlangıçtır. Modelin birkaç thread'den çağrılmaya uygun olduğunu kontrol et. Her işçi süreci modelin kendi kopyasını tutar: bellek = işçi × model.
- Her hatayı yakalamak servisi ayakta tutar ama bir hatayı yedek yanıtların arkasına gizleyebilir. Yedek oranının alarm istemesi bundandır.

Kimlik doğrulama, hız sınırı ve metrikleri ağ geçidinde ya da burada ekle. Liveness basit kalsın: veritabanını kontrol ederse, veritabanı kesintisi bütün sağlıklı kopyaları yeniden başlatır.

## 4. Kapasite

```text
süren istek = saniyede gelen istek × saniye olarak ortalama süre      (Little yasası)
kopya = süren istek ÷ bir kopyanın aynı anda işlediği ÷ hedef doluluk, + yedek
```

Örnek: 50 ms süren saniyede 200 istek, 10 süren istek demektir. Bir kopya aynı anda 2 istek işliyor; %60 hedefle: 10 ÷ 2 ÷ 0,6 = 8,3, yani 9, bir arızaya dayanmak için 1 daha: 10. Gerçek içerikli, sınırı aşana kadar artan yük testiyle doğrula ve **nasıl** bozulduğunu gör. Yaklaşık %70-80 doluluğun üstünde gecikme dik yükselir.

## 5. Planlı biçimde bozulmak

- Her çağrıda, çağıranınkinden kısa **zaman aşımı.**
- Yalnızca güvenli işlemleri, az sayıda, büyüyen rastgele beklemelerle ve toplam süre bütçesiyle **yeniden dene.** Üç katmandaki yeniden deneme kesintide yükü katlar.
- **Devre kesici:** çökmüş olanı çağırmayı bırak.
- Sonsuz kuyruk yerine net bir 429 ile **yük at.**
- **Yedek merdiveni:** son iyi skor, basit model, kural, varsayılan, insan. Yanıtı yedek diye işaretle, say, oranında alarm kur.
- Eksik özellik: özellik bazında varsayılan mı kullanılacak yoksa skor verilmeyecek mi, tanımla.
- Bozulmayı bilerek test et: staging'de feature store'u kapat ve bak.

## 6. Konteyner ve Kubernetes

- Küçük temel imaj, sabitlenmiş bağımlılıklar, root olmayan kullanıcı, içinde sır ya da eğitim verisi yok; model sürümle indirilir ya da imaja gömülür (gömmek geri almayı kolaylaştırır, imajı büyütür).
- Bellek istek ve sınırları; yüklenmiş modele bağlı readiness probe; yavaş yükleme için startup probe; süren istekleri bitiren düzgün kapanış; disruption budget.
- Gerçekten sınırlayan şeye göre ölçekle: küçük modelde CPU, GPU'da kuyruk uzunluğu ya da süren istek. GPU servislerinde CPU yanıltır.
- Büyük modelin yüklenmesi dakikalar sürer. Tepeden önce ölçekle, alt sınır tut, ağırlıkları düğümde önbelleğe al.
- Küçük ekibin tek modeli çoğu zaman kendi kümesinden çok yönetilen konteyner ya da model servisinde daha rahattır.

## 7. GPU'lar

- Önce optimize edilmiş çalışma ortamıyla CPU'nun yetip yetmediğini sor. Küçük modellerde çoğu zaman yeter.
- İstekleri sunucuda batch'le: birkaç milisaniye bekleme hızı katlayabilir.
- Yalnızca kullanım yüzdesini değil belleği ve hızı izle.
- Kartı küçük modeller arasında paylaştır (donanım bölmesi ya da zaman paylaşımı), bellek sınırını unutma.
- Kesintiye uğrayabilen makineler checkpoint'li eğitime ve toplu işe uygundur, canlı servisin tek kopyasına değil.

## 8. Maliyet

Etiketlenmiş kaynaklardan model ve ekip bazında **bin tahmin başına maliyeti** bil. Olağan israf, sırasıyla: boş duran GPU, gereğinden büyük makine, açık unutulan geliştirme kaynağı, sonsuza kadar saklanan kayıt, kimsenin ihtiyaç duymadığı yeniden eğitim, kimsenin bakmadığı varlıkları skorlamak. Bütçe koy, %50, %80 ve %100'de ve harcama aniden arttığında alarm kur. Kesin sınırı geliştirme hesaplarına, toplu işlere ve tek tek müşterilere koy. Canlı servisin hesabındaki kesin sınır, yoğun bir günü kesintiye çevirir; orada hız sınırı ve daha ucuz bir yedek kullan.
