# Models, tuning, and pipelines

Read this when choosing or tuning a model, forecasting, building a recommender, or turning a notebook into code.

## 1. A complete, leak-free starting point

Tested with scikit-learn 1.10. Check the installed version first; for example, newer versions of `LogisticRegression` control regularisation differently from older ones.

```python
from sklearn.compose import make_column_selector, make_column_transformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

num = make_column_selector(dtype_include=["number", "bool"])
cat = make_column_selector(dtype_include=["category"])
assert set(num(X)) | set(cat(X)) == set(X.columns), "unselected columns would be dropped silently"

linear = make_pipeline(
    make_column_transformer(
        (make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), num),
        (OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20), cat),
    ),
    LogisticRegression(max_iter=2000),
)
boosted = HistGradientBoostingClassifier(
    learning_rate=0.05, max_iter=2000, early_stopping=True,
    categorical_features="from_dtype", random_state=0,
)

cv = StratifiedKFold(5, shuffle=True, random_state=0)   # or a time or group split; for groups also pass groups= below
for name, model in {"dummy": DummyClassifier(), "linear": linear, "boosted": boosted}.items():
    r = cross_validate(model, X, y, cv=cv, scoring=["average_precision", "roc_auc", "neg_log_loss"])
    print(f"{name:8s}", "  ".join(f"{k[5:]} {v.mean():.3f} ± {v.std():.3f}"
                                   for k, v in r.items() if k.startswith("test_")))
```

Two notes. `X` must hold categories as pandas `category` columns, with at most 255 values each for this boosted model: group rare values, encode the column (`features.md`), or use LightGBM or CatBoost. And `early_stopping=True` here carves a **random** validation part out of the training fold, which is optimistic for time-ordered or grouped data. In that case pass your own later or held-out-group set with `fit(X, y, X_val=..., y_val=...)`, which recent scikit-learn versions accept, or find the iteration count with your own folds.

## 2. Tuning gradient boosting

Order matters more than the search tool:

1. Learning rate 0.05 to 0.1, many iterations, early stopping on a validation set that respects the split.
2. Tree complexity: number of leaves (15 to 255) and minimum samples per leaf (20 to several hundred). This is where most of the gain is.
3. Row and column subsampling (0.6 to 1.0).
4. L1 and L2 regularisation.
5. Last, halve the learning rate and let iterations grow.

- Random or Bayesian search with 30 to 100 trials beats a grid. Sample learning rate and regularisation on a log scale.
- Tune on the development data only. The best score of 100 trials is biased upwards; confirm on data that no trial saw.
- Judge the gain on the same folds, by the per-fold differences between tuned and untuned. If the mean difference is small next to the spread of those differences, or too small to change the decision, stop. Look at features and labels instead.
- After choosing, refit on all development data with about the found number of iterations.

## 3. When something other than boosting

| Case | Consider |
|---|---|
| Must extrapolate beyond the training range (prices rising over years) | Linear model, or boosting on the difference or ratio. Trees predict no value beyond what they saw |
| Known direction of effect | Monotonic constraints in the boosting library |
| Counts, claim amounts, many zeros | Poisson or Tweedie objective |
| Need a range, not a point | Quantile loss, or conformal prediction on held-out data |
| Time until an event, with cases not finished yet | Survival models; do not label unfinished cases as negative |
| Small tabular data | Linear model, or a pretrained tabular model if its licence allows your use |
| Very large data, tiny latency | Linear model on hashed and crossed features |

Deep learning on plain tabular data needs to earn its cost against tuned boosting on the same folds.

## 4. Forecasting

- **Baselines:** last value, same period last season, moving average. Seasonal naive is hard to beat on short noisy series; beating it is the first milestone.
- **Backtest** with several forecast origins, each using only what was known at that origin, at the horizon the business uses.
- **Horizon discipline:** to forecast 14 days ahead in one shot, the newest usable lag is 14 days. Using lag 1 leaks, unless you forecast recursively, and then backtest recursively too.
- **Known-in-advance inputs** (calendar, planned promotions, prices) may use future values. Weather may use only the *forecast* available then.
- **Metrics:** MAE or WAPE for volume, MASE to compare across series (above 1 is worse than naive), pinball loss for quantiles. MAPE explodes near zero and favours under-forecasting.
- **Stock and staffing need quantiles.** If running out costs four times as much as overstock, order at the 80% quantile: 4 / (4 + 1).
- Sales are not demand. On a day the shelf went empty, even after some sales, demand was **at least** what was sold. Flag these days. Dropping them biases the forecast down, because stock runs out on the busiest days; estimate the lost demand from hourly sales or similar shops, or use a loss that accepts censored values.

## 5. Ranking and recommendation

1. Popularity, overall and per segment, is the baseline. Many systems never beat it by much.
2. Two stages at scale: **retrieval** (hundreds of candidates from co-occurrence, matrix factorisation, or embeddings), then **ranking** (a boosted model with user, item, and context features), then business rules (stock, diversity, already bought).
3. Split by time. Evaluate with recall@k for retrieval and NDCG@k for ranking.
4. Logged clicks are biased by position and by what was shown. Log the position and all shown items, never only clicks. Offline gains often do not survive online; plan an A/B test.
5. Reserve some exposure for new items, or they never collect data.
6. Cold start: content features and popularity for new users and items.

## 6. From notebook to pipeline

```text
project/
  config.yaml         data dates, features, parameters, thresholds
  src/features.py     pure functions, used by training and serving
  src/train.py        load -> validate -> split -> fit -> evaluate -> save
  src/predict.py      load artifact -> validate input -> score
  tests/              feature unit tests, tiny end-to-end run
  model_card.md
```

Tests that catch real bugs:

- A feature function on five hand-computed rows, including nulls and one row exactly on a time boundary.
- Training on 200 rows runs end to end in seconds.
- The saved and reloaded artifact gives identical predictions.
- Shuffled labels give a baseline-level score. If they do not, something leaks.
- Changing an input that must not matter (row order, an ID) does not change the prediction.

**Artifact safety:** pickle and joblib files execute code when loaded. Load only files you trust; prefer a non-executable format (for example the boosting library's own JSON or text format, ONNX, or skops) when files cross a trust boundary. Record library versions with the artifact.
