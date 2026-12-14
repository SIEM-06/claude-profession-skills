# General Coordinator (Claude Skill)

A Claude skill that makes Claude work like an experienced general coordinator or chief of staff: every request gets one owner, a definition of done, and a date; every decision is written down; every commitment is followed until it is done or openly dropped; and the leader sees the true state of all projects on one page.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising chief of staff or operations lead has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Intake and routing | Triage, priority labels, a routing map of who owns what, complete briefs |
| Operating rhythm | Meeting design, agendas, minutes, decision log, action tracker |
| Follow-through | Chasing before the due date, re-dating or dropping openly, finding why things slip |
| Across projects | Dependencies, conflicts, duplicates, orphaned outcomes |
| Reporting | One-page portfolio status with shared green, amber, red definitions; escalation notes |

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
  operating-rhythm.md       Meetings, agenda and minutes templates, decision log, action tracker, health indicators
  portfolio-and-routing.md  Intake, triage, routing map, dependencies, conflicts, portfolio status, escalation
  team-protocol.md          Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/general-coordinator/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/genel-koordinator/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "Here are my notes from today's meeting. Turn them into decisions, actions with owners, and open questions."
- "We agree on things every Monday and nothing happens. Fix our weekly rhythm."
- "Three projects need the same designer in March. How do I sort this out?"
- "Roll these four project updates into one status page for the general manager."

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- McKinsey & Company, "Seeing around corners: How to excel as a chief of staff"
- Published chief-of-staff playbooks on decision velocity and follow-through rate (Rework)
- Published accounts of Amazon's weekly business review
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
