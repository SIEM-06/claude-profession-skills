# Pipeline and forecasting

Read this when designing pipeline stages, running a pipeline or deal review, checking whether there is enough pipeline, forecasting a period, cleaning the CRM, choosing sales metrics, or analysing wins and losses.

## Contents

1. Stages with exit criteria
2. What every open deal must have
3. Pipeline hygiene
4. Coverage: is there enough pipeline
5. Velocity: the four levers
6. Conversion and the funnel
7. Forecasting methods
8. Forecast categories
9. Building the forecast call
10. Pipeline review and deal review
11. Metrics and dashboard
12. Win and loss analysis
13. CRM rules
14. Reporting upward

## 1. Stages with exit criteria

A stage describes where the **buyer** is in their decision, proven by something the buyer did. Define each stage by exit criteria that can be checked. Adapt the names; keep the logic. Five to seven stages are enough.

| Stage | Meaning | Exit criteria (evidence from the buyer) |
|---|---|---|
| 0. Prospect | Target identified, not yet engaged | A reply or a booked first conversation |
| 1. Discovery | First real conversation held | Problem stated by the buyer; fit with ideal customer profile confirmed; a dated next step agreed |
| 2. Qualified | Worth pursuing | Pain and its cost quantified with the buyer; a champion identified; decision process outlined; access to the economic buyer agreed or achieved |
| 3. Solution | Buyer evaluating our approach | Tailored demo or trial done; decision criteria known and addressed; all key stakeholders met; mutual action plan agreed |
| 4. Proposal | Commercial terms on the table | Proposal presented to the economic buyer; price range accepted in principle; paper process and dates confirmed |
| 5. Negotiation and paperwork | Buyer has chosen us, finalising | Verbal or written selection; legal, security, and procurement in progress with named owners and dates |
| 6. Closed won | Signed | Signed agreement or order received; handover started |
| Closed lost / no decision | Ended | Reason recorded; competitor recorded; revisit date if relevant |

Rules:

- A deal moves forward only when the exit criteria are met, whoever asks.
- A deal can move backward. That is honesty, not failure.
- "Proposal sent" is a seller action. The stage is earned when the buyer has engaged with it.
- If a default probability is attached to each stage, derive it from history (section 7), not from a template.

## 2. What every open deal must have

```text
Account and primary contact      plus other contacts and their roles
Amount                           realistic, not the hoped-for maximum
Expected close date              tied to a buyer event or the mutual action plan
Stage                            per the exit criteria
Next step                        specific action, owner, date, and the buyer contact involved
Last meaningful buyer contact    date and what happened
Qualification notes              pain, metric, economic buyer, process, competition
Forecast category                see section 8
Source                           how the deal originated
```

A deal with no dated next step is not being worked. A close date in the past is a data error. A close date that has moved three times is a warning sign.

## 3. Pipeline hygiene

Do this weekly; it takes minutes when done regularly.

- **Close what is dead.** No buyer contact for longer than is normal for the stage, no next step, or no response to a close-out message: close it as lost or no decision, with the reason. It can be reopened.
- **Fix dates.** Every close date in the past is updated or the deal is closed.
- **Fix amounts.** Match the latest proposal.
- **Fix stages** against the exit criteria.
- **Age check.** Flag deals older than about twice the average cycle for their size. Old deals win far less often than their stage suggests.
- **Stuck check.** Flag deals that have stayed in one stage longer than about twice the average for that stage.
- **Single-contact check.** Flag larger deals with only one contact.
- **Push count.** Flag deals whose close date has been moved more than twice.

An inflated pipeline feels safe and produces a missed forecast. A smaller true pipeline tells you early that more must be created.

## 4. Coverage: is there enough pipeline

```text
Pipeline coverage = Qualified open pipeline expected to close in the period / Target remaining for the period
Coverage needed   ≈ 1 / Win rate (from the stage at which "qualified" is counted)
```

