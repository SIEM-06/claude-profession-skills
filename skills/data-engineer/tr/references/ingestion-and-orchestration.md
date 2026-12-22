# Veri alma ve orkestrasyon

Veri getirirken, iş zamanlarken ya da backfill planlarken oku.

## 1. Değişiklik kendini nasıl gösteriyor?

| Kaynağın sunduğu | Yöntem | Tuzak |
|---|---|---|
| Küçük tablo | Her seferinde tam kopya | Bir gün yetmeyene kadar iyidir; süreyi izle |
| Güvenilir `updated_at` | Son işaretten (high-water mark) beri, biraz örtüşmeyle oku | Silmeleri ve sütunu güncellemeyi unutan değişiklikleri kaçırır |
| Yalnızca artan kimlik | Yeni kimlikleri ekle | Güncellemeleri kaçırır |
| İşlem günlüğü (CDC) | Debezium gibi günlük tabanlı araç ya da yönetilen servis | İlk kopyadan akışa geçiş, şema değişiklikleri; okuyucu durursa MySQL hâlâ gereken günlüğü siler, PostgreSQL **kaynağın** diski dolana kadar tutar (slot gecikmesinde alarm kur, `max_slot_wal_keep_size` ayarla) |
| Dosyalar | Manifest ile işle | Yarım yazılmış, yeniden gönderilmiş ya da adı değişmiş dosya |
| Olaylar | Topic tüket | Tekrar, sıra, geç varış |
| API | İmleçle (cursor) ya da zaman penceresiyle sayfala | Sınırlar, okurken değişen sayfalar |

**Silmeleri her zaman sor.** Seçenekler: CDC, soft delete sütunu ya da bütün anahtarların düzenli karşılaştırılması.

**High-water mark:** yalnızca yükleme başarılı olduktan sonra kaydet. Kaynağın saatini kullan. Örtüşmeyle (örneğin bir saat) yeniden oku ve tekrarları anahtarla ele, çünkü uzun transaction'lar daha geç zaman damgalı satırlar okunduktan sonra commit edilir.

## 2. API okumak

```python
import random, time
from collections.abc import Iterator
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone
import requests

RETRY = {429, 500, 502, 503, 504}

MAX_WAIT = 300.0        # longer than this: give up and let the scheduler retry later

def _wait(resp, attempt: int) -> float:
    header = (resp.headers.get("Retry-After") or "").strip() if resp is not None else ""
    if header:
        if header.isdecimal():
            return float(header)
        try:
            when = parsedate_to_datetime(header)
            when = when if when.tzinfo else when.replace(tzinfo=timezone.utc)
            return max(0.0, (when - datetime.now(timezone.utc)).total_seconds())
        except (TypeError, ValueError):
            pass
    return min(60.0, 2 ** attempt) * random.uniform(0.5, 1.0)

def get(session: requests.Session, url: str, params: dict, attempts: int = 6) -> dict:
    reason: object = None
    for attempt in range(attempts):
        resp = None
        try:
            resp = session.get(url, params=params, timeout=(5, 60))
            if resp.status_code not in RETRY:
                resp.raise_for_status()                  # 4xx: a real mistake, fail now
                return resp.json()
            reason = f"HTTP {resp.status_code}"
        except requests.exceptions.SSLError:
            raise                                        # a certificate problem does not go away by waiting
        except (requests.ConnectionError, requests.Timeout, requests.exceptions.ChunkedEncodingError) as e:
            reason = e
        if attempt < attempts - 1:
            wait = _wait(resp, attempt)
            if wait > MAX_WAIT:
                raise RuntimeError(f"server asks to wait {wait:.0f} s: {url}")
            time.sleep(wait)
    raise RuntimeError(f"gave up after {attempts} attempts: {url}: {reason}")

def pages(session, url, params) -> Iterator[dict]:
    cursor, seen = None, set()
    while True:
        body = get(session, url, {**params, **({"cursor": cursor} if cursor else {})})
        yield body                                       # the whole response: save it, then read body["items"]
        cursor = body.get("next_cursor")
        if not cursor:
            return
        if cursor in seen:
            raise RuntimeError("the API returned the same cursor twice")
        seen.add(cursor)
```

Alan adlarını API'ye uyarla. Dönüştürmeden önce **ham yanıtı** yükleme zamanı ve istek parametreleriyle sakla; ayrıştırıcı yanlış çıktığında API'ye yeniden ihtiyaç duymazsın. Okuma sırasında veri değişirse offset ile sayfalama satır atlar ya da tekrarlar; imleci ya da kapalı zaman pencerelerini tercih et.

