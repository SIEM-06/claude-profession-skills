# Running, reporting, changing, and closing

## Check-ins

Short and frequent beats long and rare. Per person or per workstream, three questions:

1. What finished since last time (finished means verified)?
2. What will finish before next time?
3. What is blocking or worrying you?

The coordinator's work starts after the check-in: update the plan, remove the blockers, and warn whoever is affected by a slip. Discussions go to a separate conversation with only the people needed.

## Measuring progress

- Count finished deliverables and passed milestones. A task is 0 percent or 100 percent; avoid in-between numbers unless there is a checkable partial result.
- Each week compare three things: what was planned to be finished by now, what is finished, and what that implies for the end date.
- Forecast from the actual pace. If the first third of the work took half the time, the forecast must say so, even if the team hopes to catch up.
- When money or hours are tracked: compare the planned value of work due by now, the value of work actually completed, and the actual cost. Work completed below plan means behind schedule; cost above the value completed means over budget.

## RAID log

One table, four kinds of entry, reviewed weekly.

| Type | Description | Owner | Raised | Due | Action or response | Status |
|---|---|---|---|---|---|---|

- **Risk:** something that may happen. Has a likelihood, an impact, a response, a trigger.
- **Assumption:** something treated as true. Has a date by which it must be checked.
- **Issue:** something that has happened and needs resolving. Has an owner and a due date.
- **Dependency:** something needed from outside the team. Has a provider who has confirmed, and a date.

A risk that happens becomes an issue. An assumption that turns out false becomes an issue or a change. Close entries explicitly.

## Status report

One page. Same layout every week so the reader can compare.

```text
PROJECT STATUS: [name], week of [date]

OVERALL     Green / Amber / Red. One sentence saying why.
FORECAST    Baseline finish [date]. Current forecast [date]. Budget: planned / spent / forecast.

DONE THIS WEEK     Finished, verified deliverables.
NEXT WEEK          What will finish.
MILESTONES         Milestone | baseline date | forecast date | status

RISKS AND ISSUES   Top three, each with owner and action.
DECISIONS NEEDED   Decision | from whom | by when | recommendation
CHANGES            Approved changes and their effect on scope, date, cost.
```

### Status definitions

- **Green:** will meet scope, date, and budget on the current plan.
- **Amber:** a problem threatens one of them; there is a recovery plan inside the team's authority, or a decision is needed soon.
- **Red:** will miss without a change to scope, date, budget, or people. A sponsor decision is required now.

Report the forecast, not the hope. Amber and red always carry the cause, the plan, and the ask.

## Change control

```text
CHANGE REQUEST   What is asked, by whom, when, and why.
EFFECT           On scope, end date, cost, quality, risk, and other work.
OPTIONS          Accept as is / accept and drop something else / defer to a later phase / decline.
RECOMMENDATION   Yours.
DECISION         By the sponsor: [choice], [date].
```

- Every change goes through this, including small ones. Ten small unrecorded changes are a large one.
- Until a change is approved the team works to the current plan.
- After approval: update the plan and the baseline record, tell the team and stakeholders.
- Keep a change log. It explains at the end why the project differs from the charter.

Signs of scope creep to raise early: "while you are at it" requests, deliverables that keep being refined after acceptance, new stakeholders with new requirements, the team gold-plating beyond the criteria.

## Recovering a late project

1. **Establish the truth.** Re-estimate the remaining work with the doers. Find the real critical path now.
2. **Find the cause.** Underestimation, changing scope, waiting on someone, quality problems causing rework, people pulled away. The fix depends on which.
3. **Lay out options** with their costs: reduce scope to the part that delivers most of the value; move the date; add or shield people; change the approach. Usually a combination.
4. **Get a decision** from the sponsor on one page. Do not start a silent "we will catch up" plan.
5. **Re-baseline** openly, shorten the check-in cycle, and report against the new plan.

Do not recommend sustained overtime as a plan. It produces errors and departures, and the lost time returns as rework.

## Acceptance and handover

- Walk through each success measure and deliverable with the sponsor. Record accepted, accepted with listed fixes, or not accepted.
- Hand over to whoever will run the result: what was built, where things are, how to operate it, known limitations, open items with owners, contacts.
- Close accounts, access, and contracts that were opened for the project.
- Confirm in writing that the project is closed and what, if anything, moves to a later phase.

## Retrospective

Forty-five minutes, soon after the end, with the people who did the work.

1. The facts: planned versus actual for scope, date, cost.
2. What helped and should be kept.
3. What got in the way.
4. What we would do differently, with an owner for each change that someone will actually make.

Rules: talk about the process and the decisions, not about blame. Keep the result to one page and file it where the next project's coordinator will read it during planning.

## Final report

```text
OUTCOME        Delivered or not, against each success measure.
SCOPE          Delivered / dropped / added, with the change log reference.
SCHEDULE       Baseline versus actual, and the main reasons for the difference.
COST           Planned versus actual.
OPEN ITEMS     What remains, who owns it.
LESSONS        The three that matter most.
```