- A 25 percent win rate needs about 4 times coverage; 33 percent about 3 times; 50 percent about 2 times. The familiar "three times" rule is only right for a win rate of about one in three.
- Use the win rate measured from the same stage used to count the pipeline, on deals of similar size, over a recent period.
- Count only qualified pipeline with a close date inside the period. Early-stage and stale deals inflate the ratio.
- **Weighted pipeline** (each deal multiplied by its historical stage probability) is a more honest single figure than the raw total.
- **Timing matters.** With a 90-day cycle, a deal created in week ten of a quarter will not close in it. Check coverage for next quarter now.
- Check coverage at the start of the period and weekly. Discovering a gap late leaves no time to fill it.

Worked example: quarterly target 400,000; closed so far 100,000; remaining 300,000; qualified pipeline closing this quarter 750,000; historical win rate from the qualified stage 30 percent.

```text
Coverage           = 750,000 / 300,000 = 2.5 times
Coverage needed    = 1 / 0.30 = 3.3 times
Expected from pipeline = 750,000 x 0.30 = 225,000
Expected shortfall = 300,000 - 225,000 = 75,000
Extra qualified pipeline needed = 75,000 / 0.30 = 250,000, and it must be created early enough to close
```

When coverage is short there are three honest responses: create pipeline fast (and say whether it can close in time), improve conversion on what exists (named deals, specific actions), or lower the forecast now.

## 5. Velocity: the four levers

```text
Sales velocity = (Number of qualified opportunities x Average deal value x Win rate) / Sales cycle length
```

It estimates revenue produced per unit of time, and it shows the only four ways to sell more:

| Lever | How to move it | Watch out for |
|---|---|---|
| More qualified opportunities | Better targeting, more prospecting, marketing, referrals, partners | Quantity at the cost of quality lowers win rate |
| Higher deal value | Sell to larger customers, sell more scope, hold price, multi-year terms | Larger deals lengthen the cycle |
| Higher win rate | Better qualification, discovery, multi-threading, proof, deal reviews | Disqualifying more raises win rate and lowers count; check the product |
| Shorter cycle | Mutual action plans, early paper process, faster responses, remove steps | Rushing buyers lowers win rate |

Worked example: 40 opportunities, average 12,000, win rate 25 percent, cycle 60 days: (40 x 12,000 x 0.25) / 60 = 2,000 a day. Raising the win rate to 30 percent gives 2,400; cutting the cycle to 50 days gives 2,400 as well. Compare the effort of each.

Measure by segment (deal size, industry, source); the blended figure hides that one segment may be fast and profitable and another slow and unwinnable.

## 6. Conversion and the funnel

Track how deals move between stages, by cohort (deals created in the same month), not only as a snapshot.

```text
Stage                Entered   Moved on   Conversion   Median days in stage
Discovery              100        55         55%            9
Qualified               55        33         60%           14
Solution                33        20         61%           21
Proposal                20        13         65%           12
Negotiation             13        10         77%           10
Won                     10                 (10% overall)   66 total
```

Reading it:

- The **largest drop** shows where to coach or change the process. A big loss after the demo points to discovery; after the proposal, to value and decision makers; in negotiation, to price discipline or the paper process.
- The **longest stage** shows where deals wait. Find what they wait for.
- Compare by seller, source, and segment. Differences are the coaching agenda.
- Low early conversion with high late conversion is healthy (qualifying out early). The reverse means poor deals are being carried to the end.

## 7. Forecasting methods

No method is right alone. Use two and compare; where they disagree, find out why.

| Method | How | Good for | Weakness |
|---|---|---|---|
| **Stage-weighted** | Sum of amount x historical win probability of the stage | A quick, consistent baseline | Ignores deal specifics, age, and timing; probabilities drift |
| **Category roll-up** | Sellers place each deal in commit, best case, or pipeline; manager inspects and adjusts | Judgement about specific deals | Optimism and sandbagging; depends on inspection |
| **Historical run rate** | What similar periods produced, adjusted for capacity and seasonality | Many small, fast deals; sanity check | Blind to change |
| **Conversion from pipeline created** | Pipeline created x conversion x timing by cohort | Early view of future periods | Needs clean history |
| **Deal by deal** | Each significant deal assessed against evidence (scorecard, mutual plan) | Few large deals | Laborious; subjective |
| **Capacity-based** | Ramped sellers x quota x typical attainment | Annual planning | Says nothing about this quarter's deals |

