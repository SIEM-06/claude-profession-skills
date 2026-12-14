# Feedback and retention

Read this when turning support contacts into product feedback, handling a complaint, deciding or communicating a refund or compensation, dealing with a cancellation, a payment dispute, or a public review, verifying a customer's identity, handling a request about personal data, or supporting a customer in a vulnerable situation.

## Contents

1. Support as the business's listening post
2. The contact reasons report
3. Making feedback land
4. Feature requests
5. Closing the loop
6. Complaints
7. A complaint procedure
8. Refunds and returns
9. Compensation and goodwill
10. Payment disputes and chargebacks
11. Cancellations
12. Retention offers and win-back
13. At-risk customers and handover to sales
14. Public reviews and social media
15. Identity verification
16. Personal data and privacy requests
17. Vulnerable customers
18. Checklist

## 1. Support as the business's listening post

Support hears from more customers, in more detail, than any other part of the business. Each contact is a customer saying, without being asked, where the product, the information, or the process failed them. Most businesses throw this away by reporting only "we handled 4,000 tickets".

The support manager's second job, equal to answering customers, is to make the business hear it:

- **Count** why customers contact you (contact reasons, see `triage-and-escalation.md`).
- **Cost** it (tickets, time, refunds, churn).
- **Explain** it in the customers' words.
- **Deliver** it to the person who can remove the cause.
- **Follow up** until it is fixed or consciously declined.

## 2. The contact reasons report

Monthly, for the general manager, product, and engineering. One or two pages.

```text
CONTACT REASONS: [month]

Summary: 4,120 contacts from 15,300 active customers (27 per 100; last month 24).
The rise comes almost entirely from reasons 1 and 3.

#  Reason                         Contacts  Share  Trend   Cost*   Avoidable?
1  Invoice shows wrong tax        610       15%    new     2,440   Yes: defect
2  How to add a team member       480       12%    flat    1,200   Yes: unclear screen
3  Where is my order              455       11%    +40%    1,140   Yes: carrier delays, no tracking email
4  Refund request                 390        9%    flat    1,560   Partly
5  Cannot log in                  350        8%    −10%      875   Partly
...
* handle time × cost per hour, plus refunds or credits where recorded

For each of the top three:
  What customers experience:   two sentences.
  In their words:              two short verbatim quotes (anonymised).
  Evidence:                    links to five representative tickets and the bug report.
  What would remove it:        the specific change proposed.
  Size of the prize:           contacts and cost removed per month if fixed.
  Status:                      owner, decision, date.

Also noted: new and rising reasons; reasons that fell after a fix (with the before and after);
feature requests (top five by number of customers asking).
```

Check the arithmetic and the definitions every time. If the tagging changed, say so. Mark estimates as estimates.

## 3. Making feedback land

Feedback is ignored when it arrives as anecdote, as a flood, or as a demand. It lands when it is:

- **Quantified:** "610 contacts this month, 15% of volume", not "lots of customers are complaining".
- **Framed as a problem, not a solution:** "customers cannot find where to add a seat before inviting someone" lets the designer solve it. "Add a big button on the dashboard" starts an argument.
- **Illustrated:** a short quote or recording makes the number real.
- **Prioritised:** bring the top three, not forty. Rank by number of customers, severity for each, revenue affected, and trend.
- **Costed in the receiver's terms:** support hours, refunds, churned accounts, lost sales, review scores.
- **Routed correctly:** defects through the bug route, design and policy problems through the agreed product channel, pricing and billing friction to finance, misleading promises to marketing and sales. In a team of agents, use the routes in `team-protocol.md`.
- **Regular:** a standing slot in the product meeting works better than occasional alarms.
- **Honest about bias:** support hears from customers who contact you. Silent customers, and customers who left, are not in the data. Say so.

Do not promise customers a feature or a date to make a conversation easier. Do tell them truthfully that the feedback has been recorded and where it goes.

## 4. Feature requests

- **Acknowledge and thank,** without promising: "That is not possible today. I have recorded your request with the details of what you are trying to do, and it goes to our product team. I cannot promise if or when it will be built."
- **Ask what they are trying to achieve.** The request ("export to PDF") often hides a need ("send it to my accountant") that already has a solution or a workaround.
- **Record one entry per request,** with the customer, their segment, the need in their words, and how much it matters to them (nice to have, important, blocking). Add later requesters to the same entry.
- **Offer the workaround** if one exists.
- **Report by number of customers and by segment or revenue,** not by number of mentions; one loud customer is still one customer.
- **When it ships, tell everyone who asked.** This is the cheapest goodwill a business can create.
- **When the answer is no,** say so if asked. A clear no is kinder than permanent "under consideration".

