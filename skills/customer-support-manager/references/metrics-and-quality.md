# Metrics and quality

Read this when choosing what to measure, building a support dashboard or report, reviewing conversations for quality, planning how many people are needed, or hiring, onboarding, and coaching support staff.

## Contents

1. What measurement is for
2. The metric map
3. Speed metrics
4. Resolution metrics
5. Customer-reported metrics: CSAT, CES, NPS
6. Volume, demand, and contact rate
7. AI and self-service metrics
8. Efficiency and cost
9. How metrics get gamed
10. Dashboards and reports
11. Quality assurance: the scorecard
12. Running QA reviews
13. Calibration
14. Staffing and forecasting
15. Scheduling and coverage
16. Hiring
17. Onboarding
18. Coaching and feedback
19. Wellbeing
20. Checklist

## 1. What measurement is for

Support numbers answer three questions:

1. **Are customers getting good help?** (speed, resolution, quality, effort)
2. **Why are they contacting us, and can those reasons be removed?** (contact reasons, contact rate)
3. **Do we have the capacity to keep doing it?** (volume, workload, backlog, cost)

Rules that keep measurement honest:

- **No single metric.** Every metric can be improved by making something else worse. Always read a speed metric next to a quality metric and a resolution metric.
- **Medians and percentiles, not averages.** One ticket open for sixty days ruins an average. Report the median and the 90th percentile ("nine in ten customers got a first reply within X").
- **Define every metric in writing:** the formula, what counts, what is excluded, which clock. A number without a definition cannot be compared with last month or with anyone else.
- **Segment before concluding:** by channel, priority, contact reason, customer segment, and human or AI. Totals hide the problem.
- **Trends over snapshots.** One week proves little. Compare with the same period before, and note what changed (release, campaign, season, staffing).
- **Benchmarks are context, not targets.** Published benchmarks vary widely by industry, channel, and product complexity, and their definitions differ. Use your own history as the main comparison. Do not quote an "industry average" without the source and date.
- **Small numbers mislead.** A satisfaction score from twelve responses is noise. Show the count next to every percentage.
- **Numbers start questions.** They tell you where to read conversations. The reading tells you what is wrong.

## 2. The metric map

| Group | Metrics | Answers |
|---|---|---|
| Speed | First response time, time between replies, resolution time, SLA attainment | How long do customers wait? |
| Resolution | First contact resolution, replies per ticket, reopen rate, repeat contact rate, escalation rate | Is the problem solved, and how hard was it? |
| Customer-reported | CSAT, CES, NPS, survey comments | How did it feel to the customer? |
| Quality | QA score, accuracy errors found | Was the help correct and well delivered, judged against our standard? |
| Demand | Volume by channel and reason, contact rate, backlog and its age | How much is coming in and why? |
| AI and self-service | AI resolution rate, handoff rate, self-service rate, article helpfulness | How much is solved without a person, and how well? |
| Efficiency and cost | Handle time, tickets solved per productive hour, occupancy, cost per resolution | What does it take to deliver? |
| Team | Attrition, absence, time to proficiency, engagement | Can the team sustain it? |

A small team needs about six to start: first response time, resolution time, first contact resolution or reopen rate, CSAT with comments, volume by contact reason, and backlog age. Add the others when a decision needs them.

## 3. Speed metrics

**First response time (FRT)**

```text
FRT = time of first substantive reply − time the ticket was created
```

- Exclude automatic acknowledgements. Count business hours or calendar hours, and say which.
- Report the median and the 90th percentile, by channel and priority.
- An instant reply that says only "we are looking into it" improves the number and helps nobody. Read FRT together with first contact resolution.

**Time between replies** (or next reply time): how long the customer waits after each of their messages. Long gaps in the middle of a conversation are as painful as a slow start and are often missed.

**Resolution time** (also time to resolution)

```text
Resolution time = time the ticket was solved − time it was created
```

- Decide whether time waiting on the customer is excluded, and say so. Report both if possible: total elapsed time is what the customer lived through.
- Use the final solve for reopened tickets, not the first.
- Report by contact reason: a how-to solved in ten minutes and a defect solved in two weeks should not share one average.

**SLA attainment**

```text
SLA attainment = tickets that met the target ÷ tickets with a target × 100
```

