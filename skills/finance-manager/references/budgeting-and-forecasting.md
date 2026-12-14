# Budgeting and forecasting

Read this when building an annual budget, a driver-based model, a rolling forecast, scenarios, a headcount plan, or a budget-versus-actual analysis.

## Contents

1. Budget, forecast, and target are three things
2. The budget process
3. Building revenue from drivers
4. Building costs
5. Headcount planning
6. From profit plan to cash and balance sheet
7. Scenarios and sensitivity
8. Rolling forecasts
9. Variance analysis
10. Model hygiene
11. Common budgeting failures

## 1. Budget, forecast, and target are three things

| | What it is | Changes during the year |
|---|---|---|
| **Target** | What the business wants to achieve. An ambition. | Rarely |
| **Budget** | The agreed plan and the spending authority that goes with it. A commitment. | No (it is the fixed yardstick) |
| **Forecast** | The honest current expectation of what will happen. A prediction. | Every month or quarter |

Mixing them causes most planning trouble. A forecast bent toward the target stops being useful as a warning; a budget used as a forecast is out of date by spring. Keep all three and show the gaps between them.

## 2. The budget process

1. **Direction from the owner or general manager:** goals for the year, constraints (cash floor, profitability required, funding expected), and the big bets.
2. **Assumptions page first:** prices, volumes, conversion rates, churn, hiring dates, pay rises, inflation on key costs, exchange rates, payment terms. Each with its basis (history, contract, quote, estimate).
3. **Revenue build** from drivers (section 3).
4. **Cost build** by owner (section 4), bottom-up, against the top-down limits.
5. **Reconcile top-down and bottom-up.** The first pass never fits. Close the gap by choices (drop, delay, shrink), not by raising the revenue assumption.
6. **Cash and balance sheet** (section 6): does the plan fund itself, and when is the low point?
7. **Scenarios** (section 7).
8. **Review and approval** by the owner. What is approved: the numbers, the assumptions, and who may spend what without asking again.
9. **Phase by month** using real seasonality and real dates (hire starts, renewals, campaigns), not the annual figure divided by twelve.
10. **Load into the reporting** so actuals are compared from month one.

Approaches to the cost side:

- **Incremental:** last year plus or minus. Fast; carries forward old waste.
- **Zero-based:** every cost justified from nothing. Thorough; heavy. Useful every few years or for selected areas.
- **Driver-based:** costs follow activity drivers (per customer, per order, per employee). Best where costs scale with volume.

Most small businesses do well with driver-based revenue and variable costs, incremental fixed costs, and a zero-based look at the three largest cost lines each year.

## 3. Building revenue from drivers

Never type a revenue number. Build it from quantities the business can observe and influence.

**Subscription or recurring revenue**

```text
Closing customers  = Opening customers + New customers - Churned customers
New customers      = Leads x Lead-to-customer conversion rate
Churned customers  = Opening customers x Monthly churn rate
Recurring revenue  = Average customers in month x Average revenue per customer
plus expansion (upgrades, added seats) minus contraction (downgrades)
```

**E-commerce or retail**

```text
Revenue = Visitors x Conversion rate x Average order value
        (split new and returning customers; returning = customer base x repeat rate)
less returns and refunds
```

**Services or agency**

```text
Revenue = Billable people x Working hours available x Utilisation rate x Average realised hourly rate
        (or: number of projects x average project value, checked against capacity)
```

**Sales-led B2B**

```text
New bookings = Opening qualified pipeline x Win rate, shifted by sales cycle length
             + (Salespeople fully ramped x Quota x Expected attainment)
Revenue follows bookings by the delivery or recognition pattern
```

**Manufacturing or wholesale**

```text
Revenue = Units by product x Price by product, limited by production or supply capacity
```

Checks on any revenue build:

- **Compare with history.** Growth implied month by month against what was actually achieved before. A plan needing twice the best month ever needs a stated reason.
- **Check capacity.** Can the team, the stock, or the machines deliver that volume?
- **Check the funnel.** Does the marketing budget produce that many leads at historical cost per lead?
- **Ramp new things slowly.** New hires, channels, and products take months to produce; model the delay.
- **Separate existing business from new.** Renewals and repeat customers are far more certain than new sales; show them on different lines.

## 4. Building costs

Classify each line by behaviour:

