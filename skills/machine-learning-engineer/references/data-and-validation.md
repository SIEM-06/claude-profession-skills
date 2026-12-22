# Data, labels, and validation

Read this when defining a target, building a dataset, splitting it, or when a score looks too good or does not hold up.

## 1. Labels

- **Write the label as a query with dates in it.** "Churned" is an opinion. "No paid invoice in the 60 days after `prediction_time`, excluding accounts closed for fraud" is a label.
- **Leave a gap when action takes time.** If the retention team needs a week, predict churn that starts at least 7 days after the prediction, or the model will learn to spot customers who have already gone.
- **Wait for labels to mature.** With a 60-day window, rows from the last 60 days have no final label. Drop them; do not mark them negative.
- **Check selection.** You only see repayment for loans that were granted, and fraud labels for transactions someone reviewed. The model will be used on the ones you did not see. Say so, and consider a small random sample of unselected cases to measure it.
- **Audit by hand.** Read 50 to 100 labelled rows. If two informed people disagree on 10% of them, a model that "misses" 10% may already be at the ceiling.

## 2. Leakage: the usual suspects

| Type | Example | How to find it |
|---|---|---|
| Target in disguise | `closure_reason`, `refund_amount`, a status updated after the event | Train on each feature alone; a single feature with a near-perfect score is guilty until proven innocent |
| Future information | An aggregate computed over the whole history, including after prediction time | Rebuild the feature as of the prediction time and compare |
| Overwritten records | CRM fields that hold today's value, not the value back then | Ask whether the table keeps history; compare with a snapshot |
| Shared entities | The same patient, device, or household in train and test | Count the overlap of IDs; use grouped splits |
| Near-duplicates | Re-listed products, resent messages | Hash normalised rows, or search nearest neighbours |
| Preprocessing | Scaler, imputer, target encoder, or feature selection fitted on all rows | Put it in the pipeline; rerun and compare scores |
| Collection artefact | Positives come from one system, negatives from another | Try to predict the source; remove features that reveal it |

**Useful test:** train a classifier to tell training rows from recent production rows (adversarial validation). An AUC near 0.5 means they look alike. A high AUC names the features that differ.

## 3. Choosing the split

Ask one question: **what will be new in production?** Hold that out.

| New in production | Split |
|---|---|
| Later time (nearly always) | Train on the past, validate on the next period, test on the last period |
| New entities (customers, sites, devices) | Grouped split by entity |
| Both | Group and time: test on new entities in the later period, and report old entities separately |
| Neither, rows are truly independent | Stratified random split |

- Leave a gap between train and validation, and again before the final test period, at least as long as the full label delay: action gap, label window, and reporting lag (a chargeback can take months). Otherwise the last training labels overlap the next period, or were not yet known on the day the model would have been trained.
- Keep one final test period closed. Every look at it spends some of its value.
- Cross-validate on the development part to compare options. One split cannot tell a 0.5-point improvement from luck.

```python
from sklearn.model_selection import TimeSeriesSplit, StratifiedGroupKFold

# Rows sorted by time, one row per time step. `gap` counts ROWS, not days.
time_cv = TimeSeriesSplit(n_splits=5, gap=30)

# The same customer never appears in two folds; class balance is kept where possible.
group_cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=0)
```

When there are many rows per date (a panel), `TimeSeriesSplit` on rows will cut through a day. Split on dates instead:

```python
import numpy as np

def panel_time_splits(dates, n_splits=4, valid_days=28, gap_days=7):
    """List of (train_idx, valid_idx) for a panel: whole days only, with a gap."""
    dates = np.asarray(dates, dtype="datetime64[D]")
    if np.isnat(dates).any():
        raise ValueError("missing dates")
    end, splits = dates.max() + np.timedelta64(1, "D"), []
    for k in range(n_splits, 0, -1):
        valid_end = end - np.timedelta64((k - 1) * valid_days, "D")
        valid_start = valid_end - np.timedelta64(valid_days, "D")
        train_end = valid_start - np.timedelta64(gap_days, "D")
        train = np.flatnonzero(dates < train_end)
        valid = np.flatnonzero((dates >= valid_start) & (dates < valid_end))
        if not len(train) or not len(valid):
            raise ValueError(f"empty fold before {valid_end}: too little history")
        splits.append((train, valid))
    return splits   # a list, so several models can reuse it
```

## 4. Is the difference real?

- Report mean and spread over folds, and compare models **on the same folds**: look at the per-fold differences, not at two separate averages.
- Fold scores are not independent, since training sets overlap. Treat a standard t-test over folds as optimistic.
- For the final test set, bootstrap a confidence interval. Resample **entities**, not rows, when rows are grouped.
- With 40 positives in the test set, recall moves 2.5 points for every single case. Say the count next to the metric.

## 5. Imbalanced classes

1. Do not judge with accuracy. Use PR-AUC, recall at the precision you can afford, or expected cost.
2. Keep validation and test at the natural rate. Resampling belongs in training folds only.
3. Try nothing first: a boosted model on the natural distribution plus a chosen threshold is often as good as resampling.
4. Class weights, undersampling, and oversampling all distort predicted probabilities. If the score is used as a probability, recalibrate on natural data.
5. At very few positives (tens), question the framing: a rule, a ranking for manual review, or anomaly detection may serve better.

## 6. Small data

- Fewer candidate features, stronger regularisation, simple models.
- Repeated cross-validation (for example 5 folds, 10 repeats) and honest intervals.
- Nested cross-validation when tuning and estimating performance on the same small dataset.
- Ask whether more labels are cheaper than more modelling. A learning curve (score against training size) answers this: still rising means get data; flat means get better features.

## 7. Data checks worth automating

Row count against last period, share of nulls per column, unseen categories, ranges, duplicate keys, date freshness, label rate per period. Fail the training run when a check fails; a model trained on half a day of data will look perfectly healthy in the logs.