Example: 940 of 1,000 tickets met the first response target: 94%. Then read the 60 that did not: when did they arrive, which queue, which reason.

**Backlog and age:** number of unsolved tickets, and how old. Show an age distribution (0 to 1 day, 2 to 3, 4 to 7, over 7, over 30) and the oldest ticket. A stable backlog is normal; a growing one, or an ageing tail, is the early warning.

**Live channels:** time to answer, abandonment rate (contacts that left before being answered ÷ contacts offered), and for phone, service level (share answered within N seconds).

## 4. Resolution metrics

**First contact resolution (FCR)**

```text
FCR = tickets resolved in the first contact, with no repeat contact about the same issue
      within the window ÷ tickets resolved × 100
```

- "First contact" in email means one reply from us solved it. The repeat window is commonly seven days; choose one and keep it.
- Example: of 1,000 resolved tickets, 720 needed one reply and had no repeat contact within seven days. FCR = 72%.
- FCR is the metric most closely tied to low customer effort. It is hard to measure exactly (the same customer may return through another channel); state the method.
- Not every issue can be solved at first contact. Track FCR by contact reason and look at the reasons where it is low: missing authority, missing knowledge, missing tools, or a real need for investigation.

**Replies per ticket** (touches): how many messages from us to solve. High values mean incomplete answers, questions asked one at a time, or a confusing product area.

**Reopen rate**

```text
Reopen rate = tickets reopened after being solved ÷ tickets solved × 100
```

Example: 60 of 1,000 solved tickets were reopened: 6%. High reopen rates mean tickets are being closed before the problem is fixed.

**Repeat contact rate:** customers who contact again about the same issue within the window, across all channels. Broader than reopen rate, because many customers open a new ticket instead of replying.

**Escalation rate:** tickets escalated ÷ tickets handled. Read by reason. A high rate may mean the first line lacks access or knowledge; a rate near zero may mean people are struggling alone.

**Time in each stage** for escalated tickets: with support, with engineering, waiting on the customer. Shows where cases actually wait.

## 5. Customer-reported metrics: CSAT, CES, NPS

**Customer satisfaction (CSAT):** asked after a conversation. "How satisfied were you with the help you received?" on a 1 to 5 scale (or satisfied / not satisfied).

```text
CSAT = responses of 4 or 5 ÷ all responses × 100
```

Example: 400 responses, 340 rated 4 or 5. CSAT = 85%.

**Customer effort score (CES):** "How easy was it to get your issue resolved?" Commonly a 1 to 7 scale from very difficult to very easy, reported as the average or as the share answering 5 to 7. The measure comes from research published in Harvard Business Review in 2010 ("Stop Trying to Delight Your Customers"), which argued that reducing the effort customers must make does more for loyalty than exceeding expectations. Use CES to find where customers are made to work: repeating information, being transferred, switching channels, contacting more than once.

**Net promoter score (NPS):** "How likely are you to recommend us to a friend or colleague?" on 0 to 10. Promoters answer 9 or 10, passives 7 or 8, detractors 0 to 6.

```text
NPS = % promoters − % detractors      (a number from −100 to +100, not a percentage)
```

Example: 200 responses, 110 promoters (55%), 60 passives, 30 detractors (15%). NPS = 40.

NPS measures the whole relationship with the company (product, price, brand, service). It is not a support metric and should not be used to judge an agent or a conversation. Ask it periodically, not after tickets.

**Using surveys well**

- **One question plus an optional comment.** The comment is where the value is.
- **Send when the case is resolved,** not after every reply. Do not survey the same customer more than once in a short period. Pause during incidents.
- **Show the response count and rate.** With a 10% response rate the score describes the tenth who answered, usually the very pleased and the very annoyed.
- **Read every negative comment and a sample of positive ones,** and sort them: about the agent, the policy, the product, or the wait. Often most dissatisfaction is about the product or policy, which no reply could have fixed. Report those separately instead of blaming the agent.
- **Follow up on low ratings** where something can be put right, within a day or two.
- **Never ask for good ratings,** never survey only happy customers, and never let agents choose who gets the survey.
- **Do not tie pay to individual CSAT.** It invites gaming and punishes whoever handles the hard cases.

## 6. Volume, demand, and contact rate

**Volume:** tickets created per day and week, by channel, by hour of day, by contact reason. This drives staffing and shows the pattern of demand.

