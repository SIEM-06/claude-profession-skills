# Unit economics and decision analysis

Read this when calculating margins, break-even, or customer economics, judging a price change or a discount, evaluating an investment, a hire, or a make-or-buy choice, or reading subscription metrics.

Benchmarks quoted here are orientation from published surveys with their dates. They differ by industry, size, and year. Look up current figures before using one as a standard, and prefer the business's own history.

## Contents

1. Margin vocabulary
2. Contribution margin and break-even
3. Pricing and discount arithmetic
4. Customer economics: CAC, LTV, payback
5. Subscription metrics
6. Cohorts
7. Decision rules: relevant costs
8. Investment appraisal: payback, NPV, IRR
9. Worked decisions
10. Profitability by product and customer

## 1. Margin vocabulary

```text
Revenue
- Cost of goods sold (direct costs of what was sold)
= Gross profit                         Gross margin % = Gross profit / Revenue
- Operating expenses (sales, marketing, administration, R&D)
= Operating profit (EBIT)              Operating margin % = EBIT / Revenue
+ Depreciation and amortisation
= EBITDA
- Interest, - Tax
= Net profit                           Net margin % = Net profit / Revenue
```

**Margin is not markup.**

```text
Margin % = (Price - Cost) / Price
Markup % = (Price - Cost) / Cost
Price from a target margin = Cost / (1 - Margin %)
```

Cost 60, price 100: margin 40 percent, markup 66.7 percent. To earn a 40 percent margin on a cost of 60, price is 60 / 0.6 = 100, not 60 x 1.4 = 84. Confusing the two is one of the most common pricing errors.

What belongs in cost of goods sold must be decided and kept constant: materials, direct labour, shipping to customers, payment processing fees, hosting and third-party usage costs for software, support staff if serving customers is part of delivery. State the definition whenever quoting a gross margin.

EBITDA is not cash flow: it ignores working capital, capital spending, tax, and debt service. Do not present it as cash.

## 2. Contribution margin and break-even

```text
Contribution per unit      = Price - Variable cost per unit
Contribution margin ratio  = Contribution per unit / Price
Break-even units           = Fixed costs / Contribution per unit
Break-even revenue         = Fixed costs / Contribution margin ratio
Units for a target profit  = (Fixed costs + Target profit) / Contribution per unit
Margin of safety %         = (Actual or planned revenue - Break-even revenue) / Actual or planned revenue
Operating leverage         = Total contribution / Operating profit
```

Worked example: price 80, variable cost 32, fixed costs 24,000 a month.

```text
Contribution per unit  = 80 - 32 = 48
Contribution ratio     = 48 / 80 = 60%
Break-even units       = 24,000 / 48 = 500 units a month
Break-even revenue     = 24,000 / 0.60 = 40,000
At 650 units: profit   = 650 x 48 - 24,000 = 7,200
Margin of safety       = (52,000 - 40,000) / 52,000 = 23.1%
Operating leverage     = 31,200 / 7,200 = 4.3 (a 10% change in volume moves profit about 43%)
```

With several products, use the weighted average contribution at the expected mix, and say that the break-even moves if the mix moves.

High operating leverage means profit grows fast above break-even and falls fast below it. Name it when the business has high fixed costs.

## 3. Pricing and discount arithmetic

**How much more volume a price cut needs** (to keep the same total contribution):

```text
Required volume increase % = Discount % / (Contribution margin % - Discount %)
```

**How much volume a price rise can lose:**

```text
Tolerable volume loss % = Price increase % / (Contribution margin % + Price increase %)
```

Table for a quick view (required extra volume after a price cut):

| Contribution margin | 5% cut | 10% cut | 15% cut | 20% cut |
|---|---|---|---|---|
| 30% | +20% | +50% | +100% | +200% |
| 40% | +14% | +33% | +60% | +100% |
| 50% | +11% | +25% | +43% | +67% |
| 60% | +9% | +20% | +33% | +50% |

And the volume that can be lost after a price rise:

| Contribution margin | 5% rise | 10% rise | 15% rise |
|---|---|---|---|
| 30% | -14% | -25% | -33% |
| 40% | -11% | -20% | -27% |
| 50% | -9% | -17% | -23% |
| 60% | -8% | -14% | -20% |

Price is the strongest profit lever in most businesses because a change falls straight to profit. Show this arithmetic whenever a discount is proposed. Other points to raise:

- A discount trains customers to wait for the next one and resets their idea of the fair price.
- Offer something other than price where possible: longer term, faster payment, added scope, a smaller package.
- A discount for a reason (annual prepayment, volume commitment, case study) with an end date is defensible; a discount to close this month is a habit.
- Price rises on existing customers: segment by risk, give notice, explain the value added since the last price, and model churn in a range.
- Price tests need clean comparison groups and enough volume; otherwise say that the result is indicative only.
- Check that price changes comply with contract terms and with consumer law on price claims: to verify locally.

