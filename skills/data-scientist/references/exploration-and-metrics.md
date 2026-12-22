# Exploration and metrics

Read this for a first look at a dataset, when defining metrics, or when asked why a number moved.

## 1. First hour with a dataset

1. **Grain:** what is one row? Prove it: is the supposed key unique?
2. **Period and completeness:** rows per day. Gaps, jumps, a half-finished last day.
3. **Columns:** type, share missing, distinct values, minimum, maximum, most frequent. Look for placeholder values (0, -1, 999, 1970-01-01, "N/A").
4. **Read 30 random rows,** then the 10 largest and 10 smallest.
5. **Known total:** reproduce a number that the business trusts.
6. **Who is missing?** Only customers who stayed, only answered surveys, only successful requests.
7. **Distributions before averages.** For skewed amounts give median and percentiles, and the share held by the top 1%.
8. **Relations** with the outcome, split by time and the main segment.

```python
from collections.abc import Hashable
import pandas as pd

def overview(df: pd.DataFrame, key: list[str]) -> pd.DataFrame:
    nested = [c for c in df.select_dtypes("object") if df[c].map(lambda v: not isinstance(v, Hashable)).any()]
    df = df.assign(**{c: df[c].astype(str).where(df[c].notna()) for c in nested})     # lists, dicts, arrays: count as text
    print(f"{len(df):,} rows, {df.duplicated().sum():,} full duplicates, "
          f"{df.duplicated(key).sum():,} repeated keys {key}, {df[key].isna().any(axis=1).sum():,} null keys")
    out = pd.DataFrame({"dtype": df.dtypes.astype(str), "missing_%": (df.isna().mean() * 100).round(1),
                        "distinct": df.nunique()})
    out["top"] = [s.value_counts().index[0] if s.notna().any() else None for _, s in df.items()]
    num = df.select_dtypes("number")
    return out.join(num.quantile([0, .01, .5, .99, 1]).T.add_prefix("q"))
```

**Missing values:** find out why first. Missing at random is an assumption, not a fact. Report how many rows an analysis drops, and compare dropped rows with kept ones.

**Outliers:** a wrong record is corrected or removed with a note. A real extreme stays; use the median, a trimmed mean, or a log scale, and show the result with and without it.

## 2. A metric is a contract

```text
Name            Activation rate
Decides         Whether onboarding changes stay
Definition      Users with a first project within 7 days of sign-up / users who signed up
Excluded        Test accounts, staff, reactivated users
Unit, window    User; sign-up week; final 7 days after the week ends
Moves when      Onboarding, but also the channel mix
Can be gamed by Creating empty projects automatically
Guard           Share still active in week 4
Owner, source   Growth team; mart_activation
```

- One main metric per goal, plus guard metrics that must not get worse.
- Ratios hide which part moved: always show numerator and denominator.
- Good metrics react within the time of the decision. If the true goal is slow, use an early one that was shown to be linked, and check the link again now and then.

## 3. Funnels, cohorts, retention

- **Funnel:** same people through all steps, a time window, and order. State whether it counts users, sessions, or events; they give different answers.
- **Cohort:** group by start period, follow by age. Compare cohorts **at the same age**. The newest cohorts are incomplete: leave their last cells empty, not zero.
- **Retention:** "active in week N", "active in week N or later", and "active in every week" are three different metrics.
- A flat tail in the retention curve is what you look for. An average over all users hides it.
- **Lifetime value:** estimate only over a horizon you have observed, or show the assumption. Early customers usually differ from later ones.

## 4. "Why did it drop?"

1. **Is it real?** Complete data, changed tracking, changed definition, same weekdays, holidays.
2. **Is it unusual?** Compare with the normal spread of the last weeks and with last year.
3. **When exactly?** Step or slope? Overlay releases, prices, campaigns, outages, competitors, weather.
4. **Break the metric down** into factors: revenue = visitors × conversion × order value. Which one moved?
5. **Split by dimension** and separate two effects:
   - **mix:** the share of segments changed, each behaves as before;
   - **rate:** behaviour inside the segments changed.
6. Give the **contribution** of each part, adding up to the total.

```python
def mix_and_rate(before, after):
    """DataFrames indexed by segment with columns `share` (sums to 1) and `rate`. Contributions per segment."""
    b, a = (x.fillna(0) for x in before.align(after))
    overall = ((b["share"] * b["rate"]).sum() + (a["share"] * a["rate"]).sum()) / 2
    old, new = b["share"] > 0, a["share"] > 0
    out = pd.DataFrame({
        "mix": (a["share"] - b["share"]) * ((b["rate"] + a["rate"]) / 2 - overall),
        "rate": (a["rate"] - b["rate"]) * (b["share"] + a["share"]) / 2}).where(old & new, 0.0)
    out["new"] = (a["share"] * (a["rate"] - overall)).where(new & ~old, 0.0)
    out["gone"] = (-b["share"] * (b["rate"] - overall)).where(old & ~new, 0.0)
    return out        # the sum of all cells equals the change of the overall rate
```

Subtracting the overall rate matters: without it, a weak segment that grows appears as a **positive** contribution although it pulls the total down.

A segment that exists only in one period has no rate in the other, so its split between mix and rate is arbitrary; report it as "new" or "gone".

**Simpson's paradox:** the total can move opposite to every segment, purely through mix. When total and parts disagree, show both, and decide with the question at hand which one matters.

## 5. Segmentation

Begin with rules people understand (new, active, sleeping; recency, frequency, amount). Use clustering when these fail, scale the variables, try several cluster counts, and check stability on resampled data. Clustering **always** finds clusters, even in noise. A segment is useful only if somebody would treat it differently.
