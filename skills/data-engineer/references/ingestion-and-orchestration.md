# Ingestion and orchestration

Read this when bringing data in, scheduling work, or planning a backfill.

## 1. How do changes show themselves?

| Source offers | Method | Trap |
|---|---|---|
| Small table | Full copy each time | Fine until it is not; watch duration |
| Reliable `updated_at` | Read since the last high-water mark, minus an overlap | Misses deletes, and updates that forget the column |
| Only an increasing ID | Append new IDs | Misses updates |
| Transaction log (CDC) | Log-based tool such as Debezium or a managed service | Snapshot plus stream handover, schema changes, if the reader stops: MySQL deletes the log it still needs; PostgreSQL keeps it until the **source** disk is full (alert on slot lag, set `max_slot_wal_keep_size`) |
| Files | Process by manifest | Half-written, resent, or renamed files |
| Events | Consume a topic | Duplicates, order, late arrival |
| API | Pages with cursor or time window | Limits, changing pages during reading |

**Always ask about deletes.** Options: CDC, soft-delete column, or a regular comparison of all keys.

**High-water mark:** store it only after the load has succeeded. Use the source's clock. Read again with an overlap (for example one hour) and remove duplicates by key, because long transactions commit after rows with later timestamps were already read.

## 2. Reading an API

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

Adapt the field names to the API. Save the **raw response** with load time and request parameters before transforming; when the parser turns out to be wrong you will not need the API again. Offset paging skips or repeats rows when data changes during reading; prefer cursors or closed time windows.

## 3. Files

Check name pattern, size, checksum, header, encoding, delimiter, and row count against a control file if there is one. Record every processed file (name, hash, rows, time), so a resend is recognised. Read all columns as text into raw, and convert afterwards; type guessing destroys leading zeros and long IDs.

## 4. Events and streaming

Use streaming when an action within seconds has value. Otherwise small batches are simpler and cheaper.

- Assume **at-least-once** delivery: every event has a unique ID and the consumer removes duplicates or upserts. "Exactly once" holds inside one system, not across your outside calls.
- Order is guaranteed only within a partition. Partition by the entity whose order matters.
- Separate **event time** from processing time. Windows use event time with a watermark; decide what happens to later events (update, side table, drop and count).
- Commit the offset after the write.
- Dead-letter queue with reason, alert, and a tested way to replay.
- Watch consumer lag. Retention must exceed your longest likely outage, weekends included.
- Schema registry with compatibility rules. Add optional fields; never change the meaning of an existing one.
- Writing to a database **and** publishing an event is two writes that can part ways. Use an outbox table or CDC.

## 5. Orchestration

- A task does one thing that can be rerun by itself. Extract, load, transform, test, publish.
- **The date comes from the scheduler, not from the clock.** In Airflow: `data_interval_start` and `data_interval_end`, not `datetime.now()`.
- The orchestrator starts and watches the work; heavy computing runs in the warehouse or an engine.
- Pass references (paths, table names) between tasks, not data.
- Set retries with growing pauses, a timeout, limited parallel runs, and an alert with owner on every pipeline.
- Prefer dependencies on data (the table was updated) over fixed gaps ("starts at 3:00, the other should be finished").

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

Airflow 3 differs from 2 in ways that break copied code (imports, removed context variables such as `execution_date`, how intervals are set for cron schedules, no direct access to the metadata database from tasks). Read the upgrade notes, and print the interval once before trusting it.

## 6. Backfills

1. Write down why, which range, which tables downstream, and who must be told.
2. Try one day. Compare old and new, explain the differences.
3. Write to a copy, or make sure the old state can be restored (time travel, snapshot).
4. Run in chunks, with limited parallelism, away from peak time.
5. Rebuild downstream in order.
6. Reconcile, publish, tell the users which figures changed.

A backfill with today's logic over old data needs today's reference data **as of then**, or history is rewritten. Decide which one is wanted.
