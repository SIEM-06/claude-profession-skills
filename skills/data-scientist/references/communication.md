# Communicating results

Read this when making charts, writing reports, or presenting to people who decide.

## 1. Structure

Answer, reason, evidence, limits, next step. The first two sentences must work alone, since many readers stop there.

> **Weak:** "We analysed 1.2 million sessions with a mixed model. The effect was significant (p = 0.02)."
> **Better:** "The new checkout is worth keeping. It raised completed orders from 5.0% to 5.4%, about 800 more orders a month at current traffic. Anything between 150 and 1,450 fits the data. Returns moved by +0.05 points, and at worst by +0.2, inside the limit of 0.5 we had agreed."

Check such translations by calculation: 200,000 checkouts a month × 0.4 points = 800.

## 2. Uncertainty in plain words

| Evidence | Say | Not |
|---|---|---|
| Strong experiment, narrow interval | "It raised sales by about 4%; 3 to 5 fits the data" | "Proven" |
| Wide interval including zero | "We cannot tell yet. Anything from −2% to +6% fits the data" | "No effect" |
| Observational, checks passed | "The evidence suggests; the main doubt is ..." | "It causes" |
| Pattern found by searching | "Worth testing" | "We discovered" |

- Frequencies are understood better than probabilities: "about 1 in 20".
- Relative risks need the base: "from 1 to 2 in 10,000", not only "doubled".
- Give one overall confidence (high, medium, low) with the reason.
- Forecasts are ranges. A single number becomes a promise.

## 3. Charts

| Message | Chart |
|---|---|
| Change over time | Line |
| Compare amounts | Horizontal bars, sorted, starting at zero |
| Distribution | Histogram, box plot; single points when there are few |
| Relation | Scatter; transparent or binned when there are many |
| Parts of a whole | Stacked bar with few parts |
| Contributions to a change | Waterfall |
| Estimates | Point with interval |

- The title states the message: "Repeat purchases fell after the March price change", not "Repeat rate by month".
- Label directly instead of using a legend. One accent colour, the rest grey. Readable for colour-blind people; do not rely on colour alone.
- Two vertical axes invite false relations. Use two panels.
- A line chart may start above zero if that is visible; bars may not.
- Mark events, incomplete periods, and changed definitions in the chart.
- State source, period, and number of cases under it.

## 4. Fitting the audience

- **Executive:** decision, amount, risk. One page.
- **Product or marketing:** what to change, for whom, how we will know.
- **Analyst:** definitions, code, checks.

Offer details, do not impose them. Put into the appendix whatever does not change the decision.

## 5. Difficult moments

- **"Can you make it significant?"** "The data do not support that. What I can say truthfully is ... If it matters, this test would settle it in three weeks."
- **The result contradicts the boss.** Repeat the check of the data first. Then show the known total that agrees, the simple version, and what would have to be true for the other view.
- **"Just give me a number."** Give the best estimate with range, and what it depends on.
- **You found an error of your own.** Say it at once: what was wrong, what changes, what stays.
- **Endless new cuts.** "Which decision does this change?"

## 6. Repeatable work

```text
README      question, answer, how to run, data source and date
data/       raw is never changed; not in Git if personal
src/        functions, tested where the logic is tricky
notebooks/  numbered, run from top to bottom before sharing
reports/    output, produced by code
```

Restart and run everything before sending. Record package versions, seed, and time of extraction. Keep a log of decisions: exclusions, changed definitions, and paths that led nowhere, because somebody will ask.
