# Planning a project

Background: PMI's *PMBOK Guide*, eighth edition (published November 2025), organises project work around six principles (a holistic view, focus on value, embedded quality, accountable leadership, integrated sustainability, empowered teams) and seven performance domains (governance, scope, schedule, finance, stakeholders, resources, risk). Use those seven domains as a completeness check on any plan: have you said something about each?

## Charter template

```text
PROJECT          Name. Sponsor. Coordinator. Date.
PROBLEM          What is wrong or missing today, for whom, and what it costs.
OUTCOME          What will be true when this is done.
SUCCESS MEASURES Two to four checkable measures the sponsor will judge by.
IN SCOPE         Deliverables included.
OUT OF SCOPE     Things people might expect that are not included.
CONSTRAINTS      Deadline, budget, people, fixed dependencies.
                 Least flexible of scope / time / cost: [which].
STAKEHOLDERS     Who is affected, who must be consulted, who must approve.
ASSUMPTIONS      What we are taking as true without proof.
RISKS            The three to five largest at the start.
MILESTONES       The main checkpoints with target dates.
```

Questions that expose a weak charter: Who will say "this is accepted"? What would make the sponsor call it a failure even if delivered on time? What is everyone assuming that nobody has checked?

## Breaking the work down

1. Start from deliverables (things that will exist), not from activities.
2. Split each deliverable until every piece can be estimated, has one owner, and can be checked as done. As a rule of thumb, a task longer than a week or two of one person's work is still too big to track.
3. Add the work people forget: reviews, approvals and their waiting time, testing, fixing what testing finds, content and translations, access and accounts, handover, training.
4. Give every task a done criterion: a fact someone else can verify.

## Estimating

- Ask the person who will do the work. Record the assumptions behind the number.
- For uncertain tasks use three points: optimistic (O), most likely (M), pessimistic (P). A common weighted estimate is (O + 4M + P) / 6. The spread between O and P tells you where the risk is.
- Compare with a similar past task when one exists. Actual history beats judgement.
- Separate effort (hours of work) from duration (calendar time). A two-hour task that waits three days for an approval takes three days.
- People are not available full-time. Plan with the hours they can actually give.
- Keep uncertainty in one visible buffer at the end or before key milestones, instead of padding each task. Hidden padding gets used up; visible buffer gets managed.

## Sequencing and the critical path

1. For each task, list what must finish before it can start.
2. Lay the tasks out in dependency order. Add durations along every chain.
3. The longest chain is the **critical path**. Its length is the shortest possible project duration. A delay on any task in it delays the end date.
4. Tasks not on the critical path have **float**: time they can slip without moving the end.
5. Watch the critical path and the tasks with little float most closely.

Ways to shorten a schedule, with their costs:

- **Cut or defer scope.** Usually the safest.
- **Run tasks in parallel** that were planned in sequence. Raises the risk of rework.
- **Add people** to critical tasks. Costs money, helps only where work can be divided, and slows things at first while they learn.
- **Reduce quality checks.** Almost always more expensive later. Do not recommend it without stating that.

## Schedule format

For most projects a table is enough:

| # | Task | Owner | Depends on | Estimate | Start | Finish | Done when |
|---|---|---|---|---|---|---|---|

Add a milestone list on top: five to eight dated, checkable facts. If a timeline picture is wanted, produce a Gantt-style view from the same table, with the critical path marked.

## RACI

Use it when more than one team touches a deliverable or when approvals are unclear.

- **Responsible:** does the work. Can be several.
- **Accountable:** answers for the result and signs it off. Exactly one per row.
- **Consulted:** gives input before the work or decision. Two-way.
- **Informed:** told afterwards. One-way.

Checks: every row has exactly one A; no row has so many C's that nothing can move; nobody is R on more than their time allows; the sponsor is A for acceptance.

## Risk planning

Hold a short session at the start: "It is the end date and the project has failed. What happened?" Collect the answers, then for each real risk record:

| Risk (cause, event, effect) | Likelihood | Impact | Response | Owner | Trigger to watch |
|---|---|---|---|---|---|

Responses: **avoid** (change the plan so it cannot happen), **reduce** (lower likelihood or impact), **transfer** (insurance, contract, supplier), **accept** (with a fallback ready). Focus on the handful that are both likely and damaging. Note opportunities too: things that could go better than planned and how to make that more likely.

## Stakeholders and communication

List who cares about the project and for each: what they need from it, how much say they have, what they need to hear and how often.

| Audience | What they get | How often | Channel | From |
|---|---|---|---|---|
| Sponsor | Status page, decisions needed | Weekly | Written, plus a short call | Coordinator |
| Team | Check-in, task board | Twice weekly or daily | Short meeting or thread | Coordinator |
| Affected users | What changes and when | At milestones | Message | Owner of the change |

## Kickoff

Agenda: why the project exists; the outcome and success measures; scope in and out; the plan and milestones; who owns what; how we work and report; the top risks; questions. Finish by asking each person for the one thing most likely to stop their part. Those answers go into the risk list.

## Feasibility check before committing

- Does the critical path plus buffer fit before the deadline?
- Are the people actually free in the weeks the plan needs them?
- Is every external dependency confirmed by the party that provides it?
- Does the budget cover the plan, including the forgotten work?

If any answer is no, present the options with their consequences before work starts. A plan that everyone privately knows is impossible is the most expensive kind.