## 5. Closing the loop

| Loop | Who is told | When |
|---|---|---|
| Inner | The individual customer: bug fixed, feature shipped, policy changed, complaint outcome | As soon as it is true |
| Outer | The business: what was fixed because of support data, and the effect on contacts | Monthly report |
| Team | The agents: which of their flags and reports led to a change | Team meeting |

Keep a simple list of "fixed because customers told us", with contact counts before and after. It proves the value of the feedback process and of the support function.

## 6. Complaints

A complaint is an expression of dissatisfaction that expects a response or a remedy. A customer who complains is giving the business a chance to keep them; most dissatisfied customers do not complain, they leave and tell others.

**What complainants want,** roughly in this order: to be heard and taken seriously, the problem fixed, an explanation, an apology, fair treatment, assurance it will not happen to others, and sometimes compensation.

**Handling a complaint**

1. **Recognise it.** Not every complaint uses the word. "This is the third time I have asked" is one.
2. **Acknowledge quickly,** in person (not only automatically), saying who is handling it and when they will hear.
3. **Listen and get the whole story once.** Restate it to confirm. Read the full history before replying.
4. **Investigate the facts** on your side: what was promised, what was delivered, what was said. Do not assume either side is wrong.
5. **Decide the remedy:** put it right, explain, apologise where the business was at fault, and consider goodwill (section 9). Check what the customer is entitled to under policy and law before offering less.
6. **Reply with the outcome first,** then the explanation. If the answer is no, say why and what the customer can do next.
7. **Do what was promised,** and confirm when it is done.
8. **Record** the complaint, its cause, and its outcome.
9. **Fix the cause** or report it to whoever can.

For tone, apology, and wording when the customer is angry, use `replies-and-tone.md`.

**Do not:** argue about whether it is "really" a complaint, defend before investigating, use legal language to intimidate, ask the customer to repeat everything, or close it without an outcome.

## 7. A complaint procedure

A written procedure makes handling consistent and fair. Regulated sectors (financial services, energy, telecoms, healthcare, and others) often have mandatory procedures, deadlines, and external ombudsman or dispute schemes; those rules take priority and must be checked locally.

```text
COMPLAINT PROCEDURE (outline)

What counts:      Any expression of dissatisfaction, by any channel, about our product, service,
                  staff, or policy.
How to complain:  [channels]. No special form required.
Stage 1:          Handled by the person who receives it. Acknowledge within [1 working day].
                  Resolve or reply with an outcome within [5 working days].
Stage 2:          If the customer is not satisfied: review by [support lead or someone not
                  previously involved]. Final response within [10 to 15 working days], stating
                  the decision, the reasons, and any further options.
External:         [Ombudsman, dispute resolution body, consumer authority], where applicable.
Authority:        What each level may offer (refund, credit, goodwill) without approval.
Records:          Date, customer, summary, category, root cause, outcome, time taken.
Review:           Monthly: numbers, causes, time to resolve, upheld or not, actions.
```

The time limits above are placeholders; set them from law, sector rules, and capacity.

**Complaints log:** review it monthly for patterns. Three complaints about the same thing are a finding, not three incidents. Report complaint numbers, upheld rate, and root causes to the general manager.

## 8. Refunds and returns

**First, know the rules.** Two layers apply:

- **The law.** Consumer rights on faulty goods, services not as described, distance and online purchases, cooling-off or withdrawal periods, digital content, automatic renewals, and time limits for paying refunds differ by country, product type, and whether the customer is a consumer or a business. Examples to verify, not to rely on: the European Union gives consumers a 14-day right of withdrawal for most distance purchases, with exceptions; the United Kingdom has similar cancellation rights and statutory rights for faulty goods; in the United States rules vary by state and by product; Turkey's consumer law (Law No. 6502 and the distance contracts regulation) also provides a 14-day withdrawal right for distance sales, with exceptions. Statutory rights cannot be removed by a company policy.
- **The policy.** What the business offers beyond the law: return window, condition, who pays shipping, refund method, exceptions.

