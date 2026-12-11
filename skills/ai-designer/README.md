# AI Designer (Claude Skill)

**English** | [Türkçe](README.tr.md)

A Claude skill that makes Claude work like a senior AI designer: someone who designs products where AI is part of the experience, and who uses generative AI as a production tool. It takes a brief, makes decisions, explains them, and hands over something a team can build or publish.

## What it covers

| Mode | What you ask for | What you get |
|---|---|---|
| **AI experience design** | "Design a support chatbot", "Add an AI summary feature", "Design an agent that books meetings" | Interaction model with rationale, user flow, full state table (loading, low confidence, error, refusal), autonomy and confirmation rules, sample dialogues, real UX copy, metrics |
| **Generative production** | "Make a set of onboarding illustrations", "Art-direct a campaign visual", "Write prompts for a product video" | Creative brief, two or three art directions with a recommendation, a reusable prompt system (base block plus variables), selection criteria, QA checklist, export spec, rights check |
| **Critique** | "Review this AI feature", "What is wrong with this generated image?" | Prioritized findings with severity, the reason each matters, concrete fixes, and the top three changes by impact |

## How it behaves

- **Brief first.** It asks at most three targeted questions, or proceeds on stated assumptions if you say "just do it".
- **Options with a recommendation.** Two or three real directions, one pick, reasons you can check.
- **Unhappy paths included.** Wrong, slow, refused, and empty states are designed, not left for later.
- **Chat is not the default.** It compares inline suggestions, one-click actions, copilots, agents, and plain controls before choosing.
- **Human in control.** Autonomy is matched to risk using a four-level ladder; irreversible actions need confirmation.
- **Accessibility built in.** Checks follow WCAG 2.2 AA.
- **Current tool facts.** For named generative tools it looks up current parameters and license terms instead of answering from memory.
- **Responsible production.** No style-copying of living artists by name, no real-person likeness without consent, no third-party marks, and disclosure guidance for realistic media.

## Installation

**Claude Code**

From the repository root, copy this folder to your skills directory as `ai-designer`:

```bash
cp -r skills/ai-designer ~/.claude/skills/ai-designer
```

**Claude app (claude.ai / desktop)**

1. Put `SKILL.md` and the `references/` folder in a folder named `ai-designer` and zip it.
2. Upload the zip in the Skills section of Settings.

For the Turkish version, use the contents of `tr/` instead.

## Example requests

- "Design the AI assistant for a food delivery app. Users mostly ask where their order is."
- "We want an agent that replies to customer emails. How much should it do on its own?"
- "I need six illustrations for a fintech onboarding flow, consistent style, made with an image model."
- "Here is our chatbot's transcript. Critique it."

## Files

```text
SKILL.md                              The skill: modes, working principles, rules, gotchas
references/ai-ux-patterns.md          Interaction models, state table, autonomy ladder, trust, metrics
references/generative-production.md   Brief, art direction, prompt system, QA, export, rights
references/critique-and-handoff.md    Severity scale, rubrics, handoff checklists
tr/                                   Turkish version of the skill and references
```

## Limits and status

- Written with AI assistance. It has **not** been reviewed by a panel of professional designers; it encodes widely used practice, not an official standard.
- It does not replace user research or usability testing. It tells you what to test and how.
- Notes on copyright, likeness, and disclosure are general information, not legal advice.
- Image and video generation itself needs a connected generation tool. Without one, the skill delivers the brief, direction, and prompt pack.

## License

[MIT](LICENSE)