## 4. Customer economics: CAC, LTV, payback

```text
CAC (customer acquisition cost) = Sales and marketing cost in a period / New customers won in that period
        Fully loaded: include salaries, commissions, tools, agencies, ad spend, events.
        State whether it is blended (all new customers) or paid (only those from paid channels).

Gross margin per customer per month = Average revenue per customer per month x Gross margin %

LTV (lifetime value, simple form) = Gross margin per customer per month / Monthly churn rate
        Expected lifetime in months = 1 / monthly churn rate

CAC payback (months) = CAC / Gross margin per customer per month

LTV to CAC ratio = LTV / CAC
```

Worked example: 30,000 spent on sales and marketing in a quarter, 60 new customers; each pays 50 a month at 80 percent gross margin; monthly churn 2.5 percent.

```text
CAC            = 30,000 / 60 = 500
Margin / month = 50 x 0.80 = 40
Lifetime       = 1 / 0.025 = 40 months
LTV            = 40 / 0.025 = 1,600
Payback        = 500 / 40 = 12.5 months
LTV to CAC     = 1,600 / 500 = 3.2
```

Cautions that must travel with these numbers:

- **LTV on gross margin, never on revenue.** Revenue-based LTV overstates what a customer is worth by the cost of serving them.
- **The simple formula assumes constant churn forever.** Real churn is usually highest early and falls. For young businesses with little history, LTV is a guess; cap the lifetime (for example at three to five years) and show the range.
- **Payback is the more robust measure** because it needs no assumption about the far future, and it is the one that drives cash.
- **Time lag:** customers won this quarter came from spending in earlier periods. For long sales cycles, match spend to the period that generated the customers.
- **Blended numbers hide the truth.** Compute by channel and by customer segment. One channel is often carrying another.
- **Do not count unpaid founders' time as zero** if the plan is to hire for that work.
- Rules of thumb often quoted for subscription software, such as an LTV to CAC ratio of about three or more and payback within roughly 12 to 18 months, are conventions, not laws. A business with cash constraints needs shorter payback regardless of the ratio.

For non-subscription businesses:

```text
LTV = Average order value x Gross margin % x Expected number of orders over the customer's life
First-order contribution = Average order value x Gross margin % - Variable fulfilment costs - CAC
```

If the first order does not cover CAC, the business depends on repeat purchases. State the repeat rate needed and the months until payback.

## 5. Subscription metrics

```text
MRR  = sum of monthly recurring charges of active customers (annual contracts / 12)
ARR  = MRR x 12
Excluded: one-off fees, services, usage that is not contractually recurring (state the policy)

MRR movement:
  Opening MRR + New + Expansion - Contraction - Churned = Closing MRR

Logo (customer) churn rate   = Customers lost in period / Customers at start of period
Gross revenue churn rate     = (Churned MRR + Contraction MRR) / Opening MRR
Gross revenue retention (GRR)= (Opening MRR - Churned - Contraction) / Opening MRR      (cannot exceed 100%)
Net revenue retention (NRR)  = (Opening MRR - Churned - Contraction + Expansion) / Opening MRR
        Measured on the same group of customers, usually over 12 months.

Annual churn from monthly    = 1 - (1 - monthly churn)^12       (2% monthly is about 21.5% a year, not 24%)

Burn multiple   = Net cash burned / Net new ARR        (lower is better)
Rule of 40      = Revenue growth % + Profit margin %   (state which margin: EBITDA or free cash flow)
Magic number    = Net new ARR in quarter x 4 / Sales and marketing spend of previous quarter
ARR per employee= ARR / Headcount
```

Reading them:

- NRR above 100 percent means the existing base grows without new customers; below 100 percent, new sales must first refill the leak.
- GRR shows the leak with nothing to flatter it. Always show it beside NRR.
- Split churn into voluntary (the customer chose to leave) and involuntary (failed payments). Involuntary churn is often fixed cheaply with payment retries and card update reminders.
- Bookings, billings, revenue, and cash are four different numbers for the same contract. Label which one is shown.

Orientation from one published survey: Benchmarkit's 2026 SaaS and AI metrics report (survey of 342 B2B software companies, 2025 data, as summarised by a vendor) reported a median CAC payback of about 16 months, median gross revenue retention of about 84 percent, median net revenue retention of about 108 percent for usage-based and about 98 percent for seat-based companies, median growth of about 20 percent, and a median Rule of 40 score of about 25. These are medians of a self-selected sample in one year. Verify against the original and a current edition before relying on them.

## 6. Cohorts

A cohort is a group of customers who started in the same period. Averages across all customers mix old loyal customers with new ones and hide change. A cohort table shows it:

```text
Start month   Customers   M1     M2     M3     M6     M12
Jan            100        92%    87%    84%    76%    65%
Feb            120        90%    84%    80%    71%
Mar            150        85%    77%    72%
```

