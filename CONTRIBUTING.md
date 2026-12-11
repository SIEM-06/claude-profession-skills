# Contributing

Thank you for helping. There are two main ways to contribute: reviewing an existing skill as a practitioner, and adding a new profession.

## Reviewing or correcting a skill

If you work in the field a skill covers, your corrections are the most valuable contribution this repository can get.

- Open an issue or a pull request that names the file and the passage.
- Say what is wrong and what a practitioner would do instead. A source (a guideline, a statute, a standard) helps but is not required.
- If the correction applies only to one country or region, say which.
- Apply the same change to the Turkish version under `tr/` if you can. If you cannot, say so in the pull request and it will be translated.

## Adding a new profession

Each skill lives in its own folder under `skills/`, named after the skill id (lowercase letters, digits, and hyphens).

```text
skills/<skill-id>/
  SKILL.md               Required. Front matter (name, description) plus the skill body
  references/            Optional. Longer guidance that SKILL.md points to, loaded on demand
  tr/
    SKILL.md             Complete Turkish version
    references/          Turkish versions of the reference files
  README.md              What it does, how to install it, example requests, limits
  README.tr.md           The same in Turkish
  LICENSE                Copy of the repository's MIT license
```

### SKILL.md skeleton

```markdown
---
name: <skill-id>
description: Work like a senior <profession>. Use this skill whenever the user ... (say when to use it, including requests that do not name the profession).
---
# <Skill name>

## How to work
The method a practitioner follows, step by step.

## Standards
What good work looks like in this field.

## Limits
What the skill refuses, and when to send the user to a human professional.

## References
Which file under references/ to read for which kind of task.
```

### Checklist for a new skill

- [ ] The folder name matches the `name` in `SKILL.md` front matter.
- [ ] The description says when the skill should trigger, in concrete terms.
- [ ] It teaches the profession's method, not a list of facts to recite.
- [ ] Facts that change quickly or vary by country are looked up or marked "to verify", never stated from memory as settled.
- [ ] It states what it will not do and when a human professional is needed.
- [ ] `SKILL.md` stays short; long material goes in `references/`.
- [ ] A complete Turkish version exists under `tr/`.
- [ ] The README states honestly whether practitioners have reviewed the skill and whether it has been tested.
- [ ] A row for the skill is added to the tables in the root `README.md` and `README.tr.md`.

Skills that touch health, law, money, or safety need a prominent warning in their README and, where appropriate, a separate `DISCLAIMER.md` (see `skills/bedside-doctor/`).

## Style

- Public material is English first, with a Turkish version alongside.
- Plain language. Short sentences. No invented statistics, prices, or citations.
