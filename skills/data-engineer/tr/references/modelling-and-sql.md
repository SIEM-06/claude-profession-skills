# Modelleme ve SQL

Tablo tasarlarken, dönüşüm yazarken, geçmiş saklarken ya da dbt kullanırken oku.

## 1. Katmanlar

| Katman | İçinde ne var | Kural |
|---|---|---|
| Ham (bronze) | Alındığı haliyle veri, yükleme zamanı ve kaynakla | Asla düzenlenmez; ekleme ya da tarihli kopya |
| Staging (silver) | Kaynak tablo başına bir tablo: yeniden adlandırılmış, tiplenmiş, tekilleştirilmiş | İş mantığı ve join yok |
| Mart (gold) | Olgular, boyutlar, metrikler | İnsanların sorguladığı yer; test edilmiş ve belgelenmiş |

Adlar ekipten ekibe değişir. Önemli olan: temizlik **bir kez** yapılır ve üstteki her şey hamdan yeniden kurulabilir.

## 2. Beş adımda yıldız şema

1. İş süreci (sipariş verildi, ödeme alındı, stok sayıldı).
2. **Tane:** "sipariş satırı başına bir satır". Yararlı olan en ince taneyi al.
3. Boyutlar: kim, ne, nerede, ne zaman, nasıl.
4. Olgular: o tanedeki sayılar. Taneleri karıştırma: her sipariş satırına yazılan sipariş düzeyindeki kargo ücreti birkaç kez toplanır. Dağıt ya da kendi tablosunu ver.
5. Anahtarlar: boyutlara kendi vekil anahtarını ver, kaynak anahtarı yanında tut. Sıra numarası yerine kaynak sistem ve iş anahtarının (tip 2'de ayrıca `valid_from`) hash'ini tercih et: tablo yeniden kurulunca numaralar değişir ve onları saklamış her olgu yanlış satırı gösterir.

| Olgu türü | Satır başına | Örnek |
|---|---|---|
| İşlem | Olay | Satış |
| Dönemsel kopya | Varlık ve dönem | Günlük hesap bakiyesi (günler üzerinden toplama) |
| Biriken | İlerledikçe güncellenen süreç | Verildi, ödendi, kargolandı tarihleriyle sipariş |

Bilinmeyen üyeler için bir satır aç ("Unknown", sabit anahtarla: sayısal anahtarda -1, hash anahtarda `unknown` gibi bir sabitin hash'i); böylece inner join'de olgu kaybolmaz. Pano için geniş birleşik tablolar, yıldızdan **üretildiyse** sorun değildir.

## 3. Geçmiş

- **Tip 1:** üzerine yaz. Geçmiş bugünkü değeri gösterir.
- **Tip 2:** değişiklik başına `valid_from`, `valid_to`, `is_current` ile yeni satır. Olguyu olay zamanına göre birleştir.
- **Günlük kopya:** basit, daha büyük, çoğu zaman yeterli.

Yarı açık aralık kullan: `valid_from <= t AND t < valid_to`. `BETWEEN` sınırda iki kez eşleşir.

```sql
select f.order_id, f.amount_eur, d.segment
from fact_order f
left join dim_customer d
  on  d.customer_id = f.customer_id
  and f.ordered_at >= d.valid_from
  and (d.valid_to is null or f.ordered_at < d.valid_to);
```

Geçmiş, ilk snapshot'ın çalıştığı gün başlar; daha eski siparişler sürüm bulamaz ve segmenti boş kalır. İlk sürümün `valid_from` değerini müşterinin oluşturulma tarihine ya da erken bir sabit tarihe çek, bu kısmın varsayım olduğunu da belgede yaz.

## 4. Hatayı önleyen SQL kalıpları

**Son sürümü tut,** eşitliği tamamen bozacak sıralamayla; yoksa sonuç çalıştırmadan çalıştırmaya değişir:

```sql
select order_id, customer_id, status, amount_eur, updated_at from (
  select *, row_number() over (partition by order_id        -- without "nulls last", PostgreSQL and Snowflake
                               order by updated_at desc nulls last,         -- put an empty updated_at first
                                        _loaded_at desc nulls last, _row_hash) as rn
  from raw_orders
) t where rn = 1;
```

İki "çok" tablosunu birleştirmeden **önce topla.** Siparişi ödemelere ve kargolara doğrudan join etmek ikisini de çoğaltır:

```sql
with pay as (select order_id, sum(amount) as paid from payments group by order_id),
     shp as (select order_id, count(*) as parcels from shipments group by order_id)
select o.order_id, coalesce(pay.paid, 0) as paid, coalesce(shp.parcels, 0) as parcels
from orders o left join pay using (order_id) left join shp using (order_id);
```

Tekrarları `DISTINCT` ile onarma. Onları üreten join'i bul.

**Diğer tuzaklar**

- `LEFT JOIN` sonrası `where right_table.col = 'x'` onu inner join'e çevirir. Koşulu `ON` içine koy.
- `NOT IN (alt sorgu)` alt sorguda tek bir NULL varsa hiçbir şey döndürmez. `NOT EXISTS` kullan.
- `count(col)` NULL'ları atlar, `count(*)` atlamaz. `avg` da NULL'ları atlar.
- `a <> 'x'` NULL satırları düşürür. `is distinct from` kullan.
- Tam sayı bölmesi. Sıfıra bölme: `nullif(x, 0)`.
- Toplamların oranı ile oranların ortalaması farklıdır. Payı ve paydayı ayrı topla.
- Gün sınırı: tarihi almadan **önce** işin saat dilimine çevir.
- Olay olmayan günler görünmez. Takvim tablosundan join et.

**Bölümü tek transaction'da değiştir**

```sql
begin;
delete from mart_sales where sale_date >= :start and sale_date < :end;
insert into mart_sales (sale_date, store_id, amount_eur)
select sale_date, store_id, sum(amount_eur)
from stg_sales where sale_date >= :start and sale_date < :end
group by sale_date, store_id;
commit;
```

## 5. dbt

- Klasörler: `staging/` (`stg_kaynak__tablo`), `intermediate/`, `marts/`. `source()` yalnızca staging'de okunur, diğer her yerde `ref()`.
- View ile başla, okuma yavaşlayınca table, kurma yavaşlayınca incremental kullan.
- Her modelde en az testler: anahtarda `unique` ve `not_null`, yabancı anahtarda `relationships`, durumda `accepted_values`. Zor mantık için **unit test** (dbt 1.8 ve sonrası). Başka ekiplerin kullandığı modellere contract.

**Kendi filtrenle incremental**

```sql
{{ config(materialized='incremental', unique_key='order_id',
          incremental_strategy='merge', on_schema_change='append_new_columns') }}
select order_id, customer_id, status, amount_eur, updated_at
from {{ ref('stg_shop__orders') }}
{% if is_incremental() %}
where updated_at >= (select coalesce(
    cast({{ dbt.dateadd('day', -3, 'max(updated_at)') }} as {{ dbt.type_timestamp() }}),   -- BigQuery returns datetime
    cast('1900-01-01' as {{ dbt.type_timestamp() }})) from {{ this }})
{% endif %}
```

`coalesce` önemlidir: ilk çalıştırma hiç satır yüklemezse `max` null olur ve tablo yeşil çalıştırmalarla sonsuza kadar boş kalır. Üç günlük örtüşme geç satırları yakalar; `unique_key` örtüşmenin tekrar üretmesini önler. Daha geç gelen satırlar kaybolur, bu yüzden sayıları haftalık kaynakla karşılaştır ve bütçe izin veriyorsa ara sıra baştan kur. Kaynak pencerede aynı anahtarın iki sürümünü tutabiliyorsa önce tekilleştir, yoksa merge hata verir. Merge, kaynakta silinen satırları **asla kaldırmaz**: `deleted_at` bayrağı taşı ya da bütün anahtarları düzenli karşılaştır. Gelecek tarihli tek bir satır `max` değerini sonraki her şeyin ötesine taşır ve sonraki çalıştırmalar yeşil kalırken hiçbir şey yüklemez: bu satırları staging'de ayır. Büyük tabloda merge, hedef anahtara göre kümelenmemişse hedefin tamamını okur; hedefi asla `updated_at` ile daraltma, yoksa eski siparişin güncellemesi ikinci satır olarak eklenir.

**dbt'de tip 2 geçmiş** `snapshot` ile olur: güvenilir `updated_at` varsa `timestamp` stratejisi, yoksa `check`. Yalnızca her çalıştırmadaki durumu görür, iki çalıştırma arasındaki değişiklik kaybolur. Ham kaynağın snapshot'ını al, kalıcı silmelerin nasıl ele alındığını yaz ve asla baştan kurma: geçmiş yeniden çekilemez.

**Microbatch** (dbt 1.9 ve sonrası, olay tabloları için) dbt'nin zaman dilimlerini art arda işlemesini sağlar:

```sql
{{ config(materialized='incremental', incremental_strategy='microbatch',
          event_time='occurred_at', begin='2025-01-01', batch_size='day', lookback=3) }}
select event_id, user_id, occurred_at, kind from {{ ref('stg_app__events') }}
```

Üst modellerde de `event_time` ayarla. Yoksa dbt üst modeli filtrelemez ve her parça bütün tarihleri işler: en iyi ihtimalle yavaş olur, tek zaman dilimini silip hepsini ekleyen adaptörlerde satırlar çoğalır. Bütün zamanlar UTC'dir. Backfill: `dbt run --select my_model --event-time-start "2026-01-01" --event-time-end "2026-02-01"`; yalnızca başarısız parçaları `dbt retry` ile yinele. Bazı adaptörler `unique_key` ya da `partition_by` da ister; seninkine bak.
