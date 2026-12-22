# Experiments

Read this when planning, checking, or interpreting an A/B test.

## 1. The plan, written before the start

```text
Hypothesis     Because [evidence], we believe [change] will [move metric] for [whom]
Unit           User (not page view), assigned by hash of a stable id
Variants       A: today. B: exactly one change
Main metric    One, with definition and window
Guard metrics  What must not get worse, and by how much
Smallest effect worth having
Size, duration From the calculation below, in full weeks
Analysis       Method, exclusions, segments chosen in advance
Decision rule  Ship if ... / stop if ... / if unclear ...
```

Fill in the decision rule for the unclear result too. It is the most common one.

## 2. How many?

```python
from math import ceil
from scipy.stats import norm

def n_per_group(p: float, lift_abs: float, alpha=0.05, power=0.80) -> int:
    """Two-sided test of two proportions, equal groups."""
    q = p + lift_abs
    z = norm.ppf(1 - alpha / 2) + norm.ppf(power)
    return ceil(z**2 * (p * (1 - p) + q * (1 - q)) / lift_abs**2)

n_per_group(0.05, 0.005)     # 5.0% to 5.5%: 31,231 per group
```

- Halving the effect you want to detect needs about **four times** the sample.
- For averages: n per group ≈ 16 × variance ÷ difference² (80% power, 5% two-sided).
- **Traffic is fixed?** Turn it round: smallest detectable difference ≈ 4 × √(variance ÷ n per group), with variance p(1 − p) for a proportion.
- **Assigned by group** (shop, school, region): multiply n by the design effect 1 + (m − 1) × ICC, where m is the cluster size and ICC the similarity within clusters. With m = 50 and ICC = 0.05 you need 3.45 times as many. Clusters of very different size need more: use m × (1 + CV²) in place of m, with CV = standard deviation ÷ mean of the sizes. Under about 40 clusters, plan with t values or by simulation.
- **Assigned by user, measured per session or order:** do not use that formula. With Y and X the user's numerator and denominator and R = mean(Y) ÷ mean(X), put variance = (var(Y) + R² var(X) − 2R cov(X, Y)) ÷ mean(X)² into the formula for averages; n is then **users**.
- **Duration:** needed users = n per group × number of groups. Do not divide by daily users, because the same people come back: look up how many **different** eligible users past periods of 1, 2, 3, and 4 weeks reached. Run whole weeks, usually two or more, then wait for the metric's own window (7 days for a 7-day conversion) before reading.
- **Not enough traffic?** Test a bolder change, use a metric closer to the change, reduce variance, accept a larger smallest effect, or do not test: decide on other evidence and measure before and after with humility. Do not run an underpowered test and read tea leaves. Its "wins" are exaggerated on average.

**Variance reduction (CUPED):** subtract the part predicted by the same user's behaviour before the test. The gain depends on the correlation ρ: variance shrinks to (1 − ρ²) of its size. Use only data from **before** assignment.

## 3. Before reading any result

1. **Sample ratio check.** Planned 50/50, got 50,000 and 51,500? Chi-square p is about 2.5 in a million: something in assignment, logging, or redirects is broken. Do not interpret the test; find the cause. A strict limit such as p < 0.001 is usual here.
2. Were users really exposed? Analyse everyone assigned (or everyone who reached the point of difference, if logged the same way in both groups), never only those who "used the feature".
3. Did an A/A test, or the period before, show no difference?
4. Logging equal in both groups? Bots, staff, and outages excluded in the same way?

## 4. Analysis

```python
import numpy as np
from scipy.stats import norm

def diff_in_proportions(x_a, n_a, x_b, n_b, level=0.95):
    pa, pb = x_a / n_a, x_b / n_b
    se = np.sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)
    z = norm.ppf(0.5 + level / 2)
    d = pb - pa
    return d, (d - z * se, d + z * se)
```

- **Analyse in the unit of assignment.** Assigned by user but measured per session or order: use the delta method, or bootstrap **users**. Treating sessions as independent makes intervals too narrow.
- Skewed revenue: Welch's t-test on the mean works with large samples; check with a bootstrap. Capping extremes is fine if decided in advance. A rank test answers a different question than "does average revenue rise?".
- **Few events** (under about 10 successes or failures in a group): the formula above fails, for 0 of 20 against 0 of 20 it even claims certainty. Use `confint_proportions_2indep(x_b, n_b, x_a, n_a, method="newcomb", compare="diff")` from statsmodels, which gives ±0.16 there.
- Give absolute and relative change, each with an interval. Do not get the relative one by dividing the absolute limits by A's rate, since that rate is uncertain too. For proportions call `confint_proportions_2indep(x_b, n_b, x_a, n_a, compare="ratio", method="score")` and subtract 1 (`newcomb` exists only for `diff`). With no events in A a ratio means nothing. For other metrics bootstrap users.
- **Guard metrics:** "not significant" is not a pass. The guard passes when its interval excludes the harm agreed in the plan (non-inferiority).

| Interval | Reading |
|---|---|
| Entirely above the smallest useful effect | Ship |
| Above zero, but includes trivial effects | Real. Ship if the estimate is useful and the change is cheap to keep; otherwise weigh cost |
| Includes zero and useful effects | Unclear: the test was too small to tell |
| Includes zero, excludes useful effects | A useful effect is unlikely: drop it |
| Below zero | Harmful: stop |

The second row is the common success. `n_per_group` gives an 80% chance to exclude **zero**; if the true gain equals the smallest useful effect, the whole interval lies above that effect only 2.5% of the time. If the decision needs the whole interval above a hurdle, size the test for the expected gain minus the hurdle.

## 5. Common ways to fool yourself

- **Peeking** and stopping at the first p < 0.05: with many looks the false alarm rate climbs far above 5%. Fix the duration, or use a sequential method designed for looking.
- **Many metrics and segments.** With 20 independent comparisons and no real effect, the chance of at least one "significant" one is 64%. Correct (Holm for few, Benjamini-Hochberg for many), or call them exploratory.
- **Segment wins** after an overall zero: test the interaction, then repeat on new data.
- **Novelty and learning:** plot the effect by days since first exposure.
- **Interference:** marketplaces, social features, shared stock. One group's gain is the other's loss. Assign by region, time slot, or cluster, and analyse at that level.
- **Winner's curse:** the measured effect of tests chosen because they won is too high on average. Keep a small group without the change to check the total.
- **Several changes in B:** you learn that the bundle worked, not why.

## 6. When random assignment is impossible

Phase it in by region (chosen at random if possible), switch back and forth over time slots, use an encouragement design, or go to the methods in `causal-and-statistics.md`. Ask early; a small change to the launch plan often makes measurement possible.
