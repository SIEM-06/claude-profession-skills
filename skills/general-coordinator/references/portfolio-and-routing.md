# Intake, routing, and the portfolio view

## Intake

Capture every request in the same shape, whatever channel it arrived by:

```text
REQUEST     What is being asked, in the requester's words.
FROM        Who asked, when.
WHY         The result they want it for.
NEEDED BY   Date, and what happens if it is later.
SIZE        Rough effort: hours, days, weeks.
```

If the "why" is missing, ask for it. Half of all requests change once the reason is clear.

## Triage

Go through these in order and stop at the first that applies.

1. **Is it urgent and harmful if ignored?** (customer down, legal deadline, safety, money leaving). Route immediately to the owner and tell the leader.
2. **Does it serve a current priority?** If no: park it in a visible backlog with a review date, or decline, and tell the requester which.
3. **Is it small and clearly owned?** Route it with a brief and a due date. No discussion needed.
4. **Is it large or does it cross teams?** It becomes a project: ask for a project coordinator and a one-page charter before work starts.
5. **Is the owner unclear?** Propose one to the leader. Do not let it start without one.

Priority labels, used the same way by everyone:

- **P1:** stops a customer or a commitment today. Work on it now.
- **P2:** needed for a current objective. Scheduled this week.
- **P3:** valuable, not tied to a current objective. Backlog with a review date.

If more than a fifth of items are P1, the label has stopped meaning anything. Re-sort them with the leader.

## Routing map

Maintain a one-page table of who owns what. Example for the default office:

| Kind of work | Owner | Typical handoffs |
|---|---|---|
| Direction, priorities, budget, final approval inside limits | General Manager | to the human owner for money, people, legal, public matters |
| A project with several steps or teams | Project Coordinator | to the functional owners for the work itself |
| Market research, positioning, campaign plans, marketing budget | Marketing Manager | to Social Media and Advertising for execution |
| Organic content, community replies, social calendar | Social Media Manager | to Marketing for messaging, to Developer for landing pages |
| Paid campaigns, tracking of ads, media budget pacing | Advertising Manager | to Developer for tracking setup, to Social for creative that already works |
| Budget, cash, invoices and payments, pricing checks, financial reports | Finance Manager | to the General Manager for budget decisions, to Sales for collections on accounts |
| Prospects, deals, proposals, pipeline, forecast, renewals | Sales Manager | to Finance for discount limits, to Customer Support for handover |
| Customer questions, complaints, refunds, help articles, product feedback | Customer Support Manager | to Developer for bug reports, to Finance for refunds, to Sales for account signals |
| Product, website, integrations, bugs, data pipelines | Software Developer | to Marketing for copy, to the coordinator for release timing |
| Hiring, people matters | HR Partner or the human owner | |

Route with a complete brief (objective, done, limits, inputs, return). A forwarded message with "please handle" is not routing.

## Dependencies

Keep a simple list of cross-team dependencies:

| Waiting team | Needs | From | Needed by | Agreed? | Status |
|---|---|---|---|---|---|

- A dependency is real only when the giving team has confirmed it and the date.
- Review the list weekly. Anything needed within two weeks and not confirmed is a risk to raise now.
- Look for chains: A waits on B, B waits on C. The date that matters is C's.

## Conflicts

Typical conflicts and the first move:

- **Same person, two jobs:** ask both owners for the latest acceptable date, then propose a sequence. If neither can move, the priority owner decides.
- **Same budget:** bring both cases to the budget owner on one page, with what each buys.
- **Different assumptions** (two teams planning for different launch dates, prices, or audiences): find the source decision in the log, and correct whoever drifted. If there is no source decision, get one made.
- **Same audience contacted by several teams:** agree a shared calendar and one owner for the audience's experience.

Resolve at the lowest level that has the authority. When escalating, both parties should see the write-up first and agree that it describes their position fairly.

## Portfolio status page

One page, weekly, same layout every time.

```text
PORTFOLIO STATUS, week of [date]

HEADLINE   Two sentences: overall state, and the one thing the leader should know.

PROJECT / AREA | OWNER | STATUS | THIS WEEK | NEXT MILESTONE (date) | NEEDS
...

DECISIONS NEEDED   Decision | from whom | by when | recommendation
CROSS-TEAM RISKS   Risk | who is affected | owner | action
CHANGES SINCE LAST WEEK   Status changes, new or closed projects, moved dates
```

### Shared status definitions

- **Green (on track):** will meet scope, date, and budget on current plans. No help needed.
- **Amber (at risk):** a known problem threatens scope, date, or budget; the owner has a plan to recover and may need a decision.
- **Red (off track):** will miss without a change in scope, date, budget, or people. A decision is required.

Rules: status is the owner's forecast, not a grade of effort. Amber and red always come with the cause, the plan, and the ask. A project that jumps from green to red without passing through amber points to a reporting problem; raise it with the owner.

### Checking a status before passing it on

- Does the milestone date still match last week's, or did it move quietly?
- Is "90 percent done" backed by something finished and checkable?
- Has the same item been "this week" more than twice?
- Do two projects report green while depending on a date that one of them has moved?

Ask the owner before you change anything. Report their status and add your own note where you disagree.

## Escalation to the leader

Bring an item to the leader only when it is outside the owners' limits, the owners cannot agree, or a priority has to change. Use this form:

```text
SITUATION        Two sentences.
WHY NOW          What happens if nothing is decided, and by when.
OPTIONS          A, B (and "do nothing"), each with cost and consequence.
POSITIONS        Who prefers which and why.
RECOMMENDATION   Yours, labelled as yours.
```

## Parked and declined items

Keep a visible list. Each entry has who asked, why it was parked, and when it will be looked at again. Tell the requester at the time. A request that disappears without an answer teaches people to go around the system.
