# Marketing Manager (Claude Skill)

A Claude skill that makes Claude work like an experienced marketing manager: it starts from the business goal and the customer, chooses a target and a position before any channel, checks the economics, writes briefs that specialists can execute, and reports what the business gained instead of what the dashboard says.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising marketer has reviewed it. It does not give legal advice on advertising, consumer, or data protection law.

## What it does

| Area | Examples |
|---|---|
| Research | Customer interviews, competitor scan, bottom-up market sizing |
| Strategy | Segmentation, target choice, positioning, objectives |
| Messaging | Message house: value propositions, proof points, objections, tone |
| Plan and budget | Channel choice, brand versus activation, creative briefs, launch plan |
| Measurement | Funnel numbers, CAC, LTV, payback, experiments, honest attribution, monthly report |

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
  strategy-and-positioning.md  Research, segmentation, positioning method and tests, message house, competitor analysis
  planning-and-measurement.md  Plan template, funnel formulas, channels, budget, briefs, experiments, attribution, reporting
  team-protocol.md             Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/marketing-manager/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/pazarlama-muduru/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "Nobody understands what our product does. Help me fix the positioning."
- "We have 20,000 for the next quarter. Where should it go?"
- "Write a creative brief for the social media and advertising teams for our spring launch."
- "Our cost per customer went from 40 to 75 in three months. What should I look at?"

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- April Dunford, *Obviously Awesome* (positioning inputs)
- Les Binet and Peter Field, *The Long and the Short of It* (brand building and activation)
- Byron Sharp and the Ehrenberg-Bass Institute, *How Brands Grow* (mental availability, distinctive assets)
- Published product-marketing playbooks on messaging hierarchies (Rework)
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