The policy must be written, easy to find before purchase, and consistent with the law. If it is not written, ask the owner to decide it before answering cases one by one.

**Deciding a refund request**

```text
1. Is the customer legally entitled?            Yes → refund, without making them argue.
2. Does our policy cover it?                    Yes → refund, promptly.
3. Outside policy: were we at fault?            Yes → put it right (refund, replace, repair, credit).
   (defect, wrong description, our error, failed promise)
4. Not our fault and outside policy:            Is there a reason for an exception?
                                                (first request, long-standing customer, small amount,
                                                genuine mistake, hardship)
                                                Within my authority → decide. Beyond → escalate
                                                with a recommendation.
5. No:                                          Decline clearly and kindly; offer what is possible.
```

**Authority matrix (example to adapt)**

| Who | May approve |
|---|---|
| Any agent, including an AI agent acting on a standing rule | Refunds that the law or the written policy clearly grants, up to [amount] |
| Senior agent | Exceptions up to [amount]; goodwill credits up to [amount] |
| Support lead | Exceptions up to [higher amount]; refunds outside the window with a reason |
| Owner or finance | Anything above; refunds with tax or accounting implications; anything involving a legal claim |

**Doing it well**

- **Make it easy.** Do not require a phone call, a reason essay, or repeated requests for something the customer is entitled to.
- **Say yes quickly and plainly:** amount, method, when it will arrive ("5 to 10 business days depending on your bank" if that is true), and what, if anything, they must do.
- **Refund to the original payment method** unless the customer agrees otherwise and the law allows it. Offer credit as a choice, not a substitute for a refund they are owed.
- **Partial refunds** need the calculation shown.
- **Returns:** clear instructions, label, deadline, condition expected, and when the refund is released (on dispatch or on receipt).
- **Record every refund** with reason and amount, and tell finance in the agreed way; refunds affect revenue, tax, and sometimes commissions.
- **Watch for abuse,** by data and not by suspicion: repeated refund claims, the same address across accounts. Apply rules consistently, and have the owner decide before refusing service.
- **Use the reason data.** A refund reason that repeats is a product, description, or expectation problem.

**Declining a refund:** state the decision, the reason in one or two sentences, and what you can do instead. Do not hide behind "policy" without saying what the policy is and why it exists. Tell the customer about any further route (review, external scheme) where one applies.

## 9. Compensation and goodwill

Compensation makes up for loss or inconvenience caused by the business, beyond putting the original problem right.

- **Fix first, then compensate.** A voucher does not replace a solution.
- **Proportionate:** to the impact on the customer, not to how loudly they complained. Customers who did not complain but were equally affected should be treated the same; for incidents, compensate everyone affected.
- **Fitting:** a credit or extension for service downtime; shipping refunded for a late delivery; a replacement sent express. Offer money where money was lost.
- **Consistent:** keep a simple guide so that similar cases get similar outcomes.

```text
GOODWILL GUIDE (example to adapt)
Minor inconvenience, our fault (late reply, small error)        Apology, fix; nothing further or a small gesture
Significant inconvenience (repeated failure, missed promise)    Fix + credit or partial refund of [range]
Service unavailable for [period]                                Pro-rata credit, applied to all affected
Financial loss caused by our error                              Refer to owner; do not admit liability or
                                                                negotiate; may involve insurance or legal
```

- **Do not use compensation to end a conversation.** It trains customers to demand it and treats the calm customer worse than the aggressive one.
- **Do not admit legal liability or discuss damages claims.** Apologise for what happened, state the facts, and pass claims for consequential loss, injury, or legal demands to the owner.
- **Explain the gesture:** "Because this took three attempts to fix, I have added one month to your subscription at no charge."
- **Service level agreements** with contractual credits are applied as the contract says; involve finance.

## 10. Payment disputes and chargebacks

A chargeback is a customer disputing a card payment through their bank. It costs fees, and high rates can threaten the ability to take card payments.

- **Prevent:** clear billing descriptor that customers recognise, receipts, reminders before renewals and after trials, easy cancellation and refunds, fast replies to billing questions. Many disputes are customers who could not reach support or did not recognise the charge.
- **When one arrives:** do not also refund (the customer could be paid twice). Check whether the charge was correct. If the customer was right, accept it. If not, respond within the scheme's deadline with evidence: order, delivery or usage proof, communication, policy accepted at purchase.
- **Contact the customer** only to help, never to pressure. Often a short message resolves the misunderstanding.
- **Suspected fraud** (stolen card, account takeover) goes to the designated person immediately.
- **Track** dispute rate and reasons; report to finance.

