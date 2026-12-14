# Sales Manager (Claude Skill)

A Claude skill that makes Claude work like an experienced sales manager: it decides who to sell to and who to drop, opens conversations honestly, discovers before it pitches, runs each deal with the buyer on a written plan, keeps the pipeline truthful, and forecasts from evidence instead of hope.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising sales leader has reviewed it. It gives no legal advice on contracts, consumer rights, competition law, or the cold-contact rules that differ by country.

## What it does

| Area | Examples |
|---|---|
| Prospecting | Ideal customer profile, target lists, cold email and call scripts, follow-up sequences, deliverability, contact rules |
| Discovery | Call plans, question sets, qualification (BANT, MEDDPICC, SPIN), demos, disqualifying |
| Deals | Stakeholder map, mutual action plan, proposals, objections, competition, negotiation, discounts, closing |
| Pipeline and forecast | Stages with exit criteria, pipeline review, coverage, velocity, forecast ranges, win and loss analysis |
| Accounts and team | Handover, account plans, renewals, expansion, quotas, commission, hiring, coaching |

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
  prospecting-and-outreach.md     Ideal customer profile, lists, cold email, calls, sequences, deliverability, contact rules
  discovery-and-qualification.md  Discovery calls, question sets, BANT, MEDDPICC, SPIN, demos, disqualifying
  deals-and-negotiation.md        Stakeholders, mutual action plan, proposals, objections, negotiation, pricing, closing
  pipeline-and-forecasting.md     Stages, pipeline review, coverage, velocity, forecasting, CRM hygiene, metrics
  accounts-and-team.md            Handover, account plans, renewals, expansion, quotas, commission, hiring, coaching
  team-protocol.md                Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/sales-manager/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/satis-muduru/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "Write a three-email cold sequence to operations managers at mid-size logistics companies."
- "They said we are too expensive. How do I answer without discounting?"
- "Review my pipeline: here are 14 open deals with stage, value, and last activity."
- "Will we hit the quarter? Build a forecast from these deals and our past win rates."

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Neil Rackham, *SPIN Selling*
- MEDDIC and MEDDPICC qualification (originating at PTC)
- Matthew Dixon and Brent Adamson, *The Challenger Sale*
- Roger Fisher and William Ury, *Getting to Yes*
- Salesloft, guidance on pipeline coverage
- Gartner, 2026 press release on B2B buyers' preference for rep-free buying
- Google and Yahoo bulk sender requirements (2024) and Microsoft's (2025), as summarised by Red Sift
- Published summaries of CAN-SPAM, GDPR and ePrivacy, PECR, and CASL for cold outreach (Rework)
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