**Deriving stage probabilities from history.** For each stage, take all deals that entered it in a past period and count how many were eventually won:

```text
Probability(stage) = Deals that reached the stage and were won / All deals that reached the stage (and are now closed)
```

Recompute every few months, separately for clearly different deal types. Reduce the probability of deals that are much older than the normal cycle.

**Recurring revenue** forecasts add renewals and expansion: renewals due x expected renewal rate, plus expansion pipeline, minus expected contraction. Renewals are usually the largest and most predictable part; forecast them separately.

## 8. Forecast categories

Definitions must be written and shared, or the words mean something different to each seller. A common set:

| Category | Definition | Typical evidence |
|---|---|---|
| **Closed** | Signed in the period | Signed document or order |
| **Commit** | The seller expects to close it in the period and would be surprised if not | Economic buyer has agreed; terms accepted; paper process under way with dates inside the period; no known blocker |
| **Best case** (or probable) | Could close in the period if things go right | Strong champion; proposal presented; one or two open items with a path to resolve them in time |
| **Pipeline** | Open in the period but not expected to close in it without something changing | Earlier stage or significant unknowns |
| **Omitted** | Not counted | Too early, stalled, or closing later |

From these, state three numbers:

```text
Low (floor)   = Closed + the commit deals you are sure of
Call (likely) = Closed + commit + the realistic share of best case (from history)
High          = Closed + commit + best case + a small share of pipeline
```

Measure over time what share of each category actually closed. If only 60 percent of "commit" closes, the definition or the discipline needs work.

## 9. Building the forecast call