Deadlines, evidence rules, and thresholds are set by card schemes and payment providers and change; check the provider's current rules.

## 11. Cancellations

**Principle: cancelling must be as easy as signing up.** Obstruction (hidden options, forced phone calls, repeated offers, guilt) keeps a few customers a little longer, and produces chargebacks, complaints, bad reviews, and in a growing number of countries legal trouble. Rules on automatic renewals and easy cancellation exist in several jurisdictions and are changing (to verify locally).

**Handling a cancellation request**

1. **Confirm identity** and exactly what they want cancelled, and from when.
2. **Do it, or tell them the one step to do it.** Do not make it conditional on an explanation.
3. **Ask why once,** as an optional question: "Would you mind telling me what led to this? It helps us improve." Accept any answer, including none.
4. **Offer an alternative once, only if it fits the reason given** (section 12). If they decline, stop.
5. **Confirm in writing:** what is cancelled, the end date, any final charge or refund, what happens to their data and how to export it, and how to come back.
6. **Thank them** without guilt.
7. **Record the reason** using a fixed list, plus their own words.

**Example**

```text
Hi Tom,

I have cancelled your subscription as you asked. You will not be charged again.

- Your plan stays active until 30 June, the end of the period you have paid for.
- Your data is kept for 90 days after that. You can export it at any time under
  Settings > Export.
- If you want to come back, logging in and choosing a plan restores everything.

If you are willing to share what led to the decision, I would like to pass it on to the team.
Either way, thank you for being a customer.

Jon
```

**Cancellation reasons (example list):** too expensive, not using it enough, missing a feature, too difficult to use, technical problems, poor support experience, switched to another provider (which one), business closed or project ended, temporary need finished, other.

Report monthly: cancellations by reason, by customer age and segment, and what share had a support contact in the weeks before. See the finance manager's references for churn and retention calculations.

## 12. Retention offers and win-back

Match the offer to the reason; never offer the same discount to everyone.

| Reason | Appropriate response |
|---|---|
| Too expensive | A lower plan that fits their usage; annual billing if it helps; a discount only within approved rules |
| Not using it | Pause instead of cancel; help with setup if they want it; otherwise let them go |
| Missing feature | Workaround if real; honest roadmap status; record the request |
| Too difficult | An offer of a short guided session or the right guide |
| Technical problems | Fix them; escalate; goodwill for the trouble |
| Poor support experience | A real apology and a named person to resolve it |
| Switched provider | Ask what decided it; thank them; record it |
| Business closed, need ended | Nothing to offer. Make it easy and kind |

Rules:

- **One offer, once.** Accept "no" the first time.
- **Offers only within authority** given by the owner and finance; discounts have a cost and set expectations.
- **Do not penalise loyalty:** if cancelling is the only way to get a fair price, customers learn to threaten cancellation.
- **Involuntary churn** (failed payments) is often the largest and most fixable part: clear notices before the card expires, a retry schedule, an easy way to update payment details, and a grace period. Coordinate with finance.
- **Win-back:** contact former customers only where consent and marketing rules allow, with something that addresses why they left (the feature shipped, the problem fixed). Coordinate with marketing.

## 13. At-risk customers and handover to sales

Support sees the early signs of a customer about to leave, or ready to buy more.

**Risk signals:** repeated contacts about the same unresolved issue, a low survey rating, a formal complaint, a sudden drop in use, questions about exporting data or contract end dates, a new decision maker, payment failures, mention of a competitor.

**Growth signals:** hitting plan limits, asking about features on a higher plan, adding users or locations, asking about integrations, praise.

For either, pass a short note to the account owner or sales manager through the agreed route:

```text
ACCOUNT SIGNAL
Customer:   [name, plan, value if known]
Signal:     [risk / opportunity] and what was observed, with ticket links.
Context:    What they are trying to do; current open issues.
Suggested:  What might help (a call, a fix, a plan review).
Told the customer: [nothing / that a colleague will be in touch]
```

Support does not sell under cover of helping. If an upgrade solves the customer's stated problem, say so plainly with the cost; otherwise hand over.

