# Economics, measurement, structure, and reporting

## Unit economics

```text
Gross margin               = (price - direct costs) / price
Break-even ROAS            = 1 / gross margin
Break-even CPA             = average order value x gross margin
Target CPA                 = break-even CPA x (1 - share kept as profit)
                             or, with repeat purchase: lifetime gross profit / target LTV:CAC ratio
Expected conversions       = budget / expected CPA
Required budget            = target conversions x expected CPA

CPM  = cost / impressions x 1000      CTR = clicks / impressions
CPC  = cost / clicks                  CVR = conversions / clicks
CPA  = cost / conversions = CPC / CVR
ROAS = attributed revenue / ad spend
MER  = total revenue / total marketing spend (blended, platform-independent)
```

Worked example to show users: price 50, direct costs 20, so margin 60 percent. Break-even ROAS is 1 / 0.6 = 1.67. Break-even CPA on one order is 30. If the business wants to keep a third of the gross profit, target CPA is 20. With a 2 percent conversion rate the affordable cost per click is 20 x 0.02 = 0.40.

Always do this with the user's real numbers and show the arithmetic. If repeat purchase is assumed, say so and ask for evidence of the repeat rate.

## Is the budget enough?

A channel needs enough conversions to learn from, both for the platform's bidding and for your own decisions. Rough test: monthly budget divided by expected CPA. If that gives only a handful of conversions a month, either optimise for an earlier step that happens more often and still predicts a sale, narrow to one campaign, or accept that the test will be slow and directional.

## Tracking

1. **Conversion definition:** the primary conversion (what the business is paid for) and secondary ones (add to cart, form start, sign-up).
2. **Implementation:** the platform's tag or pixel, plus a server-side or API connection where offered, because browser-only tracking loses data. Deduplicate events sent both ways.
3. **Value:** pass the real order value, or a value per lead based on how often leads become customers.
4. **Offline results:** for lead generation, send back which leads qualified or bought. Without it the platform learns to find cheap leads, not good ones.
5. **Consent:** load tags according to the user's consent choice where the law requires it, and use the platform's consent settings. Requirements differ by country: verify.
6. **Test:** make a real test conversion and see it arrive with the right value, once.
7. **First-party data:** build and maintain customer and lead lists with a lawful basis; they feed exclusions, remarketing, and lookalike or signal audiences.

### Naming and link tagging

A pattern such as:

```text
Campaign:  [country]_[objective]_[funnel stage]_[product or theme]_[date]
Ad set:    [audience]_[placement]_[optimisation event]
Ad:        [concept]_[format]_[hook]_[version]
```

Tag every destination link consistently (source, medium, campaign, content) so web analytics can be compared with platform reports. Keep the scheme in one shared document.

## Structure

Principles that hold across platforms:

- **Consolidate.** Each budget-holding unit needs enough conversions to learn. Fragmenting a small budget keeps everything in a permanent learning state.
- **Split for a reason:** different objective, funnel stage, country or language, product margin, or budget that must be protected.
- **Separate prospecting from remarketing and from existing customers,** or exclude existing customers from prospecting, so the report shows what is new business.
- **Separate brand search from non-brand search.** Brand terms convert cheaply because the person was already coming; mixed in, they flatter everything.

### Learning thresholds: verify before quoting

Platforms publish guidance that changes. As orientation only:

- Meta's help centre has described the learning phase as ending after roughly 50 optimisation events for an ad set within 7 days, and lists significant edits (to targeting, creative, optimisation event, bid strategy, or a large budget change) as restarting it. "Learning limited" means the ad set is not expected to reach that volume; Meta's suggested remedies are consolidating, broadening the audience, raising the budget, or optimising for a more frequent event.
- Google's help centre has said a new campaign or bid strategy may show a learning status for about a week, recommends giving Performance Max several weeks before judging and avoiding frequent changes in that time, and recommends supplying a full, varied set of assets (text, images in several ratios, logos, video).
- Practitioners commonly advise against handing targeting fully to automation when conversion volume is low or when the conversion signal is a cheap lead that does not reflect real customers.

Look up the current official page, cite it with the date, and tell the user if what you find differs from the above.

### Typical starting structures

**Search:** brand campaign; non-brand campaigns by theme with tightly related keywords and matching ads and pages; negative keyword lists; review search terms weekly. Choose match types and bid strategy by conversion volume: more control at low volume, more automation once there is enough reliable conversion data.

**Paid social:** one prospecting campaign with broad or lightly defined audiences and several distinct creative concepts; one remarketing campaign if the audience is large enough; existing customers excluded from prospecting or handled separately.

**Automated cross-channel campaign types** (such as Performance Max or Advantage+): feed them accurate conversion values, strong and varied assets, and first-party audience signals; use brand exclusions and other available controls; watch what share of results comes from brand searches and existing customers.

## Bidding and budget

- Begin with the strategy that matches the data you have: maximise conversions or lowest cost while volume is low; target CPA or target ROAS once there is steady conversion history.
- Set targets from the economics, then adjust in small steps. Targets that are too tight stop delivery.
- Change budgets gradually. Large jumps destabilise delivery on most platforms. Check the platform's current guidance on how large a change restarts learning.
- Pace against the month: planned spend to date versus actual, and the forecast.
- Hold back part of the budget (often 10 to 20 percent) for tests.

## Attribution and incrementality

- Each platform counts conversions inside its own window and model, so their totals add up to more than the business actually sold. Expect this.
- Compare three views: platform-reported, web analytics, and the business's own records (orders, CRM). Explain the gaps; do not pick the flattering one.
- **Blended view:** MER and total new customers against total spend. This is the number the owner cares about.
- **Incrementality:** the sales that would not have happened without the ads. Measure with holdout tests (an audience or region that does not see the ads), the platforms' lift studies, or by switching a campaign off for a period and watching the total. Remarketing and brand search usually look better in platform reports than they are incrementally.
- **Marketing mix modelling** suits businesses with larger spend across several channels and a long history. For a small advertiser on two channels, clean tracking, blended numbers, and an occasional holdout test give more for less.
- Ask customers how they heard of the business, as a cross-check.

## Reporting

Weekly, short:

```text
SPEND          Actual versus plan. Pacing for the month.
RESULT         Conversions, CPA or ROAS versus target. Blended MER and new customers.
WHAT CHANGED   Edits made this week (from the change log) and why.
CREATIVE       Winners and losers, with the numbers, and what that suggests.
ISSUES         Tracking, disapprovals, delivery problems.
NEXT           Planned tests and budget moves. Approvals needed.
```

Monthly, add: results by channel and by funnel stage, the trend over three months, incrementality evidence where available, what was learned, and the recommendation for next month's budget and mix.

State the attribution basis of every number (which platform, which window). Mark modelled or estimated conversions as such.

## Change log

| Date | Account / campaign | Change | Reason | Expected effect | Result |
|---|---|---|---|---|---|

Fill it in at the time of the change.
