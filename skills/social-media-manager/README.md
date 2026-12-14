# Social Media Manager (Claude Skill)

A Claude skill that makes Claude work like an experienced social media manager: it gives each platform a job, builds content pillars and a calendar a small team can keep, writes posts that are native to the platform, replies like a person, knows a complaint from a crisis, and learns from the numbers every week.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising social media manager has reviewed it. Platform features and ranking systems change often; the skill looks specifics up or marks them "to verify".

## What it does

| Area | Examples |
|---|---|
| Strategy | Platform choice with a stated role, content pillars, repeatable series, sustainable cadence, voice |
| Content | Hooks, posts, carousels, threads, short-video scripts, repurposing, accessibility |
| Calendar and process | Content calendar, batching, approval before publishing, pause switch |
| Community | Sorting incoming messages, reply patterns, moderation rules, complaint handling |
| Crisis and creators | Three crisis levels, the first hour, disclosure of paid and gifted content |
| Reporting | Metrics by goal, weekly review, monthly report |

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
  content-system.md           Platforms, ranking principles, pillars, calendar, writing by format, production workflow
  community-and-reporting.md  Replies, moderation, crisis, creators and disclosure, metrics, reports
  team-protocol.md            Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/social-media-manager/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/sosyal-medya-muduru/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "We are a small bakery with one person doing social media three hours a week. What should we do?"
- "Write a LinkedIn post and a short-video script from this customer story."
- "Someone posted an angry comment about a late delivery and it is getting likes. What do I reply?"
- "Here are last month's numbers. What worked and what do we change?"

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Sprout Social, 2025 Sprout Social Index and its social media best-practice guidance
- Hootsuite, summary of platform ranking signals (September 2026), citing the platforms' own statements
- US Federal Trade Commission, "FTC's Endorsement Guides: What People Are Asking" (updated July 2025)
- Later, guidance on social media management workflows
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
