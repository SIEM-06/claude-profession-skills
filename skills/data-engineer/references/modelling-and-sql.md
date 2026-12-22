# Modelling and SQL

Read this when designing tables, writing transformations, keeping history, or using dbt.

## 1. Layers

| Layer | Holds | Rule |
|---|---|---|
| Raw (bronze) | Data as received, with load time and source | Never edited; append or dated snapshot |
| Staging (silver) | One table per source table: renamed, typed, deduplicated | No business logic, no joins |
| Marts (gold) | Facts, dimensions, metrics | What people query; tested and documented |

Names differ between teams. What matters: cleaning happens **once**, and everything above can be rebuilt from raw.

## 2. Star schema in five steps

1. Business process (order placed, payment received, stock counted).
2. **Grain:** "one row per order line". Take the finest useful one.
3. Dimensions: who, what, where, when, how.
4. Facts: numbers at that grain. Do not mix grains: order-level shipping cost on every order line will be summed several times. Allocate it, or give it its own table.
5. Keys: own surrogate key for dimensions, source key kept beside it. Prefer a hash of source system and business key (plus `valid_from` for type 2) to a running number: numbers change when the table is rebuilt, and every fact that stored them then points to the wrong row.

| Fact type | One row per | Example |
|---|---|---|
| Transaction | Event | Sale |
| Periodic snapshot | Entity and period | Balance per account per day (do not sum over days) |
| Accumulating | Process, updated as it moves | Order with dates for placed, paid, shipped |

Unknown members get a row ("Unknown", with a fixed key: -1 for numeric keys, the hash of a constant such as `unknown` for hash keys) so that facts are never lost in an inner join. Wide joined tables for a dashboard are fine if built **from** the star.

## 3. History

- **Type 1:** overwrite. History shows today's value.
- **Type 2:** new row per change with `valid_from`, `valid_to`, `is_current`. Join facts on the time of the event.
- **Daily snapshot:** simple, bigger, often good enough.

Use half-open intervals: `valid_from <= t AND t < valid_to`. `BETWEEN` matches twice on the boundary.

```sql
select f.order_id, f.amount_eur, d.segment
from fact_order f
left join dim_customer d
  on  d.customer_id = f.customer_id
  and f.ordered_at >= d.valid_from
  and (d.valid_to is null or f.ordered_at < d.valid_to);
```

History starts on the day the first snapshot ran, so older orders find no version and get an empty segment. Set the first version's `valid_from` to the customer's creation date or an early fixed date, and say in the documentation that this part is assumed.

## 4. SQL patterns that prevent errors

**Keep the latest version** with a complete tie-break, or the result changes between runs:

```sql
select order_id, customer_id, status, amount_eur, updated_at from (
  select *, row_number() over (partition by order_id        -- without "nulls last", PostgreSQL and Snowflake
                               order by updated_at desc nulls last,         -- put an empty updated_at first
                                        _loaded_at desc nulls last, _row_hash) as rn
  from raw_orders
) t where rn = 1;
```

**Aggregate before joining** two "many" tables. Joining orders to payments and to shipments directly multiplies both:

```sql
with pay as (select order_id, sum(amount) as paid from payments group by order_id),
     shp as (select order_id, count(*) as parcels from shipments group by order_id)
select o.order_id, coalesce(pay.paid, 0) as paid, coalesce(shp.parcels, 0) as parcels
from orders o left join pay using (order_id) left join shp using (order_id);
```

Do not repair duplicates with `DISTINCT`. Find the join that made them.

**Other traps**

- `where right_table.col = 'x'` after a `LEFT JOIN` turns it into an inner join. Put the condition in `ON`.
- `NOT IN (subquery)` returns nothing if the subquery holds one NULL. Use `NOT EXISTS`.
- `count(col)` skips NULL, `count(*)` does not. `avg` skips NULL as well.
- `a <> 'x'` drops NULL rows. Use `is distinct from`.
- Integer division. Division by zero: `nullif(x, 0)`.
- A ratio of sums differs from an average of ratios. Aggregate numerator and denominator separately.
- Day boundaries: convert to the business time zone **before** taking the date.
- Days without events do not appear. Join from a calendar table.

**Replace a partition in one transaction**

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

- Folders: `staging/` (`stg_source__table`), `intermediate/`, `marts/`. Only staging reads `source()`, all others use `ref()`.
- Start with views, use tables when reading is slow, incremental when building is slow.
- Minimum tests on each model: `unique` and `not_null` on the key, `relationships` for foreign keys, `accepted_values` for status. **Unit tests** (dbt 1.8 and later) for difficult logic. Contracts for models used by other teams.

**Incremental with your own filter**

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

The `coalesce` matters: if the first run loaded no rows, `max` is null and the table would stay empty for ever, with green runs. The three-day overlap catches late rows; `unique_key` keeps the overlap from duplicating. Rows later than that are lost, so compare counts with the source weekly, and rebuild fully from time to time if that is affordable. If the source can hold two versions of one key in the window, deduplicate first or the merge fails. A merge **never removes** rows deleted at the source: carry a `deleted_at` flag, or compare all keys regularly. One row dated in the future moves `max` past everything that follows, and later runs load nothing while staying green: set such rows aside in staging. On a large table the merge reads the whole target unless it is clustered by the key; never narrow the target by `updated_at`, or an update to an old order is inserted as a second row.

**Type 2 history in dbt** is a `snapshot`: strategy `timestamp` with a reliable `updated_at`, otherwise `check`. It sees only the state at each run, so changes between two runs are lost. Snapshot the raw source, state how hard deletes are treated, and never rebuild it from scratch: the past cannot be fetched again.

**Microbatch** (dbt 1.9 and later, for event tables) lets dbt process one time slice after another:

```sql
{{ config(materialized='incremental', incremental_strategy='microbatch',
          event_time='occurred_at', begin='2025-01-01', batch_size='day', lookback=3) }}
select event_id, user_id, occurred_at, kind from {{ ref('stg_app__events') }}
```

Set `event_time` on the parent models too. Without it dbt does not filter the parent, so every batch processes all dates: slow at best, and duplicated rows on adapters that delete one time slice and insert the rest. All times are UTC. Backfill with `dbt run --select my_model --event-time-start "2026-01-01" --event-time-end "2026-02-01"`, and repeat only failed batches with `dbt retry`. Some adapters need `unique_key` or `partition_by` as well; check yours.
