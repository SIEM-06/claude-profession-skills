# Hatlar, sürümleme ve yayın

Eğitimi tekrarlanabilir yaparken, CI/CD ya da registry kurarken veya yeni modeli yayınlarken oku.

## 1. Ne sürümlenir, ne kadar basitçe

| Şey | İş gören en azı | Yetmediğinde |
|---|---|---|
| Kod | Git, etiketli yayınlar | |
| Ortam | Kilit dosyası ve konteyner imajının digest'i | Merkezi bakılan temel imajlar |
| Veri | Değişmez, tarihli kopya yolu ya da tablo sürümü; satır sayısı ve hash ile | Zamanda geri gidebilen tablo biçimi ya da veri sürümleme aracı |
| Ayar | Git'teki dosyalar | Denetim izli ayar servisi |
| Model | Üzerine hiç yazılmayan depolama yolu ve üst veri dosyası | Model registry |
| Deneyler | Bir tablo | Takip sunucusu |

`latest` gibi etiketler değişikliği gizler. İmaja digest ile, modele sürümle başvur.

**Her modelle saklanan üst veri:** sürüm, commit, imaj digest'i, veri kopyası, eğitim dönemi, ayar, seed, genel ve segment bazında metrikler, onaylayan, girdi şeması, oluşturulma zamanı.

## 2. Eğitim hattı

```text
çek -> veriyi doğrula -> özellik üret -> eğit -> değerlendir -> karşılaştır -> kaydet -> (onay) -> yayınla
```

- Her adım girdisini depodan okur, çıktısını depoya yazar. Gizli durum olmadığı için her adım yeniden çalıştırılabilir.
- Adımlar güvenle yeniden çalıştırılabilir. Eğitim anlık görüntüleri, özellikler, değerlendirmeler ve modeller çalıştırma kimliğiyle yazılır ve hiç değiştirilmez; yoksa backfill'den sonra eski model yeniden kurulamaz. Çalışma tarihinin bölümünü yeniden yazmak eğitim verisi için değil, toplu **skorlar** için doğrudur.
- Parametreler dışarıdan gelir: çalışma tarihi, veri penceresi, ayar sürümü. Kodun içinde asla `today()` yok.
- Veri doğrulamada erken dur. Pahalı olan eğitimdir.
- Karşılaştırma için son N çalıştırmayı girdileriyle sakla.

Şirketin zaten kullandığı orkestratörü kullan. Tek model için yenisi nadiren gerekçelidir.

## 3. Testler

| Ne zaman | Ne |
|---|---|
| Her commit, dakikalar | Lint, tipler, özellik birim testleri, şema testleri, 200 satırla eğitim, kaydedip yükleyince aynı tahmin |
| Kaydetmeden önce | Veri kontrolleri, metrik kapıları, segment kapıları, bugünkü modelle karşılaştırma, gerçek donanımda gecikme |
| Yayından önce | Servis imajdan açılıyor, API sözleşme testi, eğitim ve servis özellikleri uyumlu, yük testi |
| Yayından sonra | Bilinen girdilerle hızlı test, metrik takibi |

CI'da tam kalitede eğitme. CI mekanizmanın çalıştığını, hat modelin çalıştığını kanıtlar.

## 4. Kapı

```python
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class Gate:
    metric: str
    limit: float | None = None            # floor, or ceiling when lower is better
    max_drop: float | None = None         # allowed drop against the current model
    higher_is_better: bool = True

def check(candidate: dict[str, float], current: dict[str, float] | None, gates: list[Gate]) -> list[str]:
    """Return reasons to block. An empty list means pass. Missing metrics block."""
    problems = []
    for g in gates:
        if g.metric not in candidate:
            problems.append(f"{g.metric}: missing"); continue
        sign = 1 if g.higher_is_better else -1
        value = candidate[g.metric]
        if value is None or not math.isfinite(value):          # None: an empty segment
            problems.append(f"{g.metric}: not a number ({value})"); continue
        if g.limit is not None and sign * value < sign * g.limit:
            problems.append(f"{g.metric}: {value:.4f} fails the limit {g.limit}")
        if g.max_drop is not None and current is not None:
            if g.metric not in current:
                problems.append(f"{g.metric}: no value for the current model"); continue
            if current[g.metric] is None or not math.isfinite(current[g.metric]):
                problems.append(f"{g.metric}: current model has no valid value"); continue
            drop = sign * (current[g.metric] - value)
            if drop > g.max_drop:
                problems.append(f"{g.metric}: {drop:.4f} worse than current, allowed {g.max_drop}")
    return problems

gates = [Gate("pr_auc", limit=0.40, max_drop=0.005),
         Gate("recall_new_customers", limit=0.50, max_drop=0.02),   # without a floor, small drops add up
         Gate("p95_ms", limit=80, max_drop=10, higher_is_better=False)]
```