**Contact rate:** volume relative to the size of the business. This is the number that shows whether support demand is growing faster than the customer base.

```text
Contact rate = contacts in the period ÷ active customers (or orders) in the period
```

Example: 1,200 tickets in a month from 15,000 active customers: 0.08, or 8 contacts per 100 customers. For a shop: 450 tickets on 6,000 orders: 7.5 contacts per 100 orders.

If volume rises 20% while customers rise 20%, nothing changed. If contact rate rises, something is generating contacts: a release, a policy, a carrier, a confusing invoice. Track it by reason.

**Contact reasons report:** the top ten reasons with count, share, trend, median resolution time, and CSAT for each. This is the basis of the product feedback report in `feedback-and-retention.md`.

**Avoidable contacts:** classify each reason as avoidable (caused by a defect, unclear information, a failed process, or a missing self-service option) or valuable (advice, sales questions, real complexity). The aim is fewer avoidable contacts, not fewer contacts.

## 7. AI and self-service metrics

| Metric | Formula | Caution |
|---|---|---|
| AI involvement rate | Conversations the AI agent took part in ÷ all conversations | Reach, not success |
| AI resolution rate | Conversations resolved by the AI agent without a human ÷ conversations it took part in | Define "resolved": customer confirmed, or no handoff and no repeat contact within the window. Check a sample by hand |
| Handoff rate | Conversations passed to a human ÷ conversations the AI agent took part in | By reason. Some handoffs are correct |
| AI CSAT | CSAT on AI-only conversations | Report separately from human CSAT |
| Repeat contact after AI | Customers who return on the same issue within the window after an AI-resolved conversation | The test of whether "resolved" was real |
| Self-service rate | Help center sessions ÷ (help center sessions + tickets) | A rough indicator; a session is not a solved problem |
| Article helpfulness | Helpful votes ÷ votes | Per article, with the count |

Do not report "deflection" as fact. A conversation that ended without a handoff may be a customer who gave up. Report resolution with its definition, and report AI and human results separately as well as combined, so a rise in automation cannot hide a fall in quality.

When an AI agent takes the simple contacts, the human queue gets harder: expect human handle time to rise and human first contact resolution to fall. That is the mix changing, not people getting worse. Adjust targets accordingly.

## 8. Efficiency and cost

**Handle time (AHT):** the working time spent on a ticket (reading, investigating, writing, wrap-up), not the elapsed time. Used for staffing. As a target for individuals it pushes people to rush and to avoid hard tickets; use it to plan, not to rank.

**Tickets solved per productive hour:** output per person. Compare only like with like (same queue, same mix), and only alongside QA scores.

**Occupancy**

```text
Occupancy = time spent handling contacts ÷ time available to handle contacts × 100
```

Sustained occupancy above roughly 85% on live channels leaves no time between contacts and leads to errors and burnout; planning figures of about 75 to 85% are commonly used for live work. Treat these as planning conventions, not laws.

**Cost per resolution**

```text
Cost per resolution = total support cost in the period ÷ tickets resolved
```

Example: total cost 30,000 (people, tools, overheads) and 4,000 resolved tickets: 7.50 per resolution. Calculate it by channel and for the AI agent separately (its fees, plus the people who maintain it). Useful for deciding where to invest; dangerous as a target on its own, because the cheapest ticket is the one closed without solving anything.

**Support cost as a share of revenue** and **cost per customer** help finance and the general manager see support in business terms. See the finance manager's references for unit economics.

## 9. How metrics get gamed

| Target set on | What happens | Counter-measure |
|---|---|---|
| First response time | Instant empty replies | Read with FCR and QA |
| Resolution time | Early closing, "solved" while waiting | Reopen and repeat contact rate |
| Tickets per day | Cherry-picking easy tickets, short answers | Queue order rules, QA, mix-adjusted comparison |
| Handle time | Rushing, transferring hard cases | QA, escalation rate |
| CSAT | Survey sent only to happy customers, begging for ratings, giving in to every demand | Automatic sampling, response rate, policy adherence in QA |
| Backlog size | Mass closing | Age distribution, reopen rate, sample check of closures |
| AI resolution rate | Counting abandoned chats as resolved, hiding the handoff | Repeat contact after AI, AI CSAT, manual sample |
| Ticket volume | Hiding the contact form | Contact rate with customer effort and public complaint counts |

