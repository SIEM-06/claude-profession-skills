# Data Engineer (Claude Skill)

A Claude skill that makes Claude work like a senior data engineer: it starts from who uses the data, states the grain of every table, makes every load safe to rerun, tests the data and not only the code, and explains mismatched numbers down to the row.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Ingestion | APIs with retries, CDC, files, events, Airflow 3, backfills |
| Modelling and SQL | Layers, star schema, history, SQL traps, dbt incremental and microbatch |
| Quality | Tests, contracts, reconciliation, incidents, sensitive data |
| Performance and platforms | Query plans, partitions, Spark, platform choice, cost |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Machine Learning Engineer](../machine-learning-engineer/), [Deep Learning Engineer](../deep-learning-engineer/), [LLM & Generative AI Engineer](../llm-genai-engineer/), [MLOps & Production AI Engineer](../mlops-engineer/), [Data Scientist](../data-scientist/), [NLP Engineer](../nlp-engineer/), [Computer Vision Engineer](../computer-vision-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  ingestion-and-orchestration.md  Change detection, APIs, streaming, scheduling, backfills
  modelling-and-sql.md            Layers, star schema, history, SQL patterns, dbt
  quality-and-operations.md       Tests, reconciliation, contracts, incidents, privacy
  performance-and-platforms.md    Slow queries, files, Spark, platforms, cost
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/data-engineer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/veri-muhendisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Finance and the dashboard show different revenue. Find out why."
- "Sync this API to our PostgreSQL database every night."
- "This query takes 40 minutes. Make it fast."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Opened while writing:

- Apache Airflow 3.4 release notes and timetable documentation
- dbt documentation on microbatch incremental models

Further reading on the same ground, not opened while writing:

- Ralph Kimball and Margy Ross, *The Data Warehouse Toolkit*
- PostgreSQL documentation

## Status

Version 0.1, December 2026. The SQL was run on DuckDB, the dbt models with dbt 1.12 on DuckDB, and the Airflow example was parsed with Airflow 3.4. Other databases and warehouses were not tried. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
