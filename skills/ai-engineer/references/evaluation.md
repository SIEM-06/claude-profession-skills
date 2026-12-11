# Evaluation

Read this when building an eval set, choosing metrics, setting up an LLM judge, or deciding whether a change is a real improvement.

## Building an evaluation set

- **Source:** real user inputs beat invented ones. If none exist yet, write examples by hand with the user, then replace them with real traffic as soon as there is some.
- **Size:** 20-50 examples to start, a few hundred once the system matters. Small and trusted beats large and noisy.
- **Coverage:** include typical cases, edge cases, adversarial inputs, and inputs where the right answer is "I don't know" or a refusal.
- **Labels:** each example needs an expected answer or clear pass criteria. If two people cannot agree on the label, the task definition is the problem, so fix that first.
- **Splits:** a development set you look at freely, and a held-out test set used only for final checks. For time-dependent data, split by time, not randomly.
- **Version it.** Store the set in the repository. When it changes, old scores are no longer comparable, so note the version next to every score.

## Choosing metrics

| Task | Start with |
|---|---|
| Classification | Precision, recall, F1 per class; confusion matrix. Accuracy alone misleads on imbalanced data. |
| Extraction / structured output | Field-level exact match, schema validity rate |
| Retrieval | Recall@k (is the right document in the top k), MRR or nDCG for ranking quality |
| RAG answers | Retrieval recall, faithfulness to the retrieved text, answer correctness, each measured separately |
| Generation (summaries, writing) | Rubric scored by humans or a validated LLM judge; overlap metrics like ROUGE/BLEU are weak signals |
| Regression / forecasting | MAE or RMSE against a naive baseline (last value, mean) |
| Agents | Task success rate, steps taken, cost per task, rate of harmful or irreversible wrong actions |

Always report alongside quality: latency (p50 and p95) and cost per request. A system is a point on a quality, speed, and cost trade-off, not a single score.

## LLM as a judge

Useful when the output is free text and exact match does not apply. Use it carefully:

1. Write a specific rubric with one criterion per judge call ("Is every claim in the answer supported by the context? yes/no"). Binary or small scales are more reliable than 1-10 scores.
2. Ask the judge for its reasoning before the verdict, and require a structured output.
3. Validate the judge: label 30-50 examples by hand and measure agreement. If agreement is poor, fix the rubric before trusting any score.
4. Watch for known biases: preference for longer answers, for the first option in a pairwise comparison (randomize order), and for text written by the same model family.
5. Keep the judge model and prompt fixed and versioned; changing them changes the meaning of the score.

## Is the difference real?

- With 50 examples, a 2-point change is noise. As a rough guide, a difference needs to be clearly larger than the run-to-run variation of the same system. Run the same configuration several times to see that variation.
- Compare on the same examples (paired comparison) and look at which examples flipped, not only the average.
- For online changes, use an A/B test with a metric and sample size decided in advance.

## Error analysis procedure

1. Sample 20-30 failures (not only the worst ones).
2. For each, write one line on what went wrong.
3. Group the lines into categories and count them.
4. Fix the largest category, rerun, repeat.

This loop usually finds more improvement than any architecture change, and the categories often become new eval cases.
