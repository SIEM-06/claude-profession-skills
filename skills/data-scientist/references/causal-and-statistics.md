# Causal questions and statistical models

Read this when there is no experiment, when a regression is used to explain, or when choosing a test.

## 1. First draw it

Write down what influences treatment and outcome, as a small diagram. Then decide what to adjust for.

| Role | Example (does the call reduce churn?) | Adjust? |
|---|---|---|
| Confounder: affects both | Earlier complaints | Yes |
| Mediator: on the path | Satisfaction after the call | No, for the total effect |
| Collider: caused by both | "Answered the exit survey" | No, it creates bias |
| Only affects treatment | Which agent was on shift | No; perhaps an instrument |
| Only affects outcome | Contract type | Yes, helps precision |

"Control for everything available" is therefore wrong. Use only variables measured **before** the treatment.

## 2. Designs, and what they ask you to believe

| Design | Use when | You must believe | Check |
|---|---|---|---|
| Regression, matching, weighting | Good data on why units were treated | No unmeasured confounder | Overlap, balance after weighting, sensitivity to a hidden factor |
| Difference in differences | One group changed at a known time | Without the change, both would have moved in parallel | Earlier trends, placebo dates, other groups |
| Synthetic control | One large unit treated, long history | Combination of others mirrors it | Fit before, placebo units |
| Regression discontinuity | Treatment by a cut-off score | Units cannot steer precisely around it | Density at the cut-off, other variables smooth |
| Interrupted time series | Sudden change for everyone | Nothing else happened then | Comparison series, season, autocorrelation |
| Instrument | Something random pushes treatment | It affects the outcome only through treatment | Strength; the rest needs argument |

- For difference in differences with **different start dates**, the usual two-way fixed effects regression can be badly biased when effects vary. Use an estimator built for staggered adoption.
- Similar earlier trends support the assumption; they do not prove it.
- Cluster standard errors at the level where treatment was assigned. With few clusters (under about 30 to 40), the usual ones are too small; use the wild cluster bootstrap or a small-sample correction such as CR2. Count the **treated** clusters too: with only one or a few, all of these fail, even among 50 clusters. Then compare the effect with the "effects" you get by pretending that each untreated cluster was treated.
- Report a sensitivity statement: how strong would a hidden factor have to be to remove the effect?

**Before and after alone** is the weakest design: season, trend, and **regression to the mean** (the worst shops improve anyway) all look like success.

**Say it this way:** "Assuming [belief], the campaign raised sales by about X (interval). The main threat is [threat]; [check] speaks for or against it."

## 3. Regression for explanation

- Choose variables from the diagram, not by stepwise selection. Selecting by p-value makes all following p-values invalid.
- A coefficient means: difference in outcome for one unit of X, among cases alike in the other variables **in the model**. The other coefficients in the table are usually not causal effects.
- Look at residuals against fitted values, influence of single points, and curvature. Use robust standard errors by default, clustered if rows belong together.
- Logistic regression: translate odds ratios into probability changes. An odds ratio of 2 is not "twice as likely" unless the event is rare.
- Correlated predictors make single coefficients uncertain, not the prediction. Combine them or say it.
- Interaction terms: show the effect at meaningful values, not the raw coefficient.

```python
import statsmodels.formula.api as smf

d = df[["spend", "treated", "tenure", "region", "store_id"]].dropna().astype({"treated": int})   # report how many go
fit = smf.ols("spend ~ treated + tenure + C(region)", data=d).fit(
    cov_type="cluster", cov_kwds={"groups": d["store_id"]})
print(fit.params["treated"], fit.conf_int().loc["treated"].tolist())
```

## 4. Which test?

| Compare | Usual choice | If assumptions fail |
|---|---|---|
| Two means, independent | Welch's t-test | Bootstrap; permutation test on the t statistic |
| Two means, paired | Paired t-test on differences | Bootstrap or sign-flip test of the mean difference |
| Two proportions | Interval for the difference | Fisher or Barnard for small counts |
| Several means | The comparisons planned in advance, with correction; Welch's ANOVA for an overall answer | Bootstrap |
| Categories | Chi-square | Fisher; combine rare cells |
| Relation of two numbers | Pearson with a plot | Spearman |
| Counts per time | Poisson; negative binomial when variance exceeds the mean | |
| Time until event | Kaplan-Meier, Cox | |

Rank tests (Mann-Whitney, Wilcoxon, Kruskal-Wallis) ask whether one group tends to have larger values, not whether the average differs. Do not swap them in when the question is about average revenue.

Do not run a normality test to decide; with large samples it rejects everything, with small ones nothing. Look at the plot. Independence matters far more than normality.

**Bootstrap** gives an interval for almost any statistic: resample the independent units, recompute, take percentiles (BCa when the data is skewed). It fails for extremes such as the maximum, and with fewer than about 20 to 30 units its intervals are too narrow.

## 5. Words that are often wrong

- **p-value:** probability of data at least this extreme if there were no effect (and the model holds). Not the probability that the hypothesis is true.
- **95% interval:** the method covers the true value in 95% of repetitions. In everyday reports, "values compatible with the data" is a fair description.
- **Power** computed after the test from the observed effect adds nothing. Look at the interval.
- **Bayesian** results allow "probability that B is better", given the prior. State the prior, and show another one.
- **Comparing two results:** "significant in men, not in women" does not show a difference between men and women. Test the difference.

## 6. Small numbers

Under about 30 units: show every point, use exact or permutation methods, avoid subgroups, avoid percentages ("3 of 7", not "43%"). Zero events in n cases: the upper 95% limit is 1 − 0.05^(1/n), one-sided. From about 30 cases on that is close to 3/n; with 5 cases it is 45%, not 60%.
