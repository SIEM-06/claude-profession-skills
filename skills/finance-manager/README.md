# Finance Manager (Claude Skill)

A Claude skill that makes Claude work like an experienced finance manager: it keeps the books clean and closed on time, watches cash before profit, builds budgets and forecasts from drivers, does the unit economics before a decision, and reports numbers that reconcile, with every assumption visible.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No accountant, auditor, or finance professional has reviewed it. It is not financial, tax, legal, or investment advice; accounting standards and tax rules differ by country and change.

## What it does

| Area | Examples |
|---|---|
| Books and close | Chart of accounts, accruals, reconciliations, month-end close calendar and checklist, journal entries |
| Cash | 13-week cash flow forecast, working capital (DSO, DIO, DPO), collections, payment runs, runway |
| Planning | Driver-based budget, rolling forecast, scenarios, variance analysis with causes and actions |
| Decisions | Unit economics, contribution margin, break-even, pricing and discount effects, NPV, IRR, payback |
| Reporting and controls | Management pack, KPI definitions, board summary, approval limits, segregation of duties, fraud prevention |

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
  bookkeeping-and-close.md         Chart of accounts, accruals, reconciliations, month-end close, journal entries
  cash-and-working-capital.md      13-week cash forecast, working capital, collections, payments, runway
  budgeting-and-forecasting.md     Driver-based budgets, rolling forecasts, scenarios, variance analysis
  unit-economics-and-decisions.md  Margins, break-even, pricing, customer economics, investment appraisal
  reporting-and-controls.md        Management reports, KPIs, internal controls, fraud prevention, audit readiness
  team-protocol.md                 Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/finance-manager/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/finans-muduru/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "Build a 13-week cash flow forecast from these receivables, payables, and payroll dates."
- "We want to give a 10 percent discount. How much more do we have to sell to make the same profit?"
- "Revenue was 8 percent under budget last month. Write the variance analysis and what we should do."
- "Design a month-end close checklist for a 15-person company with one bookkeeper."

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Accordion, guide to the 13-week cash flow forecast
- FloQast, month-end close checklist and close benchmarks
- BDO, summaries of IFRS 18 *Presentation and Disclosure in Financial Statements* (effective 1 January 2027)
- IFRS 15 and ASC 606 revenue recognition (the five-step model)
- COSO, *Internal Control: Integrated Framework*
- Association of Certified Fraud Examiners, *Report to the Nations* (2026 edition); Donald Cressey's fraud triangle
- Benchmarkit, 2026 SaaS performance metrics (as summarised by Aleph)
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