- Adayı ve bugünkü modeli **aynı güncel veride** değerlendir. Eski modelin doğduğunda yazılan sayı karşılaştırılamaz.
- `max_drop` değerini gürültüden belirle: değerlendirmeyi yeniden örneklemeyle tekrarla ve ne kadar oynadığına bak.
- **Kazananı seçmek:** adayları aynı doğrulama setinde karşılaştır, kazananı ayrılmış veride bir kez doğrula. Yoksa en şanslı model kazanır.
- Kritik segmentler için her zaman kapı koy.

## 5. Registry

Registry üç soruyu yanıtlar: hangi sürümler var, hangisi canlıda, onun hakkında ne biliniyor. Rol için `champion` ve `challenger` gibi taşınabilir adlar (alias), durum için `validation=passed` gibi etiketler kullan. MLflow'da aşamalar (Staging, Production) eski mekanizmadır; önerilen alias'tır:

```python
from mlflow import MlflowClient
client = MlflowClient()
client.set_model_version_tag("churn", version="12", key="validation", value="passed")
client.set_registered_model_alias("churn", alias="champion", version="12")
# The deployment resolves the alias once and pins "models:/churn/12". Rollback: redeploy the previous release unit.
```

Çalışan servisler `models:/churn@champion` adresini kendileri yüklemesin. Alias taşındıktan sonra yeniden başlayan ya da otomatik ölçeklemeyle eklenen kopya, yeni modeli eski imaja canary'yi atlayarak yükler; komşuları ise hâlâ eskisini sunar. Sürümü yayında sabitle, açılışta kaydet, neyin ne zaman canlıda olduğunu Git göstersin. Modeli ve kodu her çalışmada baştan yükleyen toplu iş, aldığı sürümü kaydediyorsa alias kullanabilir.

**Feature store gerekli mi?** Yalnızca birkaç model özellik paylaşıyor **ve** bir kısmı düşük gecikmeyle çevrimiçi okunuyorsa. Ondan önce test edilmiş tek dönüşüm ve bakımlı bir tablo yeter. Kullanıyorsan üç şeyi kontrol et: eğitim okumaları geçmişteki bir anın haliyle yapılıyor, çevrimiçi ve çevrimdışı değerler uyuşuyor (her gün bir örnek karşılaştır), bayat özellik alarm veriyor.

**Deney takibi** ilk haftadan karşılığını verir: ayarı, veri sürümünü, commit'i, segment bazında metrikleri ve çalıştırmanın nedenini kaydet. Veri sürümü olmayan takip sunucusu iki çalıştırmanın neden farklı olduğunu açıklayamaz.

## 6. Yayın aşamaları

| Aşama | Trafik | Neyi kanıtlar | Neyi kanıtlayamaz |
|---|---|---|---|
| Shadow | Kopya; yanıtlar kullanılmaz | Hız, hatalar, özellik uyumu, farkın büyüklüğü | Davranışa etkisi |
| Canary | %1-5, sonra %25, %50 | Gerçek kullanımda güvenlik | Küçük etkiler |
| A/B testi | Kullanıcı bazında sabit bölme | İş metriğine etki | |
| Tam | %100, eski sürüm hazırda bekler | | |

- Durdurma koşullarını başlamadan **önce** yaz: hata oranı, gecikme, pozitif tahmin payı, koruyucu bir iş metriği.
- Kullanıcıyı aynı sürümde tut (kullanıcı kimliğinin hash'iyle böl).
- Canary'yi dünle değil **aynı zamandaki** kontrol grubuyla karşılaştır.
- Özellik ya da şema değişikliği üç adımdır: sunucu yeni alanı eskisinin yanında kabul eder, çağıranlar göndermeye başlar, geri alma süresi geçince eskisi kaldırılır. Bilinmeyen alanı reddeden sunucu, çağıranlar yeni alan gönderdikten sonra geri alınamaz; bunun için yol sürümünü değiştir (`/v2/score`).

## 7. Geri alma

Geri alma, önceki modele **uyan özellik kodu, şema ve eşikle birlikte** dönmektir. Bunları tek yayın biriminde tut. Ne kadar sürdüğünü bil. Geri alınamayanları unutma: üzerine işlem yapılmış tahminler, kötü skorlarla dolmuş önbellek ve tablolar. Onlar için yeniden çalıştırma yöntemin olsun.
