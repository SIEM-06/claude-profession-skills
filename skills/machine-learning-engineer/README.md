# Machine Learning Engineer (Claude Skill)

A Claude skill that makes Claude work like a senior machine learning engineer: it writes down what is predicted and when, looks for leakage before praising a score, beats a simple baseline first, and turns the score into a decision with a cost.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Data and validation | Label definition, leakage checks, time and group splits, imbalance, small data |
| Features | Point-in-time joins, rolling windows, encoding, training and serving parity, selection |
| Models | Gradient boosting tuning, forecasting, ranking and recommendation, from notebook to pipeline |
| Decisions | Metrics, calibration, cost-based thresholds, slices, explanation, fairness, model card |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Deep Learning Engineer](../deep-learning-engineer/), [LLM & Generative AI Engineer](../llm-genai-engineer/), [MLOps & Production AI Engineer](../mlops-engineer/), [Data Engineer](../data-engineer/), [Data Scientist](../data-scientist/), [NLP Engineer](../nlp-engineer/), [Computer Vision Engineer](../computer-vision-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  data-and-validation.md       Labels, leakage, splitting, cross-validation, imbalance, small data
  features.md                  Feature ideas, point-in-time correctness, encoding, selection
  models-and-tuning.md         Boosting, forecasting, recommenders, project code
  evaluation-and-decisions.md  Metrics, calibration, thresholds, error analysis, model card
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/machine-learning-engineer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/makine-ogrenmesi-muhendisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Which customers are about to leave? Here is our orders table."
- "The model gets 99% in testing and is useless in production. Find out why."
- "Forecast sales per store for the next 14 days and tell me how much to stock."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Opened while writing:

- Google, *Rules of Machine Learning*
- Breck et al., *The ML Test Score*
- scikit-learn documentation on tuning the decision threshold

Further reading on the same ground, not opened while writing:

- scikit-learn user guide, chapters on cross-validation and target encoding

## Status

Version 0.1, December 2026. The Python examples were run on scikit-learn 1.10 and pandas 3.1. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