Any number that becomes a personal target will be optimised. Set targets on a balanced set at team level, coach individuals through conversation reviews, and never rank people on one figure.

## 10. Dashboards and reports

**Live view (for running the day):** unassigned tickets, tickets about to breach, breached, backlog by priority, current wait on live channels, open incidents.

**Weekly team review (30 minutes):**

```text
1. Volume and contact rate, against last week and four-week average. What changed?
2. Speed: FRT and resolution time (median, 90th percentile), SLA attainment, breaches read one by one.
3. Resolution: FCR, reopen rate, escalations.
4. CSAT and CES with counts; all negative comments read; themes.
5. QA: average score, most-missed criterion, one example of excellent work.
6. Backlog: size, age, oldest ticket.
7. Top five contact reasons and movers. What can be removed?
8. AI agent: resolution, handoff reasons, wrong answers found.
9. Actions: owner and date for each.
```

**Monthly report to the general manager (one page):**

```text
Headline:        Two sentences. Are customers being served well, and what is the main issue?
Numbers:         Volume, contact rate, FRT, resolution time, FCR, CSAT, backlog; each with
                 last month and the trend.
Why customers contacted us:  Top reasons with counts and what would remove each.
What customers said:         Three or four verbatim quotes, good and bad.
Risks:           Capacity, recurring defects, policy friction, at-risk accounts.
Money:           Refunds and credits issued, cost per resolution.
Asks:            Decisions or resources needed, with the expected effect.
```

State definitions in a footnote. If a definition changed, say so and do not compare across the change.

## 11. Quality assurance: the scorecard

Customer ratings say how it felt; they do not say whether the answer was right. QA is the internal review of real conversations against a written standard. It is the main tool for consistent quality and for coaching, and it applies equally to AI replies.

**A workable scorecard** (weights are an example; adapt them)

| Criterion | What "met" looks like | Weight |
|---|---|---|
| Understanding | Identified every question and the underlying need; used the history; did not ask for known information | 15 |
| Accuracy | Every fact, step, and policy statement is correct | 25 |
| Completeness | Solved it or moved it as far as possible; anticipated the next question; clear next step with owner and time | 20 |
| Clarity | Answer first, plain language, numbered steps, right length | 15 |
| Tone and empathy | Fits the customer's state; respectful; no blame, no script, no false cheer | 10 |
| Process | Correct contact reason, priority, notes, links to article or bug; escalated correctly | 10 |
| Knowledge | Linked, fixed, flagged, or created the article | 5 |
| | **Total** | **100** |

**Critical failures** (the review scores zero, or is flagged for immediate follow-up, regardless of the rest): a privacy or security breach (data disclosed without verification), materially wrong information that could cost the customer money or data, a breach of law or policy, rudeness or discrimination, a false statement to the customer.

**Scoring:** for each criterion use met (full points), partly met (half), not met (zero), or not applicable (removed from the total). Avoid 1 to 10 scales, which reviewers apply inconsistently. Every score below "met" needs a written reason and what would have been better.

Example: Understanding 15, Accuracy 25, Completeness 10 (no time given for the next step), Clarity 15, Tone 10, Process 5 (wrong contact reason), Knowledge 5. Score = 85 of 100.

Keep the scorecard short (six to ten criteria) and describe each with examples of met and not met. A scorecard with thirty lines measures compliance with the scorecard.

## 12. Running QA reviews

- **Sample size:** a fixed number per person per week (commonly three to five conversations), plus targeted reviews. The same sampling for the AI agent, scaled to its volume.
- **Sampling:** mostly random, so results are representative; add targeted samples of low CSAT, reopened, long, escalated, and high-risk topics (refunds, cancellations, complaints), and report the two groups separately.
- **Who reviews:** the lead, a QA specialist, peers, or self-review. Peer and self-review build shared standards; someone other than the author should review at least part of the sample.
- **Review the whole conversation,** including internal notes and what was done in the account, not only the final message.
- **Separate agent quality from customer outcome.** A perfect reply to a customer who is angry about the price is still a perfect reply.
- **Feedback within days,** specific and private: the conversation, what worked, the one or two things to change, with a rewritten example. See section 18.
- **Aggregate:** the most-missed criterion across the team is a training or knowledge problem, not an individual one. A policy that keeps producing low-scored conversations is a policy problem.
- **Appeals:** the reviewed person can question a score; disagreements feed calibration.

