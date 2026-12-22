# Monitoring, drift, and retraining

Read this when deciding what to watch, handling drift, planning retraining, or investigating a model that got worse.

## 1. Five layers

| Layer | Signals | Speed |
|---|---|---|
| Service | Error rate, latency percentiles, traffic, saturation, fallback rate | Seconds |
| Data | Arrival time, row count, nulls, ranges, new categories, schema | Minutes |
| Predictions | Score distribution, share above threshold, share of default outputs | Minutes to hours |
| Outcome | Precision, recall, calibration, error, by slice, once labels arrive | Days to months |
| Business and cost | Actions taken, overrides by people, complaints, cost per prediction | Daily |

The first three catch most real incidents, since the usual cause is a broken input, not a changed world. Build them first.

## 2. When the truth comes late

- Track the **prediction distribution** and the inputs as early warnings.
- Get a small labelled sample regularly: 100 to 200 random cases a week, checked by a person. Add extra cases near the threshold, but compute rates from the random part or with weights.
- Use early proxies (opened, returned, corrected by an agent), after checking on old data that they track the final outcome.
- Keep a small group untouched by the model where that is ethical and affordable. Otherwise the model changes the very labels it will be judged on: customers called because of a high churn score, and then staying, look like false alarms.

## 3. Drift, soberly

| Kind | Changed | Harm |
|---|---|---|
| Input drift | Who or what arrives | Perhaps none |
| Prior shift | Share of positives | Calibration and threshold are off |
| Concept drift | Relation between input and outcome | Real; only labels show it |
| Broken pipeline | Units, encoding, missing feed | Often severe; looks like drift |

```python
import numpy as np

def psi(reference, current, bins=10, eps=1e-4):
    """Population stability index for a numeric feature, with quantile bins from the reference."""
    reference, current = (np.asarray(a, float) for a in (reference, current))
    ref, cur = reference[np.isfinite(reference)], current[np.isfinite(current)]
    if len(ref) == 0 or len(cur) == 0:
        raise ValueError("no finite values to compare")
    qs = np.quantile(ref, np.linspace(0, 1, bins + 1))
    spikes = qs[1:][qs[1:] == qs[:-1]]                        # a value so frequent that it fills a whole bin
    edges = np.unique(np.r_[qs[1:-1], spikes, np.nextafter(spikes, -np.inf)])     # gets a bin of its own
    p = np.bincount(np.searchsorted(edges, ref, side="left"), minlength=len(edges) + 1) / len(ref)
    q = np.bincount(np.searchsorted(edges, cur, side="left"), minlength=len(edges) + 1) / len(cur)
    p, q = np.clip(p, eps, None), np.clip(q, eps, None)
    return float(np.sum((q - p) * np.log(q / p)))
```

- The usual reading (below 0.1 stable, 0.1 to 0.25 look, above 0.25 investigate) is a habit, not a law. Set limits from how much the feature moved between normal weeks.
- **Small samples look like drift.** Without any change, the expected value is about (bins − 1) × (1/n_reference + 1/n_current): about 0.2 with 50 current rows (empty bins push it above the formula), 0.045 with 200. Use several hundred rows per window, or fewer bins.
- With large samples, statistical tests call every tiny change significant. Use an effect size.
- With 200 features some always move. Weigh by importance, and alert on the few that matter plus the score itself.
- Watch the share of missing and infinite values separately; this function ignores them.
- Compare with the same weekday or season, not just the training set.

## 4. Alerts people respect

- Page someone only when a user is hurt now and a person can do something. Everything else goes to a ticket or a daily summary.
- Each alert says what happened, how bad, dashboard, first step of the runbook.
- Use service objectives: "99.5% of requests answered within 300 ms over 28 days", and alert on how fast the error budget is being used up.
- Review monthly: an alert ignored three times is fixed or deleted.

**Starting set for a batch model:** partition missing at the deadline; input rows ±30% against the same weekday; key feature nulls above the usual; share above threshold outside its normal range; monthly metric below the floor; cost above budget.

## 5. Retraining

Measure decay before choosing a rhythm: train on data up to month M, test on M+1, M+2, M+3. The curve shows how long a model stays good.

| Trigger | Good for | Danger |
|---|---|---|
| Schedule | Steady decay | Retrains on broken data |
| Performance fell | Labels arrive quickly | Too late with slow labels |
| Drift | Early sign | Noise |
| Known event (new product, price, law) | Planned change | Needs people who tell you |

- A retrained model passes the same gates as a new one. Never straight to production.
- Before retraining after a drop, find the cause. Retraining on a broken feed teaches the fault.
- Decide the data window (all, rolling, weighted). Test it instead of assuming.
- Leave out rows younger than the label delay. A customer who has not left **yet** looks like one who stayed, and every automatic cycle teaches the model to miss more.
- Where the model's own actions change the outcome (blocked payments, called customers), learn and measure on the untouched holdout group or correct for the action. Otherwise the model learns its own past decisions.
- If retraining no longer helps, the target, the features, or the use has changed. Go back to the framing.

## 6. "The model got worse": order of investigation

1. **Is it real?** Enough cases? Labels complete? Did the metric definition change?
2. **When did it start?** Sudden means a release or a feed; slow means the world. Overlay releases, schema changes, upstream incidents.
3. **Where?** Slice by source, region, version, customer type. A drop in one slice is nearly a diagnosis.
4. **Inputs:** compare features one by one with a good period. Nulls, units, categories.
5. **Parity:** recompute 100 live predictions offline from raw data. A difference is a pipeline bug.
6. **Then the model:** true concept change; retrain, or change the features.

Reduce the harm first (roll back, fallback, raise the threshold, pause automatic actions), then investigate.
