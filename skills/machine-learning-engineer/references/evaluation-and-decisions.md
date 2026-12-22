# Evaluation and decisions

Read this when choosing metrics, calibrating, setting a threshold, analysing errors, explaining a model, or writing the model card.

## 1. Pick the metric from the decision

| The score is used to | Optimise | Also report |
|---|---|---|
| Act on the top N per day | Precision at N, recall at N | Lift over the current list |
| Act above a threshold | Expected cost | Precision, recall, volume of actions |
| Feed a calculation (price, expected loss) | Log loss or Brier score | Calibration curve |
| Order items | NDCG@k, MAP | Coverage, diversity |
| Predict an amount | MAE (typical error), RMSE (large errors hurt more) | Bias (mean error), error by size band |

- ROC-AUC flatters rare-event problems: with 0.1% positives, a tiny false positive rate can still bury the team in false alarms. Show precision at the operating point.
- PR-AUC depends on the positive rate. Do not compare it across datasets with different rates; its baseline is the positive rate itself.
- **MAE leads to the median, squared error to the mean.** On skewed amounts (revenue, claims) a model trained on MAE predicts totals that are too low, and so does `exp()` of a prediction made on the log scale. If totals matter, compare the sum of predictions with the sum of actuals.
- Offline metric and business metric are different things. State the assumed link and check it online.

## 2. Calibration

If somebody multiplies the score by money, 0.2 must mean 20%.

- Plot predicted against observed rate in bins with counts. Report log loss or Brier score, which reward calibration and separation together.
- Resampling and class weights shift probabilities systematically. Random forests compress them towards the middle, and boosting trained too long becomes over-confident. Models trained with log loss and stopped in time are often reasonable, but check the curve for every model.
- Fit the calibrator on data the model did not train on. Sigmoid needs less data; isotonic is more flexible and overfits when the rarer class is small. As a rough guide use sigmoid below a thousand calibration rows or a few hundred positives. `CalibratedClassifierCV` splits at random by default; for time-ordered data calibrate on a later held-out window with `CalibratedClassifierCV(FrozenEstimator(model))`.
- Recheck after deployment. Calibration breaks first when the base rate moves.

## 3. Threshold from costs

For calibrated probabilities, first ask what acting costs when it was the right call:

```text
acting costs c every time and prevents a loss L:   act when  p  >=  c / L
only wrong decisions cost anything:                act when  p  >=  cost_FP / (cost_FP + cost_FN)
```

The first line is the usual case: a review, a call, or a discount is paid for on true positives too. Example: every review costs 5, a missed fraud costs 200. Threshold = 5 / 200 = 0.025, not 0.5. With a 50 discount that saves 100, the first line gives 0.50 and the second a wrong 0.33. If the action works only some of the time, L is the loss times its success rate. If costs vary per case (the amount at stake), decide per case: act when `p × amount_saved > cost_of_action`.

With scikit-learn, tune it by cross-validation on the training data:

```python
import numpy as np
from sklearn.metrics import confusion_matrix, make_scorer
from sklearn.model_selection import TunedThresholdClassifierCV

def negative_cost(y_true, y_pred, cost_fp=5, cost_fn=200, cost_tp=5):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    return -(cost_fp * fp + cost_fn * fn + cost_tp * tp) / len(y_true)

tuned = TunedThresholdClassifierCV(
    model, scoring=make_scorer(negative_cost), cv=5,
    thresholds=np.geomspace(0.001, 0.99, 300),   # fine steps near 0, where rare events sit
).fit(X_train, y_train)
print(tuned.best_threshold_)
```

`cv=5` is right only for independent rows. For time-ordered or grouped data pass the splits used for model selection, for example `cv=list(splitter.split(X_train, y_train, groups))`, or the threshold is tuned on leaked data.

If capacity is the limit, ignore the formula: sort by expected value and take what the team can handle. Keep a "send to a person" band in the middle when both errors are expensive.

## 4. Slices and error analysis

1. Score by segment: product, region, channel, new against existing, size band, month. Show the count in each. An average hides a segment where the model is worse than nothing.
2. Take the 50 most confident errors and read them. Expect to find wrong labels, broken joins, and missing features, in that order.
3. Name a cause for each, count the causes, fix the largest.
4. Compare with the baseline case by case: what does the model newly get right, and what does it newly get wrong? The second list is what stakeholders will find.

## 5. Explaining

- **Global:** permutation importance and partial dependence on validation data.
- **Per case:** SHAP values explain **the model**, not the world. "High balance raised the score" is right; "high balance causes churn" is not supported.
- Correlated features make single attributions unstable. Explain groups.
- Reasons given to customers must be true, specific, and stable. Test: does changing the named factor change the score as stated?

## 6. Fairness

When people are affected: list the groups that matter with someone who knows the domain and the law; report error rates, selection rates, and calibration per group with counts; decide which gap matters for this harm. When base rates differ, equal error rates and calibration within groups cannot in general all hold at once, so the choice is a policy decision for accountable people. Removing the sensitive column does not remove its proxies.

## 7. Before replacing an old model

Compare on the same recent data, then shadow (score without acting), then a limited release with a rollback condition written in advance. An online test should measure the decision outcome, not AUC. Agree on the sample size before starting; the `data-scientist` skill covers test design.

## 8. Model card

```text
Name, version, date, owner
Purpose and decisions supported / uses it is not meant for
Training data: source, period, rows, exclusions, known bias
Target and label delay
Performance: overall with spread, by segment, against baseline
Operating point and expected volume
Sensitive attributes: used, excluded, tested
Limits and failure modes
Monitoring: what is watched, rollback condition, retraining trigger
```