## 13. Calibration

Calibration keeps reviewers scoring the same conversation the same way. Without it, QA scores measure the reviewer.

- **Frequency:** monthly is typical; more often when the scorecard or the team is new.
- **Method:** choose a few conversations (around five to start). Each reviewer scores them independently and blind, without seeing the others' scores. Then compare, discuss each difference, and agree the correct score and the reason.
- **Formats:** blind scoring then discussion (most rigorous), scoring together in the session (faster, good for teaching), and sessions that include agents (builds understanding and trust).
- **Measure the spread:** the difference between reviewers' total scores for the same conversation. Agree an acceptable variance (about five percentage points is a common aim) and track it over time.
- **Record decisions** as additions to the scorecard guide: "a missing time for the next step is partly met on Completeness". The guide grows with real examples.
- **Recalibrate** when the scorecard changes, when a new reviewer joins, and when the spread widens.

## 14. Staffing and forecasting

**Step 1: forecast volume.** Start from history by week and by hour, then adjust for what is known:

- Trend in customers or orders (use contact rate × forecast customers or orders).
- Seasonality: day of week, month end, holidays, your own peak season.
- Events: releases, price changes, marketing campaigns, billing runs, migrations. Ask marketing, sales, and product for their calendars; support is usually the last to know and the first to feel it.
- Reductions: fixes shipped, new self-service, AI agent coverage.

**Step 2: convert to workload.**

```text
Workload hours = forecast tickets × average handle time per ticket
```

**Step 3: convert to people,** allowing for shrinkage (paid time not available for tickets: holidays, sickness, breaks, meetings, training, QA, knowledge work) and a target occupancy.

```text
Productive hours per person = paid hours × (1 − shrinkage) × target occupancy
People needed = workload hours ÷ productive hours per person
```

**Worked example (asynchronous channels such as email):**

```text
Forecast:               1,200 tickets per week
Handle time:            12 minutes per ticket in total (all replies)
Workload:               1,200 × 12 = 14,400 minutes = 240 hours

Paid hours per person:  40 per week
Shrinkage:              30%  →  28 hours available
Target occupancy:       80%  →  22.4 productive hours

People needed:          240 ÷ 22.4 = 10.7  →  11 people
```

The inputs are illustrative. Measure your own handle time and shrinkage; small changes in either move the answer a lot.

**Live channels (phone, chat)** cannot be staffed by simple division, because contacts arrive at random and customers will not wait. To answer most contacts within seconds, capacity must exceed average workload, more so at low volumes. The standard tool is the Erlang C model (available in workforce calculators), which takes contacts per interval, handle time, and the service level target and returns the people needed per interval. Chat agents can handle more than one conversation at a time; set concurrency from measured quality, not hope.

**Sensitivity:** show the plan for the expected case and for a peak (for example +25% volume), and what would be dropped or delayed in the peak. Include the time to hire and train: someone approved today may be fully productive in two to three months.

**Options when capacity is short,** in rough order of preference: remove avoidable contacts at the source, improve self-service and saved replies, give the first line more authority and tools, adjust channel hours, add temporary or outsourced capacity for peaks, hire.

## 15. Scheduling and coverage

- **Match people to the arrival pattern** by hour and day. Most teams are overstaffed in quiet hours and short at the peak.
- **Publish the hours** for each channel and keep to them. Offering live chat that nobody answers is worse than not offering it.
- **Protect time** for knowledge work, QA, training, and project work in the schedule; otherwise it never happens.
- **Rotate** the unpopular work fairly: triage, phone, weekends, on-call.
- **On-call for P1** needs a written rota, a way to be reached, clear criteria for a page, and compensation for the time. Local working time and rest rules apply (to verify locally).
- **Follow-the-sun** coverage across time zones needs written handovers: what is open, what was promised, what to watch.
- **Outsourcing** can cover hours, languages, or peaks. It needs the same knowledge base, QA scorecard, and calibration as the internal team, access limits appropriate to the data, and a contract that pays for quality, not only volume.

## 16. Hiring

**What predicts success:** clear writing, careful reading, curiosity and persistence in solving problems, patience, good judgement about when to bend and when to hold, and the ability to learn the product. Experience in the industry matters less than these.

