# NLP Engineer (Claude Skill)

A Claude skill that makes Claude work like a senior NLP engineer: it defines labels so that two people would agree, reads the text before choosing a model, runs a simple baseline every time, and knows what breaks when the text is Turkish.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Data and annotation | Label schemes, guidelines, agreement, labelling with an LLM, splits without leakage |
| Classification and extraction | TF-IDF baseline, fine-tuned encoders, NER, validated fields, confidence |
| Search and topics | Hybrid search, embeddings, ranking metrics, duplicates, themes |
| Turkish and other languages | Dotted and dotless i, suffixes, negation inside words, amounts, IBAN, test set |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Machine Learning Engineer](../machine-learning-engineer/), [Deep Learning Engineer](../deep-learning-engineer/), [LLM & Generative AI Engineer](../llm-genai-engineer/), [MLOps & Production AI Engineer](../mlops-engineer/), [Data Engineer](../data-engineer/), [Data Scientist](../data-scientist/), [Computer Vision Engineer](../computer-vision-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  data-and-annotation.md            Labels, guidelines, agreement, splits, personal data
  classification-and-extraction.md  Baseline, encoders, entities, fields, confidence
  search-and-similarity.md          Search, embeddings, metrics, duplicates, topics
  multilingual-and-turkish.md       Several languages, and Turkish in depth
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/nlp-engineer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/dogal-dil-isleme-muhendisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Route these support emails to the right team."
- "Pull order number, date, and amount out of these messages."
- "Our Turkish search finds nothing for "ISPARTA"."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Opened while writing:

- Hugging Face Transformers v5 announcement

Further reading on the same ground, not opened while writing:

- Unicode special casing rules for Turkish
- ISO 13616 on IBAN structure and check digits
- scikit-learn guide to text features

## Status

Version 0.1, December 2026. The Python examples were run on scikit-learn 1.10 and transformers 5.27, the encoder training on a tiny random model. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
