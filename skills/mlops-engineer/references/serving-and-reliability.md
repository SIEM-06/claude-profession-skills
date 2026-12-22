# Serving, reliability, and cost

Read this when deciding how predictions reach their users, sizing a service, or reducing cost.

## 1. Choose the mode

| Mode | Choose when | Main risk |
|---|---|---|
| Batch to a table | Answers for known entities, freshness of hours is fine | Stale or missing run |
| On request | Input exists only at the moment of the request | Latency, availability |
| Streaming | Continuous events, reaction in seconds | Operating cost, ordering, duplicates |
| On device | Offline, privacy, very low latency | Updates, many device types |
| Mixed | Precompute most, compute the rest live | Two paths to keep equal |

## 2. A batch job done properly

- Input and output partitioned by run date; rerunning a date replaces that partition in one transaction.
- Write to a temporary place, check (row count, nulls, distribution), then publish. Readers never see half a result.
- Output columns: entity, score, model version, run date, created at.
- Alert when the partition for today does not exist at the agreed time.
- Consumers read "latest valid", and know what to do when it is too old.

## 3. An online service done properly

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

`load_model` is yours: it returns an object with a `score` method and a version.

- **Probes.** Keep them `async`: a plain `def` probe waits in the same thread pool as scoring, so under load Kubernetes would restart healthy copies and make the overload worse. Uvicorn opens the port only after `lifespan` has loaded the model, so give slow loads a startup probe, and add a short `preStop` delay so that traffic stops before the process does.
- **Configure logging.** By default Python drops INFO lines and the `extra` fields. Use a JSON handler at INFO and check that the prediction log really arrives. Mask personal features.
- **Threads.** Plain `def` endpoints run in a pool of 40 threads per worker, while NumPy, PyTorch, or the boosting library start threads of their own. Limit how many requests a worker scores at once (a semaphore, with 429 for the rest) and set `OMP_NUM_THREADS` or the library's setting, so that workers × requests at once × library threads stays within the cores. One library thread per request is a good start. Check that the model is safe to call from several threads. Every worker process holds its own copy of the model: memory = workers × model.
- Catching every exception keeps the service alive but can hide a bug behind fallbacks. That is why the rate of fallbacks needs an alert.

Add authentication, rate limits, and metrics at the gateway or here. Keep liveness trivial: if it checks a database, a database outage restarts every healthy copy.

## 4. Capacity

```text
requests in progress = arrival rate per second × average time in seconds      (Little's law)
copies = requests in progress ÷ requests one copy handles at once ÷ target utilisation, + spare
```

Example: 200 requests per second at 50 ms means 10 in progress. A copy handles 2 at once; at 60% target: 10 ÷ 2 ÷ 0.6 = 8.3, so 9, plus 1 to survive a failure: 10. Confirm with a load test that uses real payloads and ramps past the limit, to see **how** it breaks. Latency climbs steeply above about 70 to 80% utilisation.

## 5. Failing in a planned way

- **Timeout** on every call, shorter than the caller's.
- **Retry** only safe operations, few times, with growing random pauses, and a total time budget. Retries at three layers multiply the load during an outage.
- **Circuit breaker:** stop calling what is down.
- **Shed load** with a clear 429 instead of an endless queue.
- **Fallback ladder:** last good score, simpler model, rule, default, person. Mark the answer as a fallback, count it, alert on the rate.
- Missing feature: define per feature whether to use a default, or refuse to score.
- Test failure on purpose: switch off the feature store in staging and look.

## 6. Containers and Kubernetes

- Small base image, pinned dependencies, non-root user, no secrets or training data inside, model fetched by version or baked in (baked in gives simpler rollback, bigger image).
- Requests and limits for memory; readiness probe tied to a loaded model; start-up probe for slow loading; graceful stop that finishes running requests; disruption budget.
- Autoscale on what really limits: CPU for small models, queue length or requests in progress for GPUs. CPU is misleading for GPU services.
- Loading a large model takes minutes. Scale before the peak, keep a minimum, cache weights on the node.
- One model for a small team often does better on a managed container or model service than on its own cluster.

## 7. GPUs

- First ask whether a CPU with an optimised runtime is enough. For small models it often is.
- Batch requests on the server: a few milliseconds of waiting can multiply throughput.
- Watch memory and throughput, not the utilisation figure alone.
- Share a card between small models (hardware partitions or time slicing), with memory limits in mind.
- Interruptible machines suit training with checkpoints and batch jobs, not the only copy of a live service.

## 8. Cost

Know the **cost per thousand predictions**, by model and by team, from tagged resources. The usual waste, in order: idle GPUs, oversized instances, development resources left running, logs kept forever, retraining nobody needs, scoring entities nobody looks at. Set budgets with alerts at 50, 80, and 100%, and on a sudden rise in spending. Put hard limits on development accounts, batch jobs, and single customers. A hard limit on the account that serves production turns a busy day into an outage; use rate limits and a cheaper fallback there.