**A selection process that tests the job:**

1. **Written application question** ("explain something complicated you know well to a beginner in 150 words") instead of a cover letter.
2. **Work sample:** three real (anonymised) tickets to answer: a how-to with a hidden second question, a refusal, and an angry customer. Score with the QA scorecard, blind to the candidate's name.
3. **Structured interview:** the same questions for everyone, scored against written criteria. Ask for specific past behaviour: "Tell me about a time you had to say no to a customer. What did you write?"
4. **Troubleshooting exercise:** an unfamiliar problem with documentation available; watch how they search and reason, not whether they already know.

Agree selection criteria before reading applications and apply them equally to all candidates. Employment and anti-discrimination law applies to hiring; involve the HR function (see the `hr-partner` skill).

## 17. Onboarding

A structured first month, with graduated responsibility:

| Period | Focus |
|---|---|
| Days 1 to 3 | The customers and what they use the product for; use the product as a customer; tools and access; the tone guide |
| Week 1 | Read the top twenty articles and the top contact reasons; shadow live work; answer in a sandbox; study ten excellent conversations |
| Week 2 | Draft replies to real tickets with every reply reviewed before sending; first topic area only |
| Weeks 3 to 4 | Send replies in the first topic area with a high QA sample; add topics one at a time; daily short feedback |
| Months 2 to 3 | Full queue; QA sample reduced to normal; first knowledge contributions; first escalations handled alone |

Define "proficient" in advance (for example: full queue, QA score at team average, handle time within a stated range) and measure time to proficiency. New people are the best testers of the knowledge base: every question they had to ask a colleague is a missing or unfindable article. Have them fix or flag it.

The same staging applies to bringing an AI agent into the queue: drafts reviewed by a person first, then a narrow topic area with heavy sampling, then wider.

## 18. Coaching and feedback

- **Regular one-to-ones** (weekly or fortnightly), built around two or three real conversations, not around the dashboard.
- **Specific and behavioural:** quote the sentence; say what effect it had; show the alternative. "Here you wrote 'as stated in my previous email'. The customer will read that as blame. Try 'The setting is under Billing > Invoices; here is a screenshot'."
- **One or two things at a time.** A list of nine improvements changes nothing.
- **Start from what was done well,** with the same precision, so it is repeated.
- **Ask before telling:** "What would you change in this reply?" People usually see it.
- **Share excellent work** with the whole team as examples, with the reason it is excellent.
- **Distinguish skill from system.** If the person lacked knowledge, access, or authority, fix that. If several people make the same mistake, it is training or documentation.
- **Performance problems** that persist after clear feedback and support are handled through the HR process, with the facts documented.
- **Growth paths** keep good people: specialist in a product area, knowledge owner, QA reviewer, trainer, incident lead, team lead, or a move into product or customer success.

## 19. Wellbeing

Support work includes repeated exposure to frustration and sometimes abuse. Burnout shows up as cynicism, short replies, rising errors, and absence, and then as attrition, which is expensive.

- Keep workload and occupancy sustainable; do not run on permanent overtime.
- Vary the work: tickets, knowledge, QA, projects.
- Give people authority to solve problems. Being unable to help is more draining than volume.
- Have a clear policy on abusive customers, and back the people who apply it (see `replies-and-tone.md`).
- After a hard conversation, allow a short break and a debrief.
- Do not display individual rankings publicly.
- Watch the signals: QA tone scores falling, sick days rising, the same people always taking the hard queue.

## 20. Checklist

- [ ] Every reported metric has a written definition, a count, and a comparison period.
- [ ] Speed is shown with resolution and quality next to it; medians and 90th percentiles, not averages alone.
- [ ] Results are split by channel, priority, contact reason, and human or AI.
- [ ] Negative survey comments are read and sorted by cause (agent, policy, product, wait).
- [ ] Contact rate and top contact reasons are reported, not only volume.
- [ ] No individual is ranked or paid on a single metric.
- [ ] QA uses a short written scorecard with critical failures, random sampling, and prompt specific feedback.
- [ ] Reviewers are calibrated on a schedule and the spread is tracked.
- [ ] The staffing plan states volume, handle time, shrinkage, occupancy, and a peak scenario.
- [ ] Benchmarks quoted carry a source and date, or are marked as illustrative.
