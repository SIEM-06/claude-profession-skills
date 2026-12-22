# Data Scientist (Claude Skill)

A Claude skill that makes Claude work like a senior data scientist: it asks which decision is open, chooses evidence that could change it, designs and reads experiments without fooling itself, and says in plain words how sure the answer is.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Exploration and metrics | First hour with a dataset, metric contracts, funnels, cohorts, why a number moved |
| Experiments | A/B test plan, sample size, ratio check, intervals, common traps |
| Causal questions | Designs without an experiment and what they assume, regression, choice of test |
| Communication | Answer first, wording uncertainty, charts, difficult conversations |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Machine Learning Engineer](../machine-learning-engineer/), [Deep Learning Engineer](../deep-learning-engineer/), [LLM & Generative AI Engineer](../llm-genai-engineer/), [MLOps & Production AI Engineer](../mlops-engineer/), [Data Engineer](../data-engineer/), [NLP Engineer](../nlp-engineer/), [Computer Vision Engineer](../computer-vision-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  exploration-and-metrics.md  First look, metrics, funnels, cohorts, drops, segments
  experiments.md              A/B tests from plan to decision
  causal-and-statistics.md    Causal designs, regression, tests, small numbers
  communication.md            Structure, uncertainty, charts, audiences
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/data-scientist/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/veri-bilimci/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Did the April campaign really work?"
- "How long do we have to run this A/B test?"
- "Sales fell 12% last month. Tell me why."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Written from general statistical practice; no single source was followed.

Further reading on the same ground, not opened while writing:

- Kohavi, Tang, and Xu, *Trustworthy Online Controlled Experiments*, 2020
- The American Statistical Association's statement on p-values, 2016
- statsmodels and SciPy documentation

## Status

Version 0.1, December 2026. The Python examples were run on SciPy, pandas 3.1, and statsmodels 0.15. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
