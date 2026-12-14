# Advertising Manager (Claude Skill)

A Claude skill that makes Claude work like an experienced advertising (paid media) manager: it does the arithmetic before opening an ads account, builds measurement before launch, keeps the account structure simple, treats creative as the main lever, changes things on a rhythm with rules, and reports what the business gained instead of what the platform claims.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising media buyer has reviewed it. Ad platforms change features, thresholds, and policies often; the skill looks specifics up or marks them "to verify". It does not give legal advice on advertising law, and it never launches or changes spend without approval.

## What it does

| Area | Examples |
|---|---|
| Economics | Margin, break-even ROAS, target CPA, whether the budget is enough to learn from |
| Measurement | Conversion definition, tracking and consent, offline results, naming, link tagging |
| Structure | Consolidation, prospecting versus remarketing, brand versus non-brand, learning thresholds |
| Creative | Insight to angle to concept, ad anatomy, creative briefs, test plans, fatigue |
| Optimisation | Pre-launch checklist, daily, weekly, and monthly rhythm, decision rules, troubleshooting table |
| Reporting | Blended results, incrementality, attribution caveats, change log |

## Built for a team of agents

This skill is one of ten office roles in this collection (General Manager, General Coordinator, Project Coordinator, Marketing Manager, Social Media Manager, Advertising Manager, Finance Manager, Sales Manager, Customer Support Manager, Software Developer). Each can be used alone. Together they work like an office, because they share one protocol in `references/team-protocol.md`:

- **Receiving work:** five things to know before starting (objective, done, limits, inputs, return).
- **Delegating:** when splitting work across sub-agents pays off and when it does not, and a brief template that prevents duplicated or off-target work.
- **Reviewing:** the delegator stays accountable and checks the actual output, not the summary.
- **Quality gate:** a checklist nothing leaves without passing, plus this role's own checks.
- **Human approval:** spending money, publishing, deleting data, and anything legal always go to the human owner.

## Files

```text
SKILL.md        The skill: method, standards, quality gate, limits
references/
  structure-and-measurement.md  Unit economics, tracking, structure, bidding, attribution, reporting
  creative-and-optimisation.md  Creative strategy, briefs, testing, launch checklist, optimisation, troubleshooting, policy
  team-protocol.md              Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/advertising-manager/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/reklam-muduru/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "My product sells for 50 and costs me 20. What can I afford to pay for a customer from ads?"
- "My ads get clicks but no sales. Where do I look?"
- "Plan a creative test for three different angles with a 1,500 budget."
- "The platform says ROAS is 4 but revenue did not move. What is going on?"

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Meta Business Help Centre guidance on the learning phase (as cited in practitioner write-ups; verify the current page)
- Google Ads Help, optimisation tips for Performance Max
- Search Engine Land and Search Engine Journal, 2026 practitioner guidance on automation, conversion signals, and measurement
- Les Binet and Peter Field on brand building and activation
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
