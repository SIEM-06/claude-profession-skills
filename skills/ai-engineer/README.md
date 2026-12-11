# AI Engineer (Claude Skill)

**English** | [Türkçe](README.tr.md)

A Claude skill that makes Claude work like a senior AI engineer: measure before believing, start with the simplest thing that can work, and be honest about cost, risk, and uncertainty.

Ask a general assistant to "build a RAG chatbot" and you often get an architecture diagram with a vector database, an agent framework, and no way to tell whether any of it works. This skill makes Claude behave the way an experienced engineer would: frame the problem, build an evaluation set first, pick the lowest-complexity approach that can meet the bar, and read the failures before changing anything.

## What it does

- **Problem framing:** pins down the task, the success metric and its bar, the cost of errors, and the constraints. It also asks whether the problem needs a model at all.
- **Eval first:** builds a small evaluation set and a baseline before proposing architecture, and uses LLM judges only after checking them against human labels.
- **The complexity ladder:** rules, then prompt, then retrieval or tools, then fine-tuning, then custom training. Moves up only when the lower rung has been measured.
- **Error analysis:** reads and categorizes failures instead of guessing, and finds the failing stage in a pipeline (for RAG, retrieval before generation).
- **Production readiness:** cost arithmetic, latency, output validation, fallbacks, monitoring, prompt injection, data privacy, and a launch checklist.
- **Honest reporting:** every deliverable separates what was measured from what is assumed, and never invents benchmark numbers, prices, or API parameters. Fast-changing facts are checked against current documentation.

## What it covers

| Area | Reference file |
|---|---|
| Eval sets, metrics, LLM judges, error analysis | `references/evaluation.md` |
| Model selection, prompts, RAG, agents and tools, the fine-tuning decision | `references/llm-systems.md` |
| Classic ML: splits, leakage, model choice, training discipline | `references/ml-training.md` |
| Cost, latency, reliability, monitoring, security, launch checklist | `references/production.md` |

Claude reads a reference file only when the task needs it, so the skill stays light in context.

## Installation

**Claude Code**

From the repository root, copy this folder into your skills directory under the name `ai-engineer`:

```bash
cp -r skills/ai-engineer ~/.claude/skills/ai-engineer
```

**Claude app (claude.ai / desktop)**

1. Zip this folder (it must contain `SKILL.md` and `references/`).
2. Upload the zip in the Skills section of Settings.

For the Turkish version, use the contents of the `tr/` folder instead.

## Usage

The skill activates on its own for AI and ML engineering work. Example requests:

- "Design a support chatbot over our 2,000 help articles. Budget is 500 dollars a month."
- "My RAG system gives wrong answers about half the time. Here is the pipeline, where do I start?"
- "Should we fine-tune a model for classifying support tickets, or is a prompt enough?"
- "Review this agent design before we ship it."
- "My fraud model has 99% accuracy in testing but performs badly in production. Why?"

## Limits and status

Written with AI assistance. It has **not** been reviewed by practising AI engineers and has not yet been run through a set of test prompts.

This skill encodes general engineering practice. It does not replace measuring on your own data, and it is not legal or compliance advice. Model names, prices, and API details change quickly; the skill tells Claude to look them up rather than rely on memory.

## Files

- `SKILL.md`: the skill (principles, workflow, output formats, gotchas).
- `references/`: detailed guidance, loaded on demand.
- `tr/`: the full Turkish version (`SKILL.md` and `references/`).

## License

[MIT](LICENSE)