| Type | Behaviour | Budget method |
|---|---|---|
| **Variable** | Moves with volume (materials, payment fees, shipping, commissions, usage-based hosting) | Rate per unit or percent of revenue x forecast volume |
| **Step-fixed** | Fixed until a capacity limit, then jumps (support staff, warehouse, servers) | Capacity per unit x required volume, with the step dates |
| **Fixed** | Does not move with volume in the period (rent, core salaries, insurance) | Contracts and known amounts |
| **Discretionary** | Chosen each period (marketing campaigns, training, travel, consultants) | Decision by decision, each with an expected result |

Practices:

- Each cost line has one owner who built it and will explain its variances.
- Use quotes and contracts, not round guesses, for the large items.
- Include the annual and lumpy items people forget: insurance, audit and accounting fees, licences, software renewals, taxes, recruitment fees, equipment replacement, legal.
- Apply known price increases at their dates.
- Hold a small contingency as one visible line owned by the general manager, not as padding hidden in every line.
- Tie discretionary spending to triggers: "the second campaign runs if the first reaches X".

## 5. Headcount planning

People are usually the largest cost and the slowest to change, so plan them by name and month.

```text
For each role: start month, gross salary, employer costs percent, benefits, bonus or commission,
               equipment and software per person, recruitment cost, ramp time to full productivity
Monthly cost = (salary + employer costs + benefits) / 12 from the start month
```

- Fully loaded cost is noticeably higher than gross salary; the percentage depends on the country: to verify.
- A hire planned for January and made in March saves cost and also delays whatever that person was meant to produce. Move both.
- Show headcount and cost by team, and revenue per employee as a sanity ratio over time.
- Mark which hires are committed, which depend on a trigger, and which are aspirational.
- Contractors and agencies: budget by scope and rate; note notice periods.

## 6. From profit plan to cash and balance sheet

A budget that stops at profit is unfinished. Convert it:

- **Receivables:** revenue lagged by payment terms actually achieved.
- **Deferred revenue:** cash received ahead of recognition for upfront billing.
- **Inventory:** purchases ahead of sales by lead time and stock policy.
- **Payables:** costs lagged by supplier terms.
- **Sales tax and payroll taxes:** paid on their filing dates.
- **Capital spending:** cash out at purchase, cost spread by depreciation.
- **Debt:** drawdowns, repayments, interest.
- **Income tax:** instalments and final payments on the local schedule (to verify).

Result: monthly closing cash, the lowest point and its month, and whether the minimum balance and any loan covenants hold in every month. If the plan breaks the cash floor, the plan changes, or funding is arranged before the year starts.

## 7. Scenarios and sensitivity

**Scenarios** change several assumptions together into a coherent story:

- **Base:** what is honestly expected. Roughly as likely to be beaten as missed.
- **Downside:** a plausible bad year (a large customer lost, sales cycles longer, a price rise failing). Not the apocalypse; the case you should be able to survive.
- **Upside:** what happens if the bets work, including the cost and cash needed to serve the growth.

For each scenario show revenue, profit, lowest cash point, and the **actions pre-agreed** for it: "if recurring revenue is below X by the end of the second quarter, the two planned hires are frozen".

**Sensitivity** changes one assumption at a time to find which ones matter:

```text
Assumption               Change      Effect on annual profit   Effect on lowest cash
Price                    -5%         ...                       ...
New customers per month  -20%        ...                       ...
Churn                    +1 point    ...                       ...
Days to collect          +15 days    0                         ...
Gross margin             -2 points   ...                       ...
```

Rank by effect. The top three assumptions deserve the monitoring; the rest do not deserve debate.

**Break-even view:** state the revenue at which the plan makes zero profit and the margin of safety (how far planned revenue is above it, in percent).

## 8. Rolling forecasts

- Re-forecast monthly or quarterly: actuals to date plus the best current view of the remaining months. Many teams keep a rolling 12 or 18 months so the horizon never shrinks to nothing at year end.
- Update the drivers, not the totals. Ask owners what changed in their assumptions.
- Keep the original budget untouched beside it. Report three columns: actual, budget, latest forecast.
- Record each forecast version and later compare it to what happened. Forecast accuracy is measurable:

```text
Forecast error percent = (Actual - Forecast) / Forecast x 100
Bias = average error over several periods (always positive or always negative means systematic optimism or caution)
```

