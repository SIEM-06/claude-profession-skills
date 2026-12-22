# Features

Read this when building, encoding, or choosing features, or when training and production disagree.

## 1. Where good features come from

Talk to the person who makes the decision today: what do they look at first? Those are the first features. Then read errors: what would have told you the right answer? Algorithms rarely invent the ratio an expert uses every day.

| Data | Features that often pay |
|---|---|
| Events per entity | Recency, frequency, amount; counts over several windows (7, 30, 90 days); trend = short window divided by long window; time since last X |
| Amounts | Ratio to the entity's own history, to its peer group, to a limit; log for heavy tails in linear models |
| Dates | Day of week, month, holiday, days to or since an event, account age. Cyclic encoding (sine and cosine) for linear and neural models; trees manage with integers |
| Categories | Frequency, target encoding, the parent level of the hierarchy |
| Text fields | Length, presence of key terms, TF-IDF reduced to a few components, embeddings |
| Location | Distance to relevant points, density, region aggregates; raw coordinates for trees |
| Relations | Count of shared device, card, or address; the neighbour's past outcome (watch leakage) |

Differences and ratios deserve explicit features. A tree can approximate `a / b`, but only with many splits.

## 2. Point-in-time correctness

Every training row must see exactly what production would have seen at that moment. This is the most common cause of "great offline, poor online".

- Store **event time** (when it happened) and **available time** (when your system knew it). Join on available time.
- Aggregates must exclude the current event, and anything after it.
- Use an as-of join, never a plain join to a table of current values.

```python
import pandas as pd

# labels: customer_id, prediction_time, y
# facts:  customer_id, available_at, balance   (append-only history)
train = pd.merge_asof(
    labels.sort_values("prediction_time"),
    facts.sort_values("available_at"),
    left_on="prediction_time", right_on="available_at",
    by="customer_id",
    direction="backward",
    allow_exact_matches=False,          # strictly before the prediction
    tolerance=pd.Timedelta(days=90),    # older than this counts as missing
)
```

A rolling aggregate that excludes the current row:

```python
tx = tx.sort_values(["customer_id", "ts"])
tx["spend_30d"] = (
    tx.set_index("ts").groupby("customer_id")["amount"]
      .rolling("30D", closed="left").sum()   # closed="left" leaves out the current event
      .to_numpy()
)
```

The assignment by position is safe only because the frame was sorted by the same keys first. Test it on three customers by hand. Four more traps:

- `groupby` drops rows whose key is null, and the assignment then fails on length. Handle null keys first.
- An empty window gives NaN, not 0. Fill with 0 only where the history is known to be complete; otherwise "unknown" turns into "no spend".
- For predictions on a fixed calendar (every Monday), do not fetch this per-event value with an as-of join: it leaves out the latest event and stays frozen at that event's date, so a customer silent for 45 days keeps an old 30-day total. Append the prediction moments to the table as rows with amount 0, then roll over the combined table and keep those rows.
- The snippet uses event time. If events reach you late, availability and recency are two conditions: count events with `available_at` before the prediction **and** `event_time` inside the window, with a range join. Rolling on the available time turns a late batch into a false burst of activity.

## 3. Encoding categories

| Cardinality | Trees | Linear models |
|---|---|---|
| Low (up to about 15) | Native categorical support or one-hot | One-hot |
| Medium | Native support or target encoding | Target encoding |
| High (IDs, postcodes) | Target encoding, frequency, hierarchy | Target encoding, hashing |

- Target encoding must be cross-fitted, or it leaks the label. scikit-learn's `TargetEncoder` cross-fits in `fit_transform`, which is what a `Pipeline` calls during training. Calling `fit(X, y).transform(X)` on the training data does **not** cross-fit. The default folds know nothing about time or groups: for time-ordered data compute the statistic from past, already known labels only, and for grouped data cross-fit by group.
- Decide what an unseen category becomes. It will happen in the first week.
- A raw ID as a feature memorises entities. Fine if the same entities return, useless for new ones.

## 4. Missing values

First ask **why** it is missing. "Never had a loan" and "the feed failed" need different handling. Tree models take NaN directly. For linear models impute inside the pipeline and add an indicator. If the missing rate differs between training and production, the feature is broken, not missing.

## 5. Same code for training and serving

The two paths drift apart whenever they are written twice (SQL for training, Python for serving). In order of preference:

1. One function or one transformation definition used by both.
2. Features computed once, written to a table, and read by both.
3. **Log the features at serving time** and train on the log. This removes skew by construction, but needs weeks of logging first.

Whatever you choose, take 1,000 production requests, recompute their features through the training path, and compare value by value. Do this before launch.

## 6. Choosing features

- Start with fewer. Each one is a dependency that can break at night.
- Use permutation importance **on validation data**. Impurity-based importance favours high-cardinality columns, and importance on training data shows what was memorised.
- Correlated features share importance: each looks weak, dropping both hurts. Permute or drop them as a group.
- Best test: remove the group, retrain, look at the per-fold difference. If it does not hurt, delete it.
- Add a column of random noise. Anything ranked below it is a candidate to go.
- Before keeping a feature, weigh gain against cost: latency, a new source, privacy exposure, how easily a person can game it.
