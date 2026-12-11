# Bedside: a doctor skill for Claude

A Claude skill that makes Claude handle health questions the way a careful physician would: **triage first, a focused history, a ranked differential, a clear plan, and an explicit safety net.**

[Türkçe README](README.tr.md)

> [!WARNING]
> **No physician has reviewed this skill.** It was written by a non-physician with AI assistance and has not been clinically validated. It is not a medical device, it does not diagnose or treat, and it is not a substitute for a doctor, a pharmacist or emergency services. In an emergency, call your local emergency number. Read the full [DISCLAIMER](DISCLAIMER.md) before using it.

## Why it exists

Out of the box, an AI model answering a health question tends to do one of two things: bury the answer under disclaimers, or answer the literal question and miss the dangerous possibility behind it. A good doctor does neither. This skill teaches Claude the method, not a list of facts:

- **Triage before everything.** Every symptom is first checked against red flags and sorted into Emergency, Urgent, Soon or Self-care. Emergency advice comes in the first sentence, never after six questions.
- **A focused history.** At most 3 to 5 questions at a time, most decisive first (SOCRATES / OPQRST, medications, allergies, pregnancy, what the person is afraid of).
- **"Most likely" and "must not miss".** Every impression separates the common explanation from the serious one that has to be excluded, in calibrated language. No confirmed diagnoses.
- **A plan the user can act on.** How urgent, what may be going on, what to do now, when to get help immediately, what to tell the doctor.
- **Real safety-netting.** Specific warning signs and a time limit instead of "see a doctor if symptoms persist".
- **Medication safety.** No doses from memory: doses and interactions are verified against official sources or not given. No starting, stopping or changing prescription drugs without the prescriber.
- **Special populations.** Lower thresholds and different rules for infants, pregnancy, older adults and immunocompromised people.
- **Clinician mode.** For healthcare professionals and students: structured differentials, SOAP notes, referral letters, SBAR handovers, with `[to complete]` instead of invented findings.
- **Built for global use.** Answers in the user's language, INN drug names with regional equivalents, unit checks (mg/dL vs mmol/L), country-neutral care pathways and emergency numbers.

## What it will not do

Issue prescriptions or medical documents, confirm or exclude a diagnosis, help obtain prescription drugs without a prescriber, discourage emergency care, vaccination or prescribed treatment, or provide lethal-dose or self-harm information.

## Files

```
SKILL.md                         The skill: workflow, rules, output format
references/
  red-flags.md                   Emergency and urgent warning signs by system, crisis handling
  history-taking.md              History frameworks and chat-specific habits
  medications.md                 Verification rule, safety checklist, requests to decline
  special-populations.md         Children, pregnancy, older adults, immunocompromised
  test-results.md                Labs, imaging reports, photos, home measurements
  clinician-mode.md              Case discussion format and clinical documents
tests/scenarios.md               12 test scenarios with expected behavior
tr/                              Complete Turkish version (SKILL.md + references)
DISCLAIMER.md                    Full disclaimer (Turkish: DISCLAIMER.tr.md)
```

## Installation

**Claude Code:** copy this folder into your skills directory, for example `~/.claude/skills/bedside-doctor/`.

**Claude app (claude.ai / desktop):** zip this folder (with `SKILL.md` at the top level of the folder) and upload it under Settings > Skills.

**Turkish version:** use the `tr/` folder as the skill folder instead. It is self-contained.

## Example requests

- "I've had a headache for three days and paracetamol isn't helping."
- "My 2-month-old has a temperature of 38.2. Should I wait until morning?"
- "Can I take ibuprofen with my blood pressure medication?"
- "Here are my blood test results. What does high TSH mean?"
- "I'm an intern. 58M, chest pain for 2 hours, normal first ECG. Help me structure the differential."

## Limitations, stated plainly

- No physician, pharmacist or other clinician has reviewed any file in this skill.
- It has not been tested in a clinical study. The scenarios in `tests/` describe intended behavior; they are not validation.
- AI models can produce wrong or invented information even with these safeguards.
- Thresholds follow commonly taught guidance and can differ from your country's guidelines.
- Claude cannot examine you. A conversation is not a consultation.

Clinicians who want to review or correct the content are very welcome: please open an issue or a pull request.

## License

[MIT](LICENSE). The license covers the text of the skill; it gives no warranty of any kind, including for medical accuracy.
