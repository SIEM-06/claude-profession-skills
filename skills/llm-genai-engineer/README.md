# LLM & Generative AI Engineer (Claude Skill)

A Claude skill that makes Claude work like a senior LLM and generative AI engineer: it sets the quality bar with real examples, treats the model as an untrusted component, diagnoses by stage instead of rewriting prompts at random, and calculates what each request costs.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Context and RAG | Prompt structure, structured output, hybrid search, reranking, citations, retrieval metrics |
| Agents and tools | Workflow or agent, tool design, a bounded agent loop, approvals, MCP |
| Evaluation and security | Eval sets, trustworthy judges, prompt injection, guardrails |
| Models and cost | Model choice, LoRA, SFT and DPO, serving open weights, cost and latency |
| Media | Pipelines for images, video, and speech, quality control, rights |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Machine Learning Engineer](../machine-learning-engineer/), [Deep Learning Engineer](../deep-learning-engineer/), [MLOps & Production AI Engineer](../mlops-engineer/), [Data Engineer](../data-engineer/), [Data Scientist](../data-scientist/), [NLP Engineer](../nlp-engineer/), [Computer Vision Engineer](../computer-vision-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  context-and-rag.md            Prompts, context budget, retrieval, measuring retrieval
  agents-and-tools.md           Patterns, tools, agent loop, permissions, MCP
  evals-and-safety.md           Eval sets, judges, threats, guardrails
  models-tuning-and-serving.md  Model choice, fine-tuning, serving, cost
  media-generation.md           Images, video, speech, quality, rights
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/llm-genai-engineer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/llm-uretken-yz-muhendisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "Our support bot invents refund rules. Fix it."
- "Should we fine-tune a model or use RAG over our 3,000 PDFs?"
- "Halve our token bill without losing quality."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Opened while writing:

- Anthropic, "Contextual Retrieval", 2024
- OWASP Top 10 for LLM Applications, 2026 edition

Further reading on the same ground, not opened while writing:

- Anthropic, "Building effective agents", 2024
- Model Context Protocol specification
- Hugging Face TRL and PEFT documentation

## Status

Version 0.1, December 2026. The rank fusion and agent loop examples were run; the fine-tuning example was run with TRL 1.20 on a tiny model. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
