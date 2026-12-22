# Deep Learning Engineer (Claude Skill)

A Claude skill that makes Claude work like a senior deep learning engineer: it builds in small verified steps, makes the network overfit one batch before any long run, diagnoses failing training with quick tests, and estimates memory, time, and cost before asking for hardware.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practitioner of the field has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Training | Complete PyTorch loop, learning rate, fine-tuning, regularisation, checkpoints |
| Debugging | Symptom table, silent bugs, NaN procedure, reproducibility |
| Performance | Memory arithmetic, out-of-memory, profiling, compile, DDP and FSDP |
| Deployment | Backbones and losses, ONNX export with parity test, quantisation, distillation, latency |

## Part of the AI specialists

This is one of eight AI specialist skills in this collection. Each works alone. Installed together, each one's description says when a neighbour is the better choice, so Claude picks the right one. The others: [AI Engineer](../ai-engineer/), [Machine Learning Engineer](../machine-learning-engineer/), [LLM & Generative AI Engineer](../llm-genai-engineer/), [MLOps & Production AI Engineer](../mlops-engineer/), [Data Engineer](../data-engineer/), [Data Scientist](../data-scientist/), [NLP Engineer](../nlp-engineer/), [Computer Vision Engineer](../computer-vision-engineer/). AI Engineer is the generalist to start with when the kind of system is still open.

## Files

```text
SKILL.md        The skill: method, defaults, standards, deliverables, quality gate, limits
references/
  training-recipe.md               Reference loop, learning rate, fine-tuning, checkpoints, tuning
  debugging.md                     Symptoms, silent bugs, instruments, NaN, reproducibility
  performance-and-scaling.md       Memory, bottlenecks, compile, several GPUs
  architectures-and-deployment.md  Model families, losses, export, compression, latency
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/deep-learning-engineer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/derin-ogrenme-muhendisi/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` inside it) and upload it in the Skills section.

Install one language, not both. Two versions of the same skill would compete for the same requests.

## Example requests

- "My loss turns into NaN after 2,000 steps. What do I check first?"
- "Will this model train on a 24 GB card, and how long will it take?"
- "Review my PyTorch training loop."

## Sources

The skill teaches a method and does not reproduce these works. Figures and version-dependent details date quickly and should be re-checked.

Opened while writing:

- PyTorch release blog and FSDP tutorial

Further reading on the same ground, not opened while writing:

- Andrej Karpathy, "A Recipe for Training Neural Networks", 2019
- PyTorch documentation on autocast, torch.compile, and ONNX export

## Status

Version 0.1, December 2026. The training loop and the ONNX export were run on PyTorch 2.16, on a CPU only. Nothing was run on a GPU or on several GPUs. The text was criticised and corrected in three rounds by AI reviewers (Claude Opus 5.6, Claude Fable 5.2, and Gemini Neon 4). It has not been tested against a formal evaluation set and has not been reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
