# Performance, platforms, and cost

Read this when queries or jobs are slow or expensive, or when choosing technology.

## 1. A slow query

1. Look at the plan with real numbers (`EXPLAIN ANALYZE` runs the statement; for a changing statement use a transaction and roll back, or plain `EXPLAIN`).
2. Find the step with the most time or bytes, and the first step where the estimated row count is far from the real one.
3. Fix in this order:

| Finding | Fix |
|---|---|
| Reads far more than it returns | Filter on the partition or index column **without a function around it**; select fewer columns |
| Join multiplies rows | Correct the key, aggregate first |
| Estimates far off | Refresh statistics, split the query |
| Large sort or spill to disk | Fewer columns and rows earlier; more memory last |
| Same heavy part computed many times | Materialise it |
| `where date(created_at) = '2026-01-05'` | `where created_at >= timestamptz '2026-01-05 00:00+00' and created_at < timestamptz '2026-01-06 00:00+00'` (PostgreSQL; write the zone in your dialect's literal, or the session's zone moves the day) |

**Row stores (PostgreSQL, MySQL):** indexes that match filters, then order: equality columns first, range last. Every index slows writing. **Column stores (warehouses):** partitioning and clustering by the columns that are filtered most, and few columns.

## 2. Files and partitions

- Partition by what queries filter on, usually date. Aim for partitions of a gigabyte or more. Partitioning by user ID creates millions of tiny files.
- Many small files are slow to list and open. Compact regularly.
- Sort or cluster inside partitions by the next most used filter.
- Table formats (Iceberg, Delta Lake, Hudi) add transactions, schema changes, time travel, and row-level changes to files. They also need care: compaction, expiry of snapshots, removal of orphaned files. Check which engines can write the format version you choose, not only read it.

## 3. Spark

First ask whether you need it. One machine with DuckDB or Polars handles tens to hundreds of gigabytes for many jobs, with far less operating effort.

| Sign in the UI | Meaning | Action |
|---|---|---|
| One task much longer than the rest | Skewed key | Let adaptive execution handle it; treat null or default keys separately; salt the key |
| Large shuffle | Join or grouping moves data | Filter early, broadcast the small side, bucket repeated joins |
| Spill | Partitions too big for memory | More partitions, fewer columns |
| Thousands of tiny tasks | Too many partitions or small files | Coalesce, compact |
| Driver out of memory | `collect()` or `toPandas()` on large data | Write out, or aggregate first |
| Stage computed again and again | Missing cache on a reused result | Cache, then release |

Prefer built-in functions; Python row functions are slow, vectorised ones better. Do not count rows "just to look": each action runs the plan again.

## 4. Choosing a platform

| Situation | Reasonable choice |
|---|---|
| Small company, one application database | A separate, writable PostgreSQL (or DuckDB) filled from a read replica, dbt or plain SQL, a scheduler, a BI tool. A streaming replica itself is read-only: dbt cannot build tables there |
| Files and analysis on one machine | DuckDB or Polars with Parquet |
| Several sources, several analysts | Managed cloud warehouse and managed ingestion |
| Very large, several engines, ML and BI on the same data | Object storage with an open table format |
| Reaction within seconds | A log such as Kafka and a stream processor |

Count people, not only features: who will upgrade it, who is on call? Managed connectors cost money, home-made ones cost weekends. Ask of every new tool: what will it replace?

**Decision note:** need, options, choice, reasons, what it costs per month, how to leave it, when to look again.

## 5. Cost

- Find the ten most expensive queries and pipelines. They are usually more than half of the bill.
- Common waste: full rebuild every hour for a report read weekly, dashboards refreshing at night, `SELECT *`, no partition filter, warehouse without automatic stop, unlimited time travel, unread tables.
- Require a partition filter on large tables. Set limits per query and per user.
- Show cost per table next to its number of readers. That conversation solves itself.
- **Estimate before a big job:** bytes read × price per byte, or duration × price per hour × size. Test on one partition and multiply.

## 6. Tools change

Before recommending versions or features (Airflow, dbt, Spark, Iceberg, Delta, a cloud warehouse), look up the current release and licence. Say what you checked and when.
