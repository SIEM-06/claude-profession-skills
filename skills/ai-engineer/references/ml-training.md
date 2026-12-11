# Classic ML and model training

Read this for tabular prediction, forecasting, classification with labeled data, or any work that involves training a model.

## Before training

- **Define the prediction precisely:** what is predicted, at what moment, using only information available at that moment. Most leakage comes from skipping this.
- **Baseline:** a trivial rule (majority class, last value, simple heuristic). If the model does not clearly beat it, there is no model yet.
- **Explore the data:** size, missing values, duplicates, class balance, label quality, how it changes over time. Read raw rows, not only summary statistics.

## Splitting data

- Train, validation, and test. Tune on validation, report on test, touch test rarely.
- Time-dependent data: split by time so the model is tested on the future.
- Grouped data (several rows per customer or patient): keep each group in one split.
- Fit preprocessing (scaling, encoding, imputation) on the training split only, ideally inside a pipeline object so it cannot leak.

## Choosing a model

| Data | Strong first choice |
|---|---|
| Tabular | Gradient boosted trees (XGBoost, LightGBM, CatBoost); logistic or linear regression as an interpretable baseline |
| Text classification | Embeddings plus a linear model, or a prompted LLM; fine-tune a small transformer when volume or cost demands |
| Images, audio | A pretrained model, fine-tuned; training from scratch is rarely justified |
| Time series | Naive and seasonal baselines first, then boosted trees on lag features, then specialized models |

Prefer the simplest model that meets the bar: it trains faster, fails more visibly, and is easier to explain.

## Training discipline

- Make runs reproducible: fixed seeds, pinned library versions, config in files, data version recorded.
- Track experiments (parameters, metrics, artifacts) in a tool or at least a table.
- Watch training and validation curves together. Training improves while validation worsens: overfitting (more data, regularization, simpler model, early stopping). Both poor: underfitting or a data problem.
- For deep learning: first overfit a single small batch to prove the pipeline works, then scale up. Check the learning rate before anything exotic.
- Imbalanced classes: use suitable metrics (precision/recall, PR-AUC), class weights or resampling, and choose the decision threshold from the business cost of each error type.

## When results look wrong

- **Too good:** suspect leakage. Check for features derived from the label, duplicates across splits, and future information.
- **Good offline, bad in production:** training data does not match production (different distribution, different preprocessing, stale features). Compare feature distributions between the two.
- **Unstable between runs:** dataset too small or too noisy for the conclusion; use cross-validation and report the spread.

## Responsible use

Check performance per relevant subgroup, not only overall. Document what the model was trained on, what it should not be used for, and its known limits (a short model card). For decisions that affect people, such as hiring, credit, or health, raise fairness, explainability, and legal requirements early; these depend on jurisdiction and need qualified review.
