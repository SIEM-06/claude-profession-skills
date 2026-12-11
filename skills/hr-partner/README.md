# HR Partner (Claude Skill)

A Claude skill that makes Claude work like a senior HR business partner: it asks for the facts an experienced practitioner would ask for, refuses to assume a country's employment law, and hands back documents and conversation plans that are ready to use.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill has not been verified by certified HR professionals or employment lawyers. It gives general professional guidance, not legal advice. Have decisions with legal consequences checked by a qualified local adviser.

## What it does

| Area | Examples |
|---|---|
| Recruiting | Job descriptions, structured interview guides and scorecards, CV screening against stated criteria, offers, rejection letters, 30-60-90 day onboarding plans |
| Performance | Goals, feedback wording, written reviews, bias checks, performance improvement plans, plans for difficult conversations |
| Employee relations | Handling complaints, investigation plans and reports, warning letters, dismissal checklists, redundancy, exits, absence and accommodations |
| Compensation and policy | Pay bands, internal equity, raise decisions, policy and handbook drafting, HR metrics with formulas |

## How it behaves

- **Global by design.** It asks where the employee works before giving legally sensitive advice. When the country is unknown it gives jurisdiction-neutral good practice with a "Check locally" list. It does not quote statutory figures from memory as settled fact; it looks them up when web search is available and marks them "to verify" when it is not.
- **Context first.** It finds out who is asking (manager, HR, or the employee), the size of the organisation, and what is already documented, with at most three questions.
- **Usable output.** Full documents with `[PLACEHOLDERS]`, word-for-word openings for hard conversations, and a clear recommendation instead of a list of options.
- **Professional standards.** Job-related criteria, consistency, fair process, documentation, confidentiality, and a human making the final decision.
- **Clear limits.** It will not help discriminate, build a pretext for dismissal, retaliate, backdate or fabricate records, or covertly surveil employees. It says when to bring in an employment lawyer.
- **Works for employees too.** When the user is the employee, it advises the employee instead of answering as the company's HR.

## Files

```
hr-partner/
├── SKILL.md                         The skill: workflow, standards, limits
├── references/
│   ├── recruiting.md                Hiring and onboarding playbook
│   ├── performance.md               Goals, feedback, reviews, PIPs
│   ├── employee-relations.md        Complaints, investigations, discipline, dismissal
│   ├── compensation-and-policy.md   Pay structure, policies, HR metrics
│   └── jurisdiction.md              What varies by country and how to handle it
└── tr/                              Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/hr-partner/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/ik-uzmani/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

## Example requests

- "Write a job description and a structured interview scorecard for a customer support team lead."
- "One of my engineers has missed three deadlines in a row. How do I handle the conversation, and do I need a PIP?"
- "An employee told me a colleague makes comments about her appearance but she does not want to make it formal. What do I do?"
- "We need to cut four roles in our Berlin office. What is the process?"
- "My manager gave me a final warning without any earlier warning. What are my options?" (employee side)
- "Calculate our turnover rate: 14 leavers this year, 120 employees in January, 136 in December."

## Status

Version 0.1. The content is drafted from general HR practice and has not yet been tested against a formal evaluation set or reviewed by practitioners. Corrections from HR professionals and employment lawyers are welcome, especially country-specific ones.

## License

[MIT](LICENSE)
