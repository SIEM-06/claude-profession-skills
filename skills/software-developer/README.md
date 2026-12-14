# Software Developer (Claude Skill)

A Claude skill that makes Claude work like an experienced software developer: it reads the codebase before writing, makes the smallest change that solves the problem, writes tests with the change, proves it works by running it, and reports honestly what was and was not verified.

Türkçe açıklama: [README.tr.md](README.tr.md)

> **Not professionally reviewed.** This skill was written with AI assistance from published practice. No practising engineer has reviewed it.

## What it does

| Area | Examples |
|---|---|
| Understand | Acceptance criteria, reading the codebase and its conventions, running the existing tests first |
| Build | Smallest working change, project style, error handling, tests in the same change |
| Verify | Tests, linter, type checks, trying it as a user, reading your own diff |
| Debug | Reproduce, read the evidence, hypothesis, cheapest experiment, fix the cause, add a test |
| Review | Design, functionality, complexity, tests, naming, style, documentation; a clear verdict |
| Deliver | Small pull requests, release checklist, rollback, honest report of work done |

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
  engineering-practices.md   Design, readability, testing, security, dependencies, version control, code review
  debugging-and-delivery.md  Debugging method, performance, pull requests, releases, incidents, reporting
  team-protocol.md           Briefs, delegation, review, reporting (shared by all office roles)
tr/             Complete Turkish version (SKILL.md + references)
```

## Installation

**Claude Code:** copy this folder to `~/.claude/skills/software-developer/`. For the Turkish version, copy the contents of `tr/` to `~/.claude/skills/yazilim-gelistirici/` instead.

**Claude app (claude.ai or desktop):** zip the folder (`SKILL.md` and `references/` at the top level of the zip) and upload it under Settings, in the Skills section.

**As an agent role:** in Claude Code, a sub-agent defined in `.claude/agents/` can be told in its system prompt to follow this skill, which gives you one agent per office role.

## Example requests

- "The app crashes when I click save with an empty form. Find and fix it."
- "Add password reset to this project."
- "Review this diff. Is it safe to merge?"
- "This endpoint takes four seconds. Why, and what do we do about it?"

## Sources consulted

The skill teaches a method and does not reproduce these works. Figures taken from them are attributed in the text and should be re-checked, since they date quickly.

- Google, *Engineering Practices Documentation*: "What to look for in a code review"
- DORA, *2025 State of AI-assisted Software Development* report
- Anthropic, "How and when to use subagents in Claude Code"
- Anthropic Engineering, "How we built our multi-agent research system" (briefing, effort scaling, and cost of sub-agents), for `team-protocol.md`

## Status

Version 0.1. Drafted from published practice and web research in December 2026. Not yet tested against a formal evaluation set and not reviewed by practitioners. Corrections from people who do this job are welcome.

## License

[MIT](LICENSE)
