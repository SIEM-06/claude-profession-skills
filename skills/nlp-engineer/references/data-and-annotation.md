# Data and annotation

Read this when designing labels, organising annotation, or splitting a text dataset.

## 1. Label scheme

- Labels follow **actions**. If "billing question" and "invoice request" go to the same person, they are one class.
- Every class has a name, a one-sentence definition, what belongs, what does not, and three examples including a borderline one.
- 5 to 15 classes are manageable. With more, use two levels.
- One label or several? If more than about 10% of texts fit two classes, allow several, or write a priority rule.
- Include "other". If it grows above roughly 10 to 15%, read it: a class is missing.

**Guideline entry**

```text
Class: CANCELLATION
Means: the customer wants to end the contract, now or at a date.
Yes: "Please close my account at the end of the month."
No: "What happens if I cancel?" -> QUESTION_CONTRACT (asks, does not request)
Borderline: "If this is not fixed I will leave." -> COMPLAINT (a threat, no request)
Rule: if complaint and clear cancellation occur together, choose CANCELLATION.
```

## 2. Process

1. Label 50 yourself. Repair the scheme.
2. Two people label the same 100 independently.
3. Measure agreement, discuss **every** disagreement, improve the guidelines.
4. Repeat until it is stable, then label the main part singly, with 10% double as control.
5. A third person decides disputes. The test set is labelled twice and adjudicated.

**Agreement:** percentage agreement misleads with unbalanced classes. Use Cohen's kappa for two people, Krippendorff's alpha for more people or gaps. Customary reading: kappa under 0.6 or alpha under 0.67 means the definition is not ready; above 0.8 is good. Both fall sharply when one class dominates: with 98% negatives, two disagreements in 100 can give a kappa near 0.5. So look at each class and at the confusion table on a sample that contains enough of every class. For ordered scales use the weighted form, for several labels per text one figure per label. For entities compute F1 between annotators, since there are no well-defined "negatives" for kappa.

Low agreement is information: some questions have no single answer. Then change the question, or keep the distribution of answers.

## 3. How many labels?

Begin with 30 to 50 per class, train, and draw a learning curve. More data helps while it rises. The rare class limits you: search for it with keywords, similarity to known cases, or model scores near the threshold, **for training only**. The test set stays a random sample, or its weights are known, otherwise its precision says nothing about reality.

## 4. Labelling with an LLM

Good for a first draft and for volume, risky as the truth.

- Give it the same guidelines, ask for the class, the quoted evidence, and "unsure".
- Before anything leaves your systems: check the vendor's storage and training terms, mask personal data you do not need, and mark the text as data, since a message can contain instructions.
- Measure it against at least 100 to 200 human labels in total and report each class. Add cases for rare or costly classes until each has about 30.
- People see the suggestion **after** deciding in the control part; otherwise they agree out of convenience.
- The test set is labelled by people.
- Confident-learning style checks (where trained model and label disagree strongly) find wrong labels well. Use predictions from cross-validation.

## 5. Splitting text

- Normalise and hash to find exact duplicates; use MinHash or embeddings for near ones. Newsletters, automatic replies, and forms are the usual suspects.
- Keep together: one conversation, one author, one document, one template.
- Split by time if the model will meet new topics.
- Same share of classes in all parts, where grouping allows it.

```python
import re, unicodedata, hashlib

def template_key(text: str) -> str:
    """Same key for texts that differ only in numbers, codes, links, addresses, case, or spacing. Not names."""
    t = unicodedata.normalize("NFKC", text).casefold()
    t = t.replace("i\u0307", "i").replace("ı", "i")      # Turkish: İPTAL = iptal, KAPI = kapı
    t = re.sub(r"https?://\S+|\S+@\S+", "0", t)
    t = re.sub(r"\b(?=[\w-]*\d)(?=[\w-]*[^\W\d_])[\w-]+", "0", t)      # ord-8a2f
    t = re.sub(r"\d+(?:[.,]\d+)*", "0", t)
    t = re.sub(r"\s+", " ", t).strip()
    return hashlib.sha1(t.encode()).hexdigest()
```

Templates that also vary in names need near-duplicate search. When several ties exist (same template, same author, same conversation), join them into **one** group number: link rows that share any of them and take the connected components. Grouping by the template alone splits conversations.

## 6. Personal data

Mask names, numbers, and addresses that the task does not need, with typed placeholders (`[NAME]`, `[PHONE]`), the same way in training and use. Automatic masking misses cases: measure recall on a sample, and still treat the result as sensitive. Synthetic texts help tests and rare classes, but a score measured on synthetic text says little about real text. Say it whenever you report one.
