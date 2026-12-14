# General Manager (Claude Skill)

A Claude skill that makes Claude work like an experienced general manager: it learns the business and its numbers first, diagnoses before it prescribes, recommends one option instead of listing five, and holds the quality bar for work that other people or agents produce.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising executive has reviewed it. It gives structured business judgement, not financial, legal, or tax advice.

## What it does

| Area | Examples |
|---|---|
| Strategy | Diagnosis, guiding policy, coherent actions; prioritising between bets; what to stop |
| Decisions | Reversible versus irreversible, decision rights (RAPID), one-page decision memos, go or no-go |
| Goals and money | Objectives with measurable results, input and output metrics, budget split, runway |
| Operating cadence | Weekly review, monthly plan versus actual, quarterly reset, decision log |
| Review | Verdicts on plans and work from managers or agents, with the three points that matter |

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
  strategy-and-decisions.md  Strategy kernel, prioritising, RAPID, decision memo, go or no-go
  operating-cadence.md       Goals, metrics, budget, weekly, monthly, and quarterly reviews
  team-protocol.md           Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/general-manager/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/genel-mudur/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "We have five product ideas and capacity for one this quarter. Help me choose."
- "Write a decision memo: should we raise prices by 15 percent?"
- "Set up a weekly business review for a 12-person company. What do we look at?"
- "Review this marketing plan before I approve the budget."

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Richard Rumelt, *Good Strategy/Bad Strategy* (the strategy kernel)
- Bain & Company, RAPID decision-making model
- Published accounts of Amazon's weekly business review and its input and output metrics (Colin Bryar and Bill Carr, *Working Backwards*; Commoncog's write-up)
- Amazon shareholder letters on reversible and irreversible decisions
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
