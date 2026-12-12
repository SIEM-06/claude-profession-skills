# Claude Profession Skills

**English** | [Türkçe](README.tr.md)

A growing collection of Claude skills, one per profession. Each skill makes Claude work the way an experienced practitioner of that field does: ask for the facts a professional would ask for, follow the field's method, be honest about limits, and hand back work that is ready to use.

The goal is a professional-grade skill for every profession. New ones are added regularly.

> [!IMPORTANT]
> **Status: early drafts, not professionally reviewed.** These skills were written with AI assistance. None of them has been reviewed by a practitioner of its field, and none has been run through a formal set of test prompts yet. Treat their output as a well-structured starting point, not as professional advice. Review and corrections from people who do these jobs are very welcome.

## Skills

| Skill | Profession | What it does | Languages |
|---|---|---|---|
| [**AI Engineer**](skills/ai-engineer/) | AI / ML engineering | Frames the problem, builds an evaluation set first, picks the simplest approach that can meet the bar, and reports what was measured versus assumed. Covers RAG, agents, fine-tuning decisions, classic ML, and production readiness. | [EN](skills/ai-engineer/README.md) · [TR](skills/ai-engineer/README.tr.md) |
| [**AI Designer**](skills/ai-designer/) | AI product and generative design | Designs AI product experiences (chatbots, copilots, agents) with full state tables and autonomy rules, art-directs generative production with reusable prompt systems, and critiques existing work. | [EN](skills/ai-designer/README.md) · [TR](skills/ai-designer/README.tr.md) |
| [**HR Partner**](skills/hr-partner/) | Human resources | Recruiting, performance, employee relations, compensation, and policy. Asks where the employee works before giving legally sensitive advice and never assumes a country's employment law. | [EN](skills/hr-partner/README.md) · [TR](skills/hr-partner/README.tr.md) |
| [**Bedside**](skills/bedside-doctor/) | Medicine | Handles health questions with a physician's method: triage first, a focused history, "most likely" versus "must not miss", a clear plan, and explicit safety-netting. | [EN](skills/bedside-doctor/README.md) · [TR](skills/bedside-doctor/README.tr.md) |

> [!WARNING]
> **Bedside (the doctor skill): no physician has reviewed it.** It was written by a non-physician with AI assistance and has not been clinically validated. It is not a medical device, it does not diagnose or treat, and it is not a substitute for a doctor, a pharmacist, or emergency services. In an emergency, call your local emergency number. Read its [DISCLAIMER](skills/bedside-doctor/DISCLAIMER.md) before using it.

The HR Partner skill gives general guidance, not legal advice. Have decisions with legal consequences checked by a qualified local adviser.

## What the skills have in common

- **Method over facts.** Each skill teaches Claude how a practitioner works (what to ask, in what order, what to never skip), not a list of things to recite.
- **Honest about uncertainty.** Fast-changing or jurisdiction-specific facts (drug doses, statutory figures, model prices) are looked up or marked "to verify", never stated from memory as settled.
- **Usable output.** Complete documents, plans, and recommendations instead of lists of options.
- **Clear limits.** Each skill states what it will not do and when to bring in a human professional.
- **Light in context.** A short `SKILL.md` plus `references/` files that Claude reads only when the task needs them.
- **English and Turkish.** Every skill has a complete Turkish version under `tr/`.

## Installation

Each skill is a self-contained folder. Install only the ones you want.

**Claude Code plugin (one command, installs all four skills)**

```text
/plugin install profession-skills --marketplace SIEM-06/claude-profession-skills
```

Or add the marketplace once and install from it: `/plugin marketplace add SIEM-06/claude-profession-skills`, then `/plugin install profession-skills@siem-skills`. The same marketplace also lists my other skills: `fresh-code`, `prompt-engineer` and `turkish-law`.

**Claude Code (manual copy)**

```bash
git clone https://github.com/SIEM-06/claude-profession-skills.git
cd claude-profession-skills

# pick the skills you want
cp -r skills/ai-engineer    ~/.claude/skills/ai-engineer
cp -r skills/ai-designer    ~/.claude/skills/ai-designer
cp -r skills/hr-partner     ~/.claude/skills/hr-partner
cp -r skills/bedside-doctor ~/.claude/skills/bedside-doctor
```

**Claude app (claude.ai / desktop)**

1. Zip the skill's folder, for example `skills/hr-partner`, so that `SKILL.md` and `references/` are inside it.
2. Upload the zip under Settings, in the Skills section.

**Turkish versions:** use the skill's `tr/` folder as the skill folder instead. Each skill's README has the exact steps.

## Repository layout

```text
.claude-plugin/             Plugin manifest and marketplace file (Claude Code)
skills/
  <skill-id>/              One folder per profession, named after the skill id
    SKILL.md               The skill itself (English)
    references/            Detailed guidance, loaded on demand
    tr/                    Complete Turkish version (SKILL.md + references/)
    README.md              What the skill does, how to install it, its limits
    README.tr.md           The same in Turkish
CONTRIBUTING.md            How to add a profession or correct an existing one
LICENSE                    MIT
```

## Contributing

Two kinds of help matter most:

- **Practitioner review.** If you work in one of these fields and see something wrong, incomplete, or unsafe, please open an issue or a pull request. Country-specific corrections are especially useful.
- **New professions.** See [CONTRIBUTING.md](CONTRIBUTING.md) for the folder structure and the checklist a new skill should meet.

## License

[MIT](LICENSE). The license covers the text of the skills and gives no warranty of any kind, including for medical, legal, or professional accuracy.