**Receiving new customers from sales:** ask for what was promised, the goals the customer stated, key contacts, and any special terms, so that support does not contradict the sale or ask the customer to repeat it.

## 14. Public reviews and social media

Replies in public are read by future customers. The audience is everyone who will read the page, as much as the person who wrote.

**Replying to a negative review**

1. **Respond promptly,** calmly, as a named person.
2. **Thank and acknowledge** the specific experience.
3. **Apologise** where the business was at fault; do not argue facts in public.
4. **Say what you have done or will do,** briefly.
5. **Move the detail to a private channel** with a direct contact route. Never post personal, order, or account details in public, including to "prove" your side.
6. **Follow through.** If it is resolved, the customer may update the review on their own; do not ask in a way that pressures.

```text
Hello Priya, thank you for telling us, and I am sorry your order arrived late and that it took
two messages to get an answer. That is not the service we want to give. I have looked into
what happened with the delivery and sent you an email with the details and a refund of the
shipping cost. If anything is still not right, reply to that email and it comes straight to me.
Jon, Customer Support
```

**Replying to a positive review:** thank them specifically, in one or two sentences, without turning it into an advertisement.

**Rules**

- **Never write or commission fake reviews,** never review your own business, never offer undisclosed incentives for reviews or incentives conditional on a positive rating, and never suppress negative reviews by threats or selective invitation. Many countries prohibit these practices and review platforms ban them (to verify locally).
- **Asking for reviews is fine** if every customer is asked the same way, whatever their experience.
- **Unfair or false reviews:** reply factually and briefly, without attacking the writer; use the platform's reporting process for reviews that break its rules. Legal action is the owner's decision.
- **Social media:** acknowledge in public quickly, resolve in private, confirm in public that it is being handled. Do not delete critical comments unless they are abusive or expose personal data, and follow a written moderation policy.
- **A complaint going viral, a journalist, or an influencer** is escalated to the owner and marketing immediately; reply with care, not speed alone.
- **Coordinate** with the social media manager on who answers what, and in what voice.

## 15. Identity verification

Before disclosing account information or changing anything, be sure the person is entitled to it. Account takeover through support (social engineering) is a common attack: the caller sounds rushed, sympathetic, or senior, and asks for an email change or a password reset.

**Match the check to the risk**

| Request | Risk | Typical verification |
|---|---|---|
| General how-to, public information | None | None |
| Order status, non-sensitive account facts | Low | Contact from the registered email or logged-in session; or order number plus one detail |
| Viewing personal or billing details; address change | Medium | Logged-in session or registered channel, plus a second factor or details only the owner would know |
| Changing login email, resetting two-factor, changing payout or bank details, closing an account, exporting all data | High | Strong verification by a defined procedure; confirmation to the existing contact details; a waiting period where appropriate; second person approval |

**Rules**

- **Follow the written procedure every time,** including for people who are friendly, upset, important, or in a hurry. Urgency and pressure are warning signs.
- **Use the registered channel.** Reply to the address on the account, not to a new one supplied in the request.
- **Never ask for or accept** full passwords, full card numbers, or security codes. If a customer sends them, do not repeat them, remove them from the ticket where the tool allows, and advise changing the password.
- **Do not confirm or leak** by accident: "there is no account under that email" tells an attacker something. Use neutral wording: "If an account exists for that address, we have sent instructions to it."
- **Third parties** (a spouse, a colleague, an assistant, a lawyer) get nothing without the account holder's authorisation or a documented legal basis. Deaths, powers of attorney, and court orders follow a set procedure and go to a human lead.
- **Notify the account holder** of sensitive changes through the previous contact details.
- **If verification fails,** explain kindly what is needed and offer the alternative route; do not hint at the correct answers.
- **Suspected takeover or fraud:** stop, secure the account by the defined procedure, and escalate immediately.

**Wording**

```text
"Before I make changes to the account, I need to confirm I am speaking with the account holder.
It protects your account. I have sent a confirmation link to the email address registered on
the account; once you click it, I can go ahead."
```

## 16. Personal data and privacy requests

Support handles personal data all day. Data protection law (for example the GDPR in the EU and UK, the CCPA and other state laws in the US, the KVKK in Turkey) sets obligations and deadlines that differ by country; the points below are practice, not legal advice, and the specifics must be verified locally.

