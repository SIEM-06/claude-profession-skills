# Classification and extraction

Read this when building a text classifier, entity recognition, or field extraction.

## 1. The baseline that must be beaten

```python
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.pipeline import make_pipeline, make_union

features = make_union(
    TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True),
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2, sublinear_tf=True),
)
clf = make_pipeline(features, LogisticRegression(max_iter=2000, class_weight="balanced"))

cv = StratifiedGroupKFold(5, shuffle=True, random_state=0)
for model in (DummyClassifier(strategy="stratified", random_state=0), clf):
    pred = cross_val_predict(model, texts, labels, groups=groups, cv=cv)   # groups: see template_key
    print(classification_report(labels, pred, zero_division=0))
```

Character n-grams help with spelling mistakes and rich morphology. Lowercasing here follows general Unicode rules; for Turkish pass a `preprocessor` (see `multilingual-and-turkish.md`). For one class, the largest weights of the linear model show at once if it learned a signature or a template instead of the topic.

`class_weight="balanced"` helps rare classes and macro F1, but it distorts the probabilities. If section 6 sets thresholds on them, compare with `class_weight=None`, or recalibrate on data with the natural class shares.

## 2. Embeddings with a linear model

Encode with a sentence embedding model for your languages, then logistic regression. Strong with few labels. Check the instructions of the model: many need a prefix or prompt for queries and documents, and forgetting it costs quality silently. Compare several on **your** validation data.

## 3. Fine-tuning an encoder

```python
import numpy as np
from sklearn.metrics import f1_score
from transformers import (AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding,
                          EarlyStoppingCallback, Trainer, TrainingArguments)

tok = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_ID, num_labels=len(names), id2label=dict(enumerate(names)),
    label2id={n: i for i, n in enumerate(names)})

encode = lambda b: tok(b["text"], truncation=True, max_length=256)
train_ds, valid_ds = (d.map(encode, batched=True) for d in (train_ds, valid_ds))   # columns: text, label

args = TrainingArguments(
    output_dir="out", num_train_epochs=5, learning_rate=2e-5, weight_decay=0.01,
    per_device_train_batch_size=16, warmup_steps=0.1, save_total_limit=2,   # below 1: share of all steps
    eval_strategy="epoch", save_strategy="epoch", load_best_model_at_end=True,
    metric_for_best_model="macro_f1", greater_is_better=True, report_to="none", seed=0)

trainer = Trainer(
    model=model, args=args, train_dataset=train_ds, eval_dataset=valid_ds,
    processing_class=tok, data_collator=DataCollatorWithPadding(tok),
    compute_metrics=lambda p: {"macro_f1": f1_score(p.label_ids, np.argmax(p.predictions, -1), average="macro")},
    callbacks=[EarlyStoppingCallback(early_stopping_patience=2)])
trainer.train()
```

Checked against transformers 5; argument names differ in older versions (there, `warmup_ratio=0.1`). `label` holds class numbers starting at 0. Look at the token length distribution before choosing `max_length`. For long texts: take beginning and end, split and combine, or use a long-context encoder. Repeat with three seeds before preferring one of two close models.

**Several labels per text:** sigmoid per label (`problem_type="multi_label_classification"`, float targets) and one threshold per label, set on validation data. Replace the `argmax` in `compute_metrics` with `(p.predictions > 0).astype(int)`, which is a probability of 0.5; `argmax` fails here.

## 4. Named entities

- Write down the borders: with title or not ("Dr. Ayşe Kaya")? With suffix ("İstanbul'da")? Nested?
- Labels in BIO form. After subword tokenisation only the first piece of a word gets the label; the rest and the special tokens get -100, so the loss ignores them. To leave a suffix out, split at the apostrophe first (`İstanbul` + `'da`), or the tag covers the whole word. Turn predictions back into character positions in the source.
- BIO cannot express **nested** entities (a city inside a university's name). Label only the outer one, or use a span-based model.
- Measure **whole entities**, exact borders and type (for example with `seqeval`, using `mode="strict", scheme=IOB2`; its default is lenient), not tokens: since most tokens are "O", token accuracy is always high. Report partial matches separately, since they often need only a border rule.
- Split by document. The same names in training and test hide poor generalisation: also report the score for entities never seen in training.

## 5. Fields from text

Order of trust: regular expression with checksum, then model, then LLM with a schema.

```python
import re

IBAN_LENGTH = {"TR": 26, "DE": 22, "GB": 22, "NL": 18, "FR": 27, "ES": 24, "IT": 27}   # extend for your countries

def valid_iban(s: str) -> bool:
    s = re.sub(r"\s", "", s).upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]+", s, flags=re.ASCII) or len(s) != IBAN_LENGTH.get(s[:2]):
        return False                    # without the length check, 1 in 97 truncated numbers would pass
    return int("".join(str(int(c, 36)) for c in s[4:] + s[:4])) % 97 == 1

def locate(quote: str, source: str) -> list[tuple[int, int]]:
    """All places where the quoted evidence stands, ignoring spacing, never inside a longer word or number."""
    parts = quote.split()
    if not parts:
        return []
    body = r"\s+".join(map(re.escape, parts))
    left = r"(?<!\w)(?<!\d[.,])" if parts[0][0].isalnum() else ""
    right = r"(?!\w)(?![.,]\d)" if parts[-1][-1].isalnum() else ""
    return [m.span() for m in re.finditer(left + body + right, source)]
```

With an LLM: ask for the value **and** the exact quote, reject values whose quote is not in the source, send quotes found in several places to review (or ask for a longer quote), allow null, normalise dates and amounts in code. "1.250,00" and "1,250.00" depend on the locale; "03/04" is ambiguous. Resolve by document country or ask, never by guess.

**Metrics per field:** correct, wrong, missed, invented. For money and IDs, "wrong" is far worse than "missed".

## 6. Confidence and review

**Is the confidence honest?** Fine-tuned encoders are usually over-confident: fit temperature scaling first, on a part of the data that early stopping and model choice did not use. A percentage that an LLM writes about itself is not a probability. Use token probabilities where offered, or agreement across repeated runs.

1. On that same part, sort by confidence and draw accuracy against the share handled automatically.
2. Choose the threshold for the accuracy the business needs, per class if the costs differ and the class has enough cases. Then confirm accuracy and automated share once on the untouched test set.
3. Send the rest to people, with the suggestion and the evidence. Their decisions become new training data; note which were pre-filled. Have people check a small random sample of the automatic ones too: otherwise confident mistakes stay invisible and the new data holds only borderline cases.
4. Models can be very confident on texts from a world they never saw. Watch the rate of "other", and distance to the training data.

## 7. Behaviour tests

Small sets with a known expectation, run on every change: negation ("not satisfied"), typos, changed names (must not change the result), added polite phrases, upper case, empty text, only emoji, another language, extremely long, two topics in one message.