- Correct bias at the source. A team that always lands 15 percent under its sales forecast needs a different method, not a 15 percent haircut applied silently.

## 9. Variance analysis

A variance report answers: what is different, how much, why, will it continue, and what is being done.

**Conventions**

- Favourable (F) and unfavourable (U), or signed so that positive always means better for profit. State the convention on the page.
- Show absolute and percent. Set a threshold (for example above 10 percent and above a fixed amount) so that only material lines get commentary.
- Show month and year to date.

**Classify the cause**

| Cause | Meaning | Typical response |
|---|---|---|
| **Timing** | It will happen in another period; the full-year view is unchanged | Move it in the forecast |
| **Volume** | More or fewer units, customers, hours | Check drivers; update forecast |
| **Price or rate** | Selling price, discounting, supplier price, pay rate | Pricing or purchasing action |
| **Mix** | Different proportions of products or customers with different margins | Understand what is being sold more |
| **Efficiency** | More or less input per unit of output | Operational fix |
| **One-off** | Will not recur | Note; exclude from the run rate |
| **Error** | Miscoded, duplicated, missing accrual | Correct the books |
| **Planning error** | The budget assumption was wrong | Fix the forecast and the method |

**Price and volume split for revenue**

```text
Volume variance = (Actual units - Budget units) x Budget price
Price variance  = (Actual price - Budget price) x Actual units
Total           = Actual revenue - Budget revenue
```

Worked example: budget 1,000 units at 50 = 50,000; actual 900 units at 54 = 48,600; total variance -1,400.

```text
Volume variance = (900 - 1,000) x 50 = -5,000  (U)
Price variance  = (54 - 50) x 900    = +3,600  (F)
Sum                                  = -1,400
```

The story is not "revenue 3 percent under budget". It is "we sold 10 percent fewer units, partly offset by an 8 percent higher price", and the question becomes whether the price rise cost the volume.

**Cost variances:** split spend into rate (price per unit of input) and usage (quantity of input) the same way. For variable costs, compare against a **flexed budget** (the budget recalculated at the actual volume); comparing variable costs at different volumes says nothing about efficiency.

**Commentary standard**

Bad: "Marketing was 4,000 over budget due to higher spend."
Good: "Marketing 4,000 over (U, 20 percent): the trade fair fee of 6,000 budgeted for May was invoiced in April (timing, no full-year effect), offset by 2,000 lower ad spend after pausing the campaign that missed its cost-per-lead limit (permanent saving)."

**A profit bridge** (walk) summarises the month for a reader in one line of blocks:

```text
Budget profit                         20,000
  Volume                              -5,000
  Price                               +3,600
  Mix                                   -800
  Variable cost rates                 +1,200
  Fixed costs: timing                 -6,000
  Fixed costs: permanent              +2,000
  One-offs                            -1,500
Actual profit                         13,500
```

Check that the blocks sum to the difference between budget and actual.

## 10. Model hygiene

- **Inputs, calculations, outputs** on separate sheets or clearly separated blocks. Inputs in one colour.
- **No typed numbers inside formulas.** Every constant is a labelled input cell.
- **One formula per row,** copied across; no silent overrides in the middle of a row. If an override is needed, it is a visible input.
- **Time runs left to right,** one column per period, consistent across sheets.
- **Units in a column** beside every line (currency, percent, count, days).
- **Signs are consistent** (costs negative or positive throughout, stated).
- **Built-in checks:** balance sheet balances, cash flow closing cash equals balance sheet cash, sum of parts equals total, no negative stock or cash unless intended. One summary cell shows whether all checks pass.
- **Version and change log:** date, who, what changed, why.
- **A stranger test:** could someone else change the price assumption and trust the result within ten minutes?

## 11. Common budgeting failures

- Revenue set to make the costs affordable instead of built from drivers.
- The "hockey stick": flat for months, then steep growth with no named cause.
- Everything improving at once: more customers, higher price, lower churn, lower cost.
- No time lag between spending and its result.
- Annual figures divided by twelve.
- Hires all starting on the first of January and productive at once.
- Padding hidden in each line, then a cut "across the board".
- A budget finished in the third month of the year it covers.
- "Use it or lose it" spending at year end.
- A forecast adjusted to match the target, so nobody is warned.
- No owner for a cost line.
- Cash never modelled.
