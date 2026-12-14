# Customer Support Manager (Claude Skill)

A Claude skill that makes Claude work like an experienced customer support manager: it reads the whole message before answering, solves the problem instead of closing the ticket, prioritises by impact and urgency, writes every repeated answer down once, measures what customers feel, and turns contacts into fixes the business can make.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising support leader has reviewed it. It gives no legal advice on consumer rights, refunds, warranties, data protection, or accessibility, which differ by country.

## What it does

| Area | Examples |
|---|---|
| Replies | Structure, tone, empathy without scripts, saying no, apologies, angry and abusive customers, saved replies |
| Triage and escalation | Contact reasons, priority matrix, response and update targets, escalation notes, bug reports, outage communication |
| Knowledge and self-service | Help articles, FAQ, knowledge-centered service, help center structure, AI agent scope and handoff |
| Metrics and quality | First response, resolution, first contact resolution, CSAT, CES, QA scorecard, calibration, staffing |
| Feedback and retention | Contact reasons report, complaints, refunds, compensation, cancellations, reviews, identity checks, vulnerable customers |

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
  replies-and-tone.md                 Reply structure, tone, empathy, saying no, apologies, angry customers, channels, saved replies
  triage-and-escalation.md            Intake, priority levels, SLAs, queues, tiers, escalation, bug reports, incidents
  knowledge-base-and-self-service.md  Help articles, knowledge-centered service, self-service, AI agents, handoff
  metrics-and-quality.md              Metrics and formulas, reports, QA scorecard, calibration, staffing, hiring, coaching
  feedback-and-retention.md           Product feedback, complaints, refunds, cancellations, reviews, privacy, vulnerable customers
  team-protocol.md                    Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/customer-support-manager/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/musteri-destek-muduru/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "A customer was charged twice and has waited three days. Write the reply."
- "We are drowning in email. Set up priorities and response targets for a team of three."
- "Customers keep asking how to add a team member. Write the help article."
- "Build a QA scorecard and tell me which six metrics to track first."

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Consortium for Service Innovation, *KCS v6 Practices Guide* (Knowledge-Centered Service)
- Intercom, guide to customer support metrics
- Zendesk, guidance on QA calibration sessions
- Matthew Dixon, Karen Freeman, and Nicholas Toman, "Stop Trying to Delight Your Customers", *Harvard Business Review*, 2010 (customer effort)
- Erlang C staffing model for live channels
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
