# MLOps & Production AI Engineer (Claude Skill)

A Claude skill that makes Claude work like a senior MLOps engineer: it chooses the smallest setup that is safe, makes every prediction traceable, releases in stages with a rollback that was tried, and watches for models that are wrong while looking healthy.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Pipelines and release | Versioning, registry, CI/CD, release gates, shadow, canary, rollback |
| Serving | Batch or online, a FastAPI service, capacity arithmetic, Kubernetes, GPUs, cost |
| Monitoring | Late labels, drift, alerts, retraining, incident investigation |
| LLM operations and governance | Release units, traces, cost limits, security, records, regulation |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Machine Learning Engineer](../machine-learning-engineer/), [Deep Learning Engineer](../deep-learning-engineer/), [LLM & Generative AI Engineer](../llm-genai-engineer/), [Data Engineer](../data-engineer/), [Data Scientist](../data-scientist/), [NLP Engineer](../nlp-engineer/), [Computer Vision Engineer](../computer-vision-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  pipelines-and-release.md      Versioning, tests, gates, registry, release, rollback
  serving-and-reliability.md    Serving modes, service code, capacity, failure, cost
  monitoring-and-retraining.md  Signals, drift, alerts, retraining, investigation
  llmops-and-governance.md      LLM applications in production, security, audit, regulation
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/mlops-engineer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/mlops-muhendisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "How do I put this notebook into production?"
- "The model got worse in October and nobody noticed. What should have warned us?"
- "Design a release process with automatic rollback for our fraud model."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Opened while writing:

- Google, *Rules of Machine Learning*
- Breck et al., *The ML Test Score*
- MLflow model registry documentation
- Law firm summaries of the 2026 EU AI Act amendments (Gibson Dunn, Loyens & Loeff); verify in the Official Journal

Further reading on the same ground, not opened while writing:

- Google, *Site Reliability Engineering*, on service objectives and error budgets

## Status

Version 0.1, December 2026. The gate, drift, registry, and service examples were run (MLflow 3.19, FastAPI). No Kubernetes or cloud deployment was tried. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
