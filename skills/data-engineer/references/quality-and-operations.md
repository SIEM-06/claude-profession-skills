# Data quality, contracts, and operations

Read this when adding tests, agreeing on interfaces, handling an incident, or dealing with sensitive data.

## 1. Tests by value for effort

| Test | Catches | On failure |
|---|---|---|
| Key unique and not null | Duplicates from joins and reruns | Stop |
| Freshness of source | Feed did not arrive | Stop or warn |
| Volume against the same weekday | Partial load, double load | Warn; stop on extremes |
| References exist | Lost dimension rows | Warn with a limit |
| Accepted values | New status upstream | Warn |
| Totals equal the source | Lost or doubled money | Stop for finance |
| Business rule (`shipped_at >= paid_at`) | Logic and source errors | Depends |
| Distribution of key columns | Unit or currency change | Warn |

- **Stop** when wrong data is worse than old data. **Warn** otherwise. Decide this with the consumer.
- **Write, test, publish:** build into a hidden table, test, then swap. Consumers never see an untested state. `dbt build` alone does not do this: it replaces the table first and tests afterwards, and a failure stops only the models downstream. Build into a separate schema or branch and swap after the tests pass.
- Set limits from history. A test that always fails teaches people to ignore tests.
- Failing rows are saved, so the investigation starts with examples.

## 2. Reconciliation

Compare per day and source: row count, distinct keys, sums of the main amounts, minimum and maximum time.

```sql
select coalesce(s.d, t.d) as d, s.n as source_n, t.n as target_n, s.keys as source_keys, t.keys as target_keys,
       s.amt as source_amt, t.amt as target_amt
from (select order_date as d, count(*) as n, count(distinct order_id) as keys, sum(amount_eur) as amt
      from src_orders where ordered_at < :cutoff group by 1) s
full outer join (select order_date as d, count(*) as n, count(distinct order_id) as keys, sum(amount_eur) as amt
      from mart_orders where ordered_at < :cutoff group by 1) t on s.d = t.d
where s.n is distinct from t.n or s.keys is distinct from t.keys or s.amt is distinct from t.amt
order by 1;
```

Both sides need the same cut-off time, or today will always differ, and the same currency. Exact decimals must match exactly; allow a tolerance only where a currency conversion rounds. Matching row counts prove little on their own: one order twice and another missing gives the same count.

## 3. Contracts between producer and consumer

```yaml
dataset: orders
owner: shop-team            # a team, with a channel
grain: one row per order
key: [order_id]
freshness: complete by 06:00 Europe/Istanbul for the previous day
columns:
  order_id:   {type: string, required: true}
  status:     {type: string, allowed: [placed, paid, shipped, cancelled]}
  amount_eur: {type: "decimal(12,2)", required: true, meaning: "gross, including tax, before refunds"}
  email:      {type: string, sensitive: true}
deletes: soft, column deleted_at
changes: additions any time; removals and changes of meaning with 30 days notice and a new version
```

A contract works only if it is **checked in the producer's CI**. Otherwise it is a wish.

**Schema changes:** adding an optional column is safe. Renaming is: add new, fill both, move consumers, remove old. A changed meaning under the same name is the worst case, since nothing fails. Give it a new name.

## 4. When numbers do not match

1. Get both queries, time zone, filters, time of extraction.
2. Compare at the coarsest level, then split (day, country, product) until the difference is in one place.
3. Go layer by layer: source, raw, staging, mart, report. Find the first difference.
4. Take single keys that exist on one side only.
5. Usual causes: duplicates from a join, time zone, cancelled or test records, late rows, currency, refunds, a different definition. The last one is not a bug; it is a decision to be made.
6. The counts you found must **add up to** the difference. "Mostly time zones" is not finished.

## 5. Incidents

Tell users early ("the sales figures since Tuesday are wrong, do not use them, next update at 14:00"), stop the spread (pause publishing, mark the dashboard), fix, backfill, reconcile, tell them again. Then add the test that would have caught it.

**Runbook entry:** what the pipeline does, owner, source contact, rerun command, backfill command, safe to rerun: yes or no, what depends on it, known failures.

**Promise per table:** freshness, completeness, support hours. Measure it, and publish the result.

## 6. Sensitive data

- Classify columns **before** they land in raw. Dropping or tokenising personal data nobody needs is the exception to "load raw first". Keep the personal data you do need in its own table, joined by a token, so that raw files and history snapshots do not carry it and can stay unchanged when a person asks for deletion.
- Hashing an email or phone number is pseudonymisation, not anonymisation: known values can be hashed and compared. Use a keyed hash or tokens, and still treat it as personal data.
- Access by role, row and column rules in the warehouse, and access logs.
- **Deletion must reach everywhere:** raw files, snapshots, backups on their cycle, extracts, training sets. Keep a map from person to tables. In table formats with time travel, deleted rows stay in old snapshots until these expire.
- Test environments use synthetic or masked data.

## 7. Documentation people read

For each published table: one sentence on purpose, grain, owner, freshness, three example queries, known traps. For metrics: definition, formula, filters, time zone, owner. Generate lineage from code. Remove tables nobody has read for months, after asking.

## 8. Data for machine learning

- Keep history, or features as of a past moment cannot be built.
- Provide **when the value became known**, not only when it happened.
- Snapshots or table versions, so a training set can be rebuilt.
- Announce changed definitions: a dashboard user notices, a model does not.
