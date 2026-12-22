# Pipelines, versioning, and release

Read this when making training repeatable, setting up CI/CD, a registry, or releasing a new model.

## 1. What to version, and how simply

| Thing | Minimum that works | When you outgrow it |
|---|---|---|
| Code | Git, tagged releases | |
| Environment | Lock file and container image digest | Base images maintained centrally |
| Data | Immutable, dated snapshot path or table version, with row count and hash | Table format with time travel, or a data versioning tool |
| Config | Files in Git | Config service with audit |
| Model | Object storage path that is never overwritten, plus metadata file | Model registry |
| Experiments | A table | Tracking server |

Tags such as `latest` hide change. Refer to images by digest and to models by version.

**Metadata stored with each model:** version, commit, image digest, data snapshot, training period, config, seed, metrics overall and per slice, who approved it, input schema, creation time.

## 2. The training pipeline

```text
extract -> validate data -> build features -> train -> evaluate -> compare -> register -> (approve) -> release
```

- Each step reads inputs from storage and writes outputs to storage. No hidden state, so any step can be rerun.
- Steps are safe to rerun. Training snapshots, features, evaluations, and models are written under a run ID and never replaced, or an old model can no longer be rebuilt after a backfill. Overwriting the partition of a run date is right for batch **scores**, not for training data.
- Parameters come from outside: run date, data window, config version. Never `today()` inside the code.
- Fail early at data validation. Training is the expensive part.
- Keep the last N runs with their inputs for comparison.

Use the orchestrator the company already runs. A new one for a single model is rarely justified.

## 3. Tests

| When | What |
|---|---|
| Every commit, minutes | Lint, types, unit tests of features, schema tests, training on 200 rows, save and reload gives the same predictions |
| Before registering | Data checks, metric gates, slice gates, comparison with the current model, latency on real hardware |
| Before release | Service starts from the image, contract test of the API, parity between training and serving features, load test |
| After release | Smoke test with known inputs, metric watch |

Do not train to full quality in CI. CI proves the machinery works; the pipeline proves the model does.

## 4. The gate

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

- Evaluate candidate and current model on the **same recent data**. The number stored at the old model's birth is not comparable.
- Set `max_drop` from the noise: repeat the evaluation with resampling and see how much it moves.
- **Choosing the winner:** several candidates compared on the same validation set, winner confirmed once on held-out data. Without this, the luckiest model wins.
- Always include gates for critical slices.

## 5. Registry

A registry answers three questions: which versions exist, which one is live, and what is known about it. Use movable names (aliases) such as `champion` and `challenger` for the role, and tags for state such as `validation=passed`. In MLflow, stages (Staging, Production) are the older mechanism; aliases are the recommended one:

```python
from mlflow import MlflowClient
client = MlflowClient()
client.set_model_version_tag("churn", version="12", key="validation", value="passed")
client.set_registered_model_alias("churn", alias="champion", version="12")
# The deployment resolves the alias once and pins "models:/churn/12". Rollback: redeploy the previous release unit.
```

Do not let running services load `models:/churn@champion` themselves. A copy that restarts or is added by autoscaling after the alias moved would load the new model into the old image, past the canary, while its neighbours still serve the old one. Pin the version in the release, log it at start, and let Git show what was live when. A batch job that loads model and code fresh on each run may use the alias if it records the version it got.

**Do you need a feature store?** Only when several models share features **and** some are read online with low latency. Before that, one tested transformation and a well-kept table are enough. If you use one, check three things: training reads are as of a past moment, online and offline values agree (compare a daily sample), and stale features raise an alarm.

**Experiment tracking** pays from the first week: log config, data version, commit, metrics per slice, and the reason for the run. A tracking server without the data version cannot answer why two runs differ.

## 6. Release stages

| Stage | Traffic | Proves | Cannot prove |
|---|---|---|---|
| Shadow | Copy; answers are not used | Speed, errors, feature parity, size of the difference | Effect on behaviour |
| Canary | 1 to 5%, then 25%, 50% | Safety under real use | Small effects |
| A/B test | Fixed split by user | Effect on the business metric | |
| Full | 100%, old version kept warm | | |

- Write the abort conditions down **before** starting: error rate, latency, share of positive predictions, a business guard metric.
- Keep users on the same version (split by hash of user ID).
- Compare canary with a control group from the **same time**, not with yesterday.
- Changes in features or schema take three steps: the server accepts the new field alongside the old, the callers start sending it, and the old one is removed after the rollback window. A server that rejects unknown fields cannot be rolled back once callers send a new one, so change the path version (`/v2/score`) for that.

## 7. Rollback

Rollback means the previous model **with its matching feature code, schema, and threshold**. Keep these together in one release unit. Know the time it takes. Remember what cannot be rolled back: predictions already acted on, and caches or tables filled with bad scores. Have a rerun procedure for those.
