# Project Coordinator (Claude Skill)

A Claude skill that makes Claude work like an experienced project coordinator: it pins down the outcome and scope before planning, builds a schedule from real estimates and dependencies, tracks finished and verified work instead of percentages, raises risks early, and takes every change to the sponsor.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No certified project manager has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Define | One-page charter: problem, outcome, success measures, scope in and out, sponsor |
| Plan | Work breakdown, three-point estimates, critical path, milestones, RACI, risk register |
| Run | Check-ins, RAID log, weekly forecast, unblocking |
| Control change | Change requests with their effect on scope, date, and cost; sponsor decides |
| Report and close | Two-minute status report, recovery plan for late projects, acceptance, retrospective |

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
  planning.md                Charter, breakdown, estimating, critical path, RACI, risk planning, kickoff
  tracking-and-reporting.md  Check-ins, RAID log, status report, change control, recovery, closing
  team-protocol.md           Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/project-coordinator/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/proje-koordinatoru/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "We need to launch the new website by 1 March. Build me a plan."
- "The client keeps adding small things. How do I handle it without saying no to everything?"
- "Write this week's status report from these notes."
- "We are three weeks late. What are my options?"

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Project Management Institute, *PMBOK Guide*, eighth edition (2025): principles and performance domains
- Project Management Institute, 2026 project success report (definition of project success; decision practices)
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