Read down a column to see whether newer cohorts retain better or worse than older ones at the same age (here: worse, which is a warning even if the total customer count is growing). Read along a row to see where the curve flattens; the flat part is the loyal base. Build cohorts for revenue as well as for customer counts, and per acquisition channel when sample sizes allow. Small cohorts are noisy: say so.

## 7. Decision rules: relevant costs

Only costs and revenues that **differ between the options and lie in the future** matter.

- **Sunk costs are ignored.** What was already spent is the same whichever option is chosen.
- **Opportunity cost counts.** Using a person, a machine, or cash for one thing means not using it for the next best thing.
- **Allocated overhead is not saved** by dropping a product unless the overhead actually goes away. Dropping a product that covers its variable costs and some fixed costs makes the total worse.
- **Capacity changes the answer.** With spare capacity, any order above variable cost adds profit. At full capacity, the order must beat what it displaces: rank by contribution per unit of the scarce resource (per machine hour, per consultant day).
- **Think in cash and time.** When does the money go out and when does it come back?
- **Name what cannot be put in numbers** (risk, strategic fit, effect on the team, customer reaction) separately; do not smuggle it into the figures.

## 8. Investment appraisal: payback, NPV, IRR

```text
Payback period = time until cumulative cash inflows equal the initial outlay
NPV = sum over t of [ Cash flow in period t / (1 + r)^t ]  - Initial outlay
IRR = the discount rate at which NPV = 0
Profitability index = Present value of inflows / Initial outlay
```

- **r, the discount rate,** reflects the cost of the money and the risk: at least the interest rate on borrowing or the return available elsewhere, higher for riskier projects. State the rate and show the result at a rate a few points above and below.
- **Accept if NPV is positive** at the chosen rate. Between exclusive options, the higher NPV wins.
- **Payback** is simple and measures how long cash is exposed; it ignores everything after payback. Use it alongside NPV, especially when cash is tight.
- **IRR** is intuitive but misleads when comparing projects of different size or timing, and can have multiple values when cash flows change sign more than once. When IRR and NPV disagree, follow NPV.
- Use **incremental after-tax cash flows**, include working capital needed and released, include the cost of the team's time if it would otherwise produce something, and exclude sunk costs.

Worked example: equipment costs 50,000 and saves 15,000 a year in cash for 5 years; discount rate 10 percent.

```text
Year   Cash flow   Discount factor (1/1.1^t)   Present value
0      -50,000     1.0000                      -50,000
1       15,000     0.9091                       13,636
2       15,000     0.8264                       12,397
3       15,000     0.7513                       11,270
4       15,000     0.6830                       10,245
5       15,000     0.6209                        9,314
NPV                                              6,862
Payback = 50,000 / 15,000 = 3.3 years.  IRR is about 15.2%.
At a 15% rate NPV is about +280; at 16% it is negative. The decision is sensitive to the rate and to the savings estimate.
```

## 9. Worked decisions

**Can we afford this hire?**

```text
Fully loaded annual cost (salary + employer costs + benefits + equipment + recruitment)   = C
What the hire produces: extra contribution (sales role), cost avoided (replacing a contractor),
   capacity released (what does the freed time earn?), or risk reduced
Break-even: extra revenue needed = C / Contribution margin %
Ramp: months until productive; cash consumed until then
Cash test: does the 13-week and annual cash forecast hold with the hire in the downside case?
Reversibility: notice period and cost of undoing
```

Present: cost, what has to be true for it to pay, by when it should show, and what will be measured.

**Make or buy / hire or outsource**

Compare the avoidable internal cost (not the allocated cost) with the external price plus the cost of managing the supplier, switching, and quality risk. Include capacity: making in-house is cheap if people are idle and expensive if it displaces paid work.

**Should we drop this product or customer?**

Compute its contribution after the costs that would truly disappear. If positive, dropping it lowers profit unless the freed capacity earns more elsewhere. If negative, try repricing or reducing the cost to serve before dropping.

**Special order below normal price**

With spare capacity and no effect on regular customers, accept if price exceeds variable cost. Check the effects first: will regular customers hear of it and expect the same, and does it lock up capacity later?

**Lease or buy**

Compare the present value of the cash flows of each, after tax effects (ask the adviser), and weigh flexibility, maintenance, and obsolescence.

## 10. Profitability by product and customer

- Build a contribution statement by product line and by customer segment: revenue, direct costs, then costs to serve (support time, returns, special terms, payment delay, discounts, delivery).
- Rank customers by contribution, cumulatively. It is common to find that a minority of customers produce more than all the profit and a tail destroys some of it. Verify with the data before saying it.
- Before acting on unprofitable customers: reprice, set minimum order sizes, charge for extras, move them to self-service. Dropping is the last option.
- Be careful with allocations of shared costs. Use a driver that reflects cause (support tickets for support cost, orders for fulfilment), state it, and show results before and after allocation.