## 3. Dosyalar

Ad kalıbını, boyutu, sağlamayı, başlığı, karakter kodlamasını, ayırıcıyı ve varsa kontrol dosyasına göre satır sayısını kontrol et. İşlenen her dosyayı kaydet (ad, hash, satır, zaman); yeniden gönderim böyle tanınır. Bütün sütunları ham katmana metin olarak al, sonra çevir; tip tahmini baştaki sıfırları ve uzun kimlikleri bozar.

## 4. Olaylar ve akış

Saniyeler içinde yapılan bir işin değeri varsa akış kullan. Yoksa küçük toplu işler daha basit ve ucuzdur.

- **En az bir kez** teslim varsay: her olayın tekil kimliği var, tüketici tekrarları eler ya da upsert yapar. "Tam bir kez" tek sistemin içinde geçerlidir, dışarıya yaptığın çağrılarda değil.
- Sıra yalnızca bölüm (partition) içinde garantidir. Sırası önemli varlığa göre bölümle.
- **Olay zamanını** işlenme zamanından ayır. Pencereler watermark ile olay zamanını kullanır; sonradan gelenlere ne olacağına karar ver (güncelle, yan tablo, at ve say).
- Offset'i yazmadan sonra commit et.
- Nedeni, alarmı ve denenmiş yeniden oynatma yolu olan dead-letter kuyruğu.
- Tüketici gecikmesini izle. Saklama süresi, hafta sonu dahil en uzun olası kesintiyi aşmalı.
- Uyumluluk kurallı şema kayıt servisi. İsteğe bağlı alan ekle, var olanın anlamını asla değiştirme.
- Veritabanına yazmak **ve** olay yayımlamak birbirinden kopabilen iki yazmadır. Outbox tablosu ya da CDC kullan.

## 5. Orkestrasyon

- Görev, tek başına yeniden çalıştırılabilen tek iş yapar. Çek, yükle, dönüştür, test et, yayımla.
- **Tarih saatten değil zamanlayıcıdan gelir.** Airflow'da `datetime.now()` değil `data_interval_start` ve `data_interval_end`.
- Orkestratör işi başlatır ve izler; ağır hesap ambarda ya da motorda yapılır.
- Görevler arasında veri değil başvuru (yol, tablo adı) aktar.
- Her hatta artan beklemeli yeniden deneme, zaman aşımı, sınırlı paralel çalışma ve sahibine giden alarm koy.
- Sabit aralık ("3:00'te başlar, öteki bitmiş olmalı") yerine veriye bağımlılığı (tablo güncellendi) tercih et.

```python
# Airflow 3 style (authoring imports come from airflow.sdk). Check your version's docs.
import pendulum
from airflow.sdk import CronDataIntervalTimetable, dag, task

# A bare "@daily" or cron string in Airflow 3 gives start == end by default: an EMPTY window.
@dag(schedule=CronDataIntervalTimetable("0 0 * * *", timezone="UTC"),
     start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
     catchup=False, max_active_runs=1, default_args={"retries": 3, "retry_exponential_backoff": True})
def orders_daily():
    @task
    def extract(data_interval_start=None, data_interval_end=None) -> str:
        path = f"raw/orders/dt={data_interval_start:%Y-%m-%d}/"
        # read [start, end), write to `path`, replacing it completely
        return path

    @task
    def load(path: str) -> None: ...

    load(extract())

orders_daily()
```

Airflow 3, kopyalanan kodu bozacak biçimde 2'den farklıdır (import'lar, `execution_date` gibi kaldırılan değişkenler, cron takvimlerinde aralığın belirlenmesi, görevlerden üst veri veritabanına doğrudan erişim olmaması). Yükseltme notlarını oku ve güvenmeden önce aralığı bir kez yazdır.

## 6. Backfill

1. Nedenini, hangi aralığı, hangi alt tabloları ve kime haber verileceğini yaz.
2. Bir günü dene. Eskiyi ve yeniyi karşılaştır, farkları açıkla.
3. Kopyaya yaz ya da eski halin geri getirilebildiğinden emin ol (time travel, kopya).
4. Parça parça, sınırlı paralellikle, yoğun saat dışında çalıştır.
5. Alt tabloları sırayla yeniden kur.
6. Mutabakat yap, yayımla, hangi rakamların değiştiğini kullanıcılara söyle.

Bugünkü mantıkla eski veriye yapılan backfill, bugünkü referans verinin **o günkü** halini ister; yoksa geçmiş yeniden yazılır. Hangisinin istendiğine karar ver.