**Everyday handling**

- **Collect the minimum** needed to solve the case. Do not ask for identity documents unless the procedure requires it.
- **Keep it inside the approved tools.** No customer data in personal email, chat apps, or documents.
- **Screenshots and logs** attached to tickets and bug reports: remove or mask personal data not needed.
- **Sensitive data** sent by customers unasked (health details, identity numbers, card numbers): do not repeat it; redact where possible.
- **Only look at what the case requires.** Browsing accounts out of curiosity is a breach.
- **Retention:** tickets and recordings are kept for the period the business has set, not forever.
- **AI tools:** use only approved tools for customer data, and know what data they receive and keep.

**Recognise a formal request** even when it does not use legal words: "send me everything you have on me" (access), "delete my data" (erasure), "this is wrong, correct it" (rectification), "stop emailing me" (objection or unsubscribe), "send my data to another provider" (portability).

```text
PRIVACY REQUEST: what support does
1. Recognise it and log the date received (legal deadlines usually run from this date).
2. Acknowledge: confirm receipt and say what happens next and by when.
3. Verify identity proportionately (section 15), without demanding excessive documents.
4. Pass it to the designated privacy owner the same day, through the defined route.
5. Do not delete, export, or refuse on your own unless the procedure authorises it.
6. Keep the customer informed; send the outcome when the owner provides it.
```

Marketing unsubscribe requests should be actioned promptly and passed to marketing; do not make the customer use a different channel.

**Suspected data breach** (data sent to the wrong person, an account accessed by someone else, a lost device, a system exposure): report it to the designated person immediately, with what happened and when. Do not investigate alone, do not tell the customer it is nothing, and do not delay; notification deadlines can be very short.

## 17. Vulnerable customers

Anyone can be in a vulnerable situation: bereavement, serious illness, disability, mental health difficulty, financial hardship, a recent crisis, limited language or digital skills, age. The situation may be temporary and is rarely announced. Regulated sectors often have specific duties (to verify locally).

**Notice the signs:** mention of a death, illness, job loss, or debt; confusion or repeated questions; asking for things to be explained again; distress; a third party writing on someone's behalf.

**Respond**

- **Slow down.** Short, clear sentences. One thing at a time. Confirm understanding without talking down.
- **Offer the channel and pace that suit them:** a call instead of email, written confirmation after a call, more time to respond.
- **Remove burdens:** do the steps for them where you can; do not make them repeat a painful story; add a note to the account (with their agreement where required) so the next person knows.
- **Flexibility within authority:** payment arrangements, pausing, waiving a fee, extending a deadline. Beyond your authority, escalate with a recommendation, quickly.
- **Bereavement:** condolences in one plain sentence, then make it simple. A single named contact, the minimum documents the procedure requires, no marketing to the deceased's details, no sales offers.
- **Financial hardship:** no judgement, no pressure. Explain options clearly; mention independent free advice services where they exist locally.
- **Do not diagnose, label, or assume.** Respond to what the person needs, not to a category.
- **Record sensitive information carefully;** health and similar data have stronger legal protection.

**Risk of harm:** if a customer expresses thoughts of suicide or self-harm, or appears to be in danger, respond with care, take it seriously, encourage them to contact local emergency services or a crisis line, and hand over to a human lead immediately following the business's procedure. Do not ignore it and do not continue with the routine script.

## 18. Checklist

- [ ] Every contact carries a reason; the monthly report shows counts, cost, quotes, and a proposed fix for the top causes.
- [ ] Feedback is routed to the person who can act, and its status is tracked.
- [ ] Customers who reported a bug or asked for a feature are told when it changes.
- [ ] Complaints are acknowledged quickly, investigated, answered with an outcome, recorded, and reviewed for patterns.
- [ ] Refunds follow law first, then policy, then judgement within written authority; legal points are marked to verify locally.
- [ ] Compensation is proportionate, consistent, and never an admission of legal liability.
- [ ] Cancellation is done on request, confirmed in writing, with one fitting alternative offered at most.
- [ ] Public replies are calm, specific, free of personal data, and move detail to a private channel.
- [ ] Identity is verified in proportion to risk before any disclosure or change.
- [ ] Privacy requests and suspected breaches go to the designated owner the same day.
- [ ] Vulnerable customers get more time, fewer burdens, and a human where needed.