1. **Clean the data first** (section 3).
2. **Start from closed.**
3. **Inspect commit deals one by one:** what did the buyer do that supports it; who signs; what remains; what dates does the paper process need; what could stop it.
4. **Inspect best case:** what has to happen, by when, and who is doing it.
5. **Compare with the stage-weighted figure and with history** for this point in the period (many businesses close a predictable share of the period's total by each week).
6. **Check the run rate** part (small, fast deals that are not in the pipeline yet).
7. **State the call as a range** with the likely figure, and list the deals that swing it.
8. **Name the risks and the actions** to reduce them.
9. **Compare with last week's call** and explain every change.

Forecasting behaviour to insist on:

- **No surprises late.** A slipping deal is called as soon as it is known.
- **No happy ears.** Evidence is what the buyer did, not what they said they felt.
- **No sandbagging.** Hiding deals to beat a low forecast harms planning as much as optimism.
- **Close dates follow the buyer's process,** not the seller's period end.
- **Accuracy is measured:** forecast at the start, at the midpoint, and near the end, each against the result. Track by seller and coach the pattern (always high, always low).

```text
Forecast accuracy = 1 - |Actual - Forecast| / Actual
```

## 10. Pipeline review and deal review

Two different meetings. Do not mix them.

**Pipeline review (weekly, per seller, 30 minutes).** Purpose: is the pipeline true and sufficient?

```text
1. Numbers: closed to date, forecast range, coverage this period and next.
2. Changes since last week: new, advanced, slipped, lost. Why?
3. Hygiene exceptions: no next step, overdue dates, stale, single contact.
4. Top deals: one line each on what the buyer does next and by when.
5. Pipeline creation: is enough being added for next period?
6. Actions: who does what by when.
```

**Deal review (as needed, one deal, 20 to 30 minutes).** Purpose: improve the strategy on an important or stuck deal.

```text
1. The seller presents the one-page deal strategy.
2. Questions that test evidence:
   - What problem are they solving, and what does it cost them? In whose words?
   - Who signs? When did we last speak with them? What do they need to see?
   - Who wants this to happen, and what have they done for us?
   - Who does not want it, and why?
   - What are the steps and dates between now and signature? Who told us?
   - What are they comparing us with? Why would they choose that instead?
   - Why would they do nothing?
   - What is the next step, and has the buyer agreed to it?
3. Gaps become actions with dates.
4. Decide: pursue as is, change approach, bring in help, or stop.
```

Run reviews as coaching: ask questions, let the seller find the gap, agree one or two actions. A review that feels like an interrogation teaches people to hide deals.

## 11. Metrics and dashboard

Keep a small set, defined in writing, with trend lines.

**Results**

- Revenue or bookings against target; new, renewal, and expansion separately.
- Win rate (by count and by value), from a named stage.
- Average deal value; average discount.
- Sales cycle length (median, by segment).
- Quota attainment and its spread across sellers.

**Leading indicators**

- Qualified pipeline created per week, by source.
- Coverage for this period and next.
- Stage conversion rates and time in stage.
- Meetings held with new prospects; meetings with economic buyers.
- Pipeline age and push counts.

**Efficiency and health**

- Customer acquisition cost and payback (with finance).
- Forecast accuracy.
- Ramp time of new sellers.
- Retention and net revenue retention of sold customers.
- Share of revenue from the largest customer (concentration).

Cautions: activity counts (calls, emails) are inputs worth watching for coaching, never goals in themselves; averages hide spread, so show medians and distributions; every metric can be gamed, so pair them (pipeline created with conversion, win rate with deal count, bookings with discount and retention).

## 12. Win and loss analysis

- **Record a reason on every closed deal,** won, lost, or no decision, from a short fixed list plus free text: price, missing capability, competitor preferred, no budget, no decision or priority changed, timing, lost champion, poor fit, could not reach the decision maker, other.
- **Ask the buyer.** For significant deals, a 15-minute conversation, ideally by someone other than the seller: what prompted the search, who was involved, what mattered most, how the options compared, what decided it, what nearly changed it.
- **Analyse quarterly by pattern:** win rate by segment, size, source, competitor, seller, and number of contacts engaged. Where is the business strong and where is it wasting effort?
- **Treat "price" with suspicion.** It is the polite answer. Ask what they would have paid for which difference.
- **Separate no-decision from lost to a competitor.** They need different fixes: the first is a value and urgency problem, the second a differentiation problem.
- **Close the loop:** qualification rules, messaging, product gaps, pricing, and training change because of what was found. Report the top three findings to the general manager.

## 13. CRM rules

The CRM is the business's memory of its customers and the only basis for a forecast. A few rules, enforced:

- If it is not in the CRM, it did not happen (for the forecast and for the review).
- Update on the day: after every buyer contact, the notes, next step, stage, amount, and date.
- Notes are facts: who said what, what was agreed. Not "great call".
- One owner per account and per deal.
- Required fields are few and enforced at stage changes; every extra field costs selling time.
- Duplicates are merged; contacts who opted out are marked and suppressed.
- Customer data is handled under the applicable privacy law: collect what is needed, keep it accurate, honour deletion and access requests, restrict exports.
- Closed lost is not deleted. It is the raw material of next year's prospecting.

## 14. Reporting upward

Weekly to the general manager, half a page:

```text
RESULT      Closed this period: X of target Y. Forecast: low / call / high.
STATUS      On track / At risk / Off track, with the reason in one line.
CHANGES     What moved since last week and why (won, slipped, lost).
PIPELINE    Coverage this period and next; pipeline created this week against the need.
KEY DEALS   Three to five deals that decide the period: next buyer step and date, main risk.
MARKET      What buyers are saying: recurring objections, competitor moves, pricing pressure.
NEEDS       Decisions or help required (pricing approval, executive contact, product question), with dates.
```

Give the number you believe, not the number wanted. If the target will be missed, say so as soon as the evidence shows it, with the size of the gap and what can still be done.
