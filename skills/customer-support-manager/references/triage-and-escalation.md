# Triage and escalation

Read this when deciding what gets answered first, setting response targets, organising queues and tiers, handing a case to someone else, writing a bug report, or communicating during an incident or outage.

## Contents

1. What triage is for
2. Intake: what every ticket needs
3. Categories and tags
4. Priority: impact and urgency
5. Response and update targets (SLAs)
6. Queues, ownership, and routing
7. Tiers and swarming
8. When and how to escalate
9. The escalation note
10. Bug reports for engineering
11. Following up on escalated cases
12. Incidents and outages
13. Incident communication templates
14. After the incident
15. Backlog recovery
16. Checklist

## 1. What triage is for

Triage answers four questions for every incoming contact, within minutes, before anyone tries to solve it:

1. **What is it?** (category and contact reason)
2. **How bad and how urgent is it?** (priority)
3. **Who should handle it?** (queue or person)
4. **Is it part of something bigger?** (known issue, incident, duplicate)

Without triage the queue is worked first-in-first-out, or loudest-first. Both are wrong: a customer who cannot take payments waits behind forty "how do I change my avatar" questions, and the politest customers are served last.

Triage is a short, separate step. The person triaging does not solve; they sort, tag, set priority, merge duplicates, send the one-touch answers that take under two minutes, and move on. In a small team this is a rotating role for the first part of each shift. For an AI agent it is the first pass over every new message.

## 2. Intake: what every ticket needs

A ticket that arrives complete is solved in one reply. Design the intake (contact form, chat pre-questions, phone script) to collect the minimum that makes that possible, and nothing more. Every extra field costs contacts that are abandoned.

| Always | When relevant |
|---|---|
| Who they are (account email or ID) | Order, invoice, or transaction number |
| What they were trying to do | Device, operating system, browser, app version |
| What happened instead | Exact error text or a screenshot |
| When it happened | Steps already tried |
| How it affects them (blocked, slowed, curious) | Deadline they are working against |

Rules:

- **Look it up before asking.** If the account shows the plan, the last order, or the device, do not ask the customer for it.
- **Ask everything once.** If information is missing, ask for all of it in one message, numbered, with the reason, and tell them how to find each item.
- **Merge duplicates.** The same customer writing by email, chat, and social about one problem is one case. Merge, and reply once on the channel they prefer.
- **Acknowledge honestly.** An automatic acknowledgement should state the real expected reply time for that priority and link to the status page and the most useful help articles. It is not a first response and must not be counted as one.

## 3. Categories and tags

Tag every contact with one **contact reason** from a fixed list. This is the single most valuable data the support function produces (see `feedback-and-retention.md`).

A workable scheme has two levels and stays under about forty reasons in total:

```text
Area                 Reason (examples)
Account and login    Cannot log in / Password reset / Change email / Two-factor / Close account
Billing              Charge not recognised / Refund request / Invoice needed / Failed payment / Plan change
Orders and delivery  Where is my order / Damaged / Wrong item / Return / Change address
Product: how-to      How do I [feature] (one reason per major feature)
Product: defect      Bug in [feature] / Performance / Data wrong / Integration failing
Feature request      Missing feature / Improvement
Pre-sales            Pricing question / Suitability / Trial
Complaint            About service / About product / About policy
Other                Spam / Wrong company / Partnership
```

Rules for a tag list that stays useful:

- **Reasons describe why the customer contacted you,** in their terms, not what the agent did ("sent macro 14") and not the team that will fix it.
- **One primary reason per ticket.** Secondary tags are allowed for product area, defect ID, and incident ID.
- **"Other" under about 5% of volume.** If it grows, read a sample and add or reword reasons.
- **Review the list every quarter.** Merge reasons nobody uses, split any reason holding more than about 15% of volume.
- **Write a one-line definition and one example for each reason.** Two people tagging the same ticket should choose the same tag; check this in QA calibration.

## 4. Priority: impact and urgency

Priority is set from two questions, not from tone, customer size alone, or how many times they have written.

**Impact:** how much damage, and to how many?

| Impact | Meaning |
|---|---|
| High | The customer cannot use the core of the product or service; money, data, safety, or legal exposure is involved; or many customers are affected |
| Medium | An important function is broken or degraded but there is a workaround; or one customer's work is significantly slowed |
| Low | Minor fault, cosmetic issue, question, or request; work continues normally |

**Urgency:** how fast does the damage grow?

| Urgency | Meaning |
|---|---|
| High | Happening now and getting worse, or a hard deadline within hours (an event, payroll, a shipment, a filing date) |
| Medium | Needs resolving within days; a deadline exists but is not immediate |
| Low | No deadline; can wait without harm |

**Priority matrix**

| | Urgency high | Urgency medium | Urgency low |
|---|---|---|---|
| **Impact high** | P1 Critical | P2 High | P3 Normal |
| **Impact medium** | P2 High | P3 Normal | P4 Low |
| **Impact low** | P3 Normal | P4 Low | P4 Low |

**Examples**

| Situation | Priority | Why |
|---|---|---|
| Nobody can log in | P1 | High impact, many customers, growing |
| A shop's checkout fails on the day of its sale | P1 | Money lost every minute, deadline now |
| Customer charged twice | P2 | Money involved, one customer, not growing |
| Report exports with wrong totals, workaround exists | P2 or P3 | Data accuracy; depends on deadline |
| Order arrived damaged | P3 | One customer, standard process |
| How do I add a team member? | P4 | Question, no deadline, though it should still be a one-touch answer |
| Feature request | P4 | No harm in waiting; acknowledge and record |

**Always raise priority for:** security or privacy concerns, suspected fraud or account takeover, safety, a vulnerable customer, a legal or regulator contact, a customer who was promised a callback that did not happen, and any ticket that has already breached its target.

**Never set priority by:** how angry the message is, capital letters, or threats to leave a review. Anger changes the tone of the reply and may justify a faster human answer, but priority by volume teaches every customer to shout. If commercial tiers exist (for example a paid plan with faster support), apply them as a separate, explicit rule on top of the matrix, not as an informal habit.

The customer can describe impact; the business sets priority. If the form lets customers choose "urgent", treat that as input and confirm it at triage.

## 5. Response and update targets (SLAs)

A service level target is a promise about time. Set three clocks for each priority, not one:

- **First response:** time until a human (or an AI agent giving a real answer) replies with substance.
- **Next update:** the longest a customer waits for news while the case is open, even if the news is "still working on it, next update at 15:00".
- **Resolution target:** the time by which most cases of that priority should be solved. A target, not a guarantee, because some fixes depend on others.

**Illustrative starting point.** These are placeholders to adapt, not industry standards. Set real targets from your own data and capacity.

| Priority | First response | Next update | Resolution target | Coverage |
|---|---|---|---|---|
| P1 Critical | 15 to 30 minutes | Every 30 to 60 minutes | Hours | Whenever the business has someone on call |
| P2 High | 1 to 2 business hours | Daily, or as promised | 1 to 2 business days | Business hours |
| P3 Normal | 4 to 8 business hours | Every 2 to 3 business days | 3 to 5 business days | Business hours |
| P4 Low | 1 to 2 business days | When there is news | 5 to 10 business days | Business hours |

How to set targets you can keep:

1. **Measure what you do now.** Take the last 8 to 12 weeks, by priority: the median and the 90th percentile of first response and resolution time.
2. **Set the target near what you already achieve about 80 to 90% of the time,** then improve. A target missed half the time is a decoration.
3. **Define the clock.** Business hours or calendar hours, which time zone, and whether the clock pauses while waiting for the customer. Write this down; most SLA arguments are about the clock, not the work.
4. **Report attainment as a percentage** (tickets meeting target divided by tickets with a target), by priority, and look at the breaches individually. See `metrics-and-quality.md`.
5. **Publish only what you can meet.** Internal targets can be tighter than public promises. A contractual SLA with credits or penalties is a legal commitment: it needs the owner's approval and legal review.
6. **Channel expectations differ.** Live chat and phone are answered in seconds to minutes or should not be offered at those hours; email in hours; social replies are public, so acknowledge quickly and move the detail to a private channel.

**The update clock matters most to customers.** People tolerate a long fix far better than silence. If you promised news by Thursday and there is none, write on Thursday and say so.

## 6. Queues, ownership, and routing

- **Every ticket has exactly one owner at every moment:** a named person or agent, not "the team". When ownership moves, the previous owner says so in the ticket and the new owner accepts it.
- **Work the queue in priority order, then by time to breach,** not newest first and not easiest first. Cherry-picking easy tickets raises individual counts and leaves the hard ones to rot.
- **Routing rules** send tickets to the right place automatically where possible: by contact reason (billing, technical), language, customer segment, or product. Keep rules few and review misroutes weekly.
- **Views that matter:** unassigned, about to breach, breached, waiting on us, waiting on customer longer than N days, escalated and waiting on another team, reopened.
- **Statuses** should be few and unambiguous: New, Open (we owe the next action), Pending (the customer owes the next action), On hold (a third party or another team owes it), Solved, Closed.
- **Pending is not a parking place.** A ticket waiting on the customer gets one friendly reminder after a set number of days, then a clear closing message that says the case can be reopened by replying. A ticket waiting on another team still belongs to support, and the customer still gets updates.
- **Reopens return to the same owner** where possible, with priority raised one level if the fix did not work.

## 7. Tiers and swarming

Two common ways to organise who handles what.

**Tiered support**

| Tier | Handles | Typical resolution |
|---|---|---|
| Tier 0 | Self-service: help center, in-product guidance, AI agent | Customer solves it without a person |
| Tier 1 | First contact: how-to, account, billing, known issues, standard requests | Solves most contacts in one or two replies |
| Tier 2 | Complex or technical cases needing investigation, configuration, or data access | Solves or produces a reproducible bug report |
| Tier 3 | Engineering, product, or specialists (finance, legal, security) | Fixes defects, makes decisions |

Tiers are simple to run and train, but every handoff adds waiting and asks the customer to wait for a stranger. Keep the first tier able to solve as much as possible: give access, authority, and knowledge before adding tiers.

**Swarming** (collaboration instead of handoff): the first person keeps the case and pulls in whoever has the knowledge, through a shared channel, to solve it together. The customer deals with one person; the knowledge is captured in an article afterwards. It suits small teams and complex products. It needs a culture where asking for help is normal and helping is counted as work.

Whichever is used: **the customer never repeats themselves,** and the knowledge used to solve an escalated case flows back to the first line so the next one is solved there.

## 8. When and how to escalate

Escalate when one of these is true, not when the case is merely unpleasant:

| Trigger | Escalate to |
|---|---|
| Needs access, permissions, or skills you do not have | Tier 2 or the relevant specialist |
| Reproducible product defect | Engineering, through the agreed bug route |
| Decision beyond your authority (refund above the limit, exception to policy, contract change) | Support lead, finance, or the owner |
| Security, privacy, fraud, or account takeover | Security or the designated person, immediately |
| Legal threat, regulator, press, formal complaint | The owner or legal, immediately |
| Safety risk or a vulnerable customer at risk | A human lead, immediately |
| Target about to be breached and you are stuck | Support lead |
| Third contact about the same unresolved issue | Support lead, with the history |
| Several customers reporting the same thing in a short time | Incident process (section 12) |

Before escalating, do the work that is yours: reproduce it, check known issues and the knowledge base, collect the evidence, and try the documented fixes. An escalation that could have been solved with a search wastes two people's time. After roughly 15 to 20 minutes stuck on something others probably know, ask; that is not failure, it is the faster route.

**Tell the customer what is happening:** that the case is going to a specialist, why, what the specialist will do, when they will hear next, and that they will not have to explain it again. Then stay the owner of the communication unless ownership is explicitly transferred.

**Functional and hierarchical escalation are different.** Functional: to someone with other skills or access. Hierarchical: to someone with more authority, because of risk, a decision, or a customer asking for a manager. When a customer asks for a manager, do not resist and do not take it personally: summarise the case, say what you have already offered, and pass it on with the full context. The manager should not offer more than the agent was allowed to unless the facts are different, or the lesson customers learn is that demanding a manager pays.

## 9. The escalation note

The receiver should be able to act without opening the conversation or asking a question.

```text
ESCALATION
Customer:        [name, account ID, plan or segment]
Priority:        [P1 to P4] and why
Summary:         One sentence: what is wrong, from the customer's point of view.
Impact:          What they cannot do, since when, deadline if any, how many users affected.
What happened:   Short timeline with dates and times (and time zone).
Evidence:        Error text, screenshots, IDs, links to logs or the order.
Already tried:   What was done and what resulted (so it is not repeated).
What I need:     The specific action or decision requested from you.
Customer told:   What we have promised and the time of the next update.
Owner of comms:  Who is updating the customer.
```

**Weak:** "Customer says invoices are broken, please look. Urgent!!"

**Strong:** "Account 48213 (Business plan). Since 12 May about 09:00 UTC, PDF invoices show tax as 0 for invoices created after the plan change on 11 May; CSV export is correct. Affects all 14 invoices since then. Customer must send invoices to their accountant by Friday. Reproduced on our test account by changing plan mid-cycle. Tried regenerating the PDFs: same result. Need: confirmation of the defect and whether corrected PDFs can be regenerated. Customer has been told a specialist is investigating and will hear from me by Wednesday 16:00 UTC."

## 10. Bug reports for engineering

A bug report is written for someone who has never seen the conversation and has ten other things to do. Its job is to let them reproduce the problem in minutes.

```text
Title:        [Where] [what goes wrong] [under which condition]
              e.g. "Invoice PDF shows 0 tax after mid-cycle plan change"

Environment:  Product version or build, platform, browser or device and OS, account type,
              region or language if relevant.

Steps to reproduce:
  1. ...
  2. ...
  3. ...

Expected:     What should happen.
Actual:       What happens instead, with exact error text.

Frequency:    Always / sometimes (N of M attempts) / once.
Since:        First seen (date, time, time zone). Any recent change (release, plan change, import).
Scope:        Number of customers and tickets so far (links). One customer or many? Which segments?
Impact:       What customers cannot do; money, data, or deadline involved.
Workaround:   None / [steps]. Has it been given to customers?
Evidence:     Screenshots, screen recording, console or network errors, request IDs, log links.
Tried:        What support already ruled out.
Suggested severity: [see below], with the reason.
```

Rules:

- **One bug per report.** Link related ones.
- **Reproduce it yourself first** on a test account where possible. If you cannot reproduce it, say so and give everything known about the customer's environment.
- **Facts, not diagnosis.** Describe what happens; mark any guess about the cause as a guess.
- **Remove personal data** the engineer does not need; never paste passwords, full card numbers, or tokens.
- **Search for duplicates first** and add your case to the existing report: the count of affected customers is what moves a bug up the list.
- **Link the bug to every affected ticket** so that all those customers can be told when it is fixed.

**Severity and priority are different.** Severity describes the defect (how bad is the fault); priority is the business decision about when to fix it. Support proposes severity and supplies the evidence; engineering and product decide priority. A common severity scale:

| Severity | Meaning |
|---|---|
| S1 | Outage, data loss or corruption, security exposure, payments failing; no workaround |
| S2 | Major function unusable for many, or for some with no workaround |
| S3 | Function impaired, workaround exists |
| S4 | Minor or cosmetic |

## 11. Following up on escalated cases

- Escalated tickets stay in a support view and keep their update clock. "With engineering" is not an answer the customer can use.
- Chase on a schedule: P1 continuously, P2 daily, P3 weekly. Ask for a status, not a promise.
- Never pass on a date that the fixing team has not committed to. Say what is known: "The cause has been found and a fix is being tested. I do not have a release date yet. I will update you on Friday either way."
- When the fix ships, verify it, then tell every affected customer personally, including those who gave up waiting.
- If the decision is "will not fix" or "not soon", tell the customer plainly, give the workaround, and record the feedback. Do not leave the ticket open in hope.

## 12. Incidents and outages

An incident is one cause producing many contacts: an outage, a bad release, a payment failure, a delivery partner breakdown, a data problem. Treat it as soon as one of these is seen: several reports of the same symptom within a short window, a monitoring alert, or a single report of something that would affect everyone.

**Support's roles during an incident**

| Role | Does |
|---|---|
| Support incident lead | Joins the incident channel, represents the customer, gets facts from the technical lead, approves customer messages |
| Communications | Writes and posts status updates, the banner, the saved reply, the social reply |
| Queue | Tags incoming tickets with the incident ID, replies with the saved reply, watches for cases that are different |

In a small team one person may hold all three. An AI agent can draft all messages and tag tickets, but the first public statement and anything about cause or compensation needs a human's approval.

**The first 30 minutes**

1. **Confirm and declare.** Is it real, how wide, since when? Open an incident with an ID and a severity.
2. **Create a parent ticket** and link every related ticket to it.
3. **Post the first public notice** (status page, in-product banner, pinned social post): what is affected, that you are working on it, when the next update will be. Do not wait until you know the cause.
4. **Write the saved reply** for incoming contacts and the short version for chat and social. Point to the status page.
5. **Pause or adjust automation:** satisfaction surveys, marketing sends, automatic "we have not heard from you" closures, and any bot answer that would now be wrong.
6. **Brief everyone who talks to customers** (support, sales, account managers) with the same three lines: what is happening, what to say, what not to say.
7. **Set the update rhythm** and keep it.

**Principles of incident communication**

- **Fast, then complete.** Acknowledge early with what you know; an honest "we are investigating" beats twenty minutes of silence.
- **Say what the customer experiences,** not the internal fault: "You may be unable to log in", not "our auth cluster is degraded".
- **State scope and time:** who is affected, since when (with time zone).
- **Never guess the cause or the fix time in public.** Give the time of the next update instead of an estimate you cannot keep, and post the update at that time even if nothing has changed.
- **Say whether data is safe only if that has been confirmed.** If personal data may be involved, stop and bring in the owner and legal: breach notification rules and deadlines apply in many countries (to verify locally).
- **Give the workaround** if one exists, and say what customers should not do (for example, do not retry the payment).
- **One source of truth.** The status page holds the full record; every other channel points to it.
- **Own it.** Plain apology, no blame on suppliers, no minimising ("a small number of users" is worthless to the user who is affected).
- **Close the loop.** Announce resolution, say whether customers need to do anything, and follow with a summary.

**Update rhythm (illustrative):** for a full outage, every 30 minutes; for a partial or degraded service, every 60 minutes; for a long-running minor issue, at least twice a day. State the next update time in every message.

## 13. Incident communication templates

**Investigating**

```text
[Title: Problems logging in]
Posted 10:12 UTC

Some customers are unable to log in since about 09:55 UTC. We are investigating now.
Data and scheduled jobs are not affected as far as we can see; we will confirm this.
Next update by 10:45 UTC.
```

**Identified**

```text
Update 10:41 UTC

We have found the cause of the login problem and are working on a fix. Customers who are
already logged in can keep working. If you are logged out, please do not reset your password;
it will not help and is not needed.
Next update by 11:15 UTC.
```

**Monitoring**

```text
Update 11:08 UTC

A fix is in place and logins are working again. We are watching the service to make sure it
stays stable. If you still cannot log in, refresh the page and try again, then contact us.
Next update by 12:00 UTC.
```

**Resolved**

```text
Resolved 11:58 UTC

Logins have been working normally since 11:05 UTC. Between 09:55 and 11:05 UTC some customers
could not log in. No data was lost and you do not need to do anything.
We are sorry for the disruption. We will publish a summary of what happened and what we are
changing within five working days.
```

**Saved reply for tickets during the incident**

```text
Hi [name],

You cannot log in because of a problem on our side that started at about 09:55 UTC. It is not
your account or your password, so there is nothing you need to change.

Our engineers are working on it now. Live updates are here: [status page link].
I have linked your message to the incident and will write to you personally as soon as it is fixed.

I am sorry for the interruption, especially if it has stopped your work this morning.

[Agent name]
```

**Follow-up to affected customers after resolution**

```text
Hi [name],

The login problem you reported this morning is fixed. It lasted from 09:55 to 11:05 UTC.
Everything in your account is as you left it.

Could you try logging in and tell me if anything looks wrong? If it all works, there is
nothing more you need to do.

[If approved: what we are doing to make up for it.]

[Agent name]
```

## 14. After the incident

- **Reply to every linked ticket** individually or in bulk with the resolved message; reopen any that say it is still broken.
- **Restore** the paused automation and remove banners.
- **Count the cost:** tickets, customers affected, duration, time to first public notice, refunds or credits, churn risk accounts. Give this to the incident review.
- **Take part in the blameless review:** what customers saw, when support first knew compared with when monitoring knew, what was hard to communicate, which questions the saved reply did not answer.
- **Publish a customer-facing summary** for significant incidents: what happened in plain language, the impact, the cause at a level customers can understand, and what is being changed. No blame, no jargon, no promises that it "will never happen again".
- **Compensation** is a decision for the owner and finance, applied consistently to everyone affected, not only to those who complained. See `feedback-and-retention.md`.
- **Update knowledge:** the article, the saved reply, the incident runbook, the detection rule ("five tickets with the same tag in thirty minutes pages the lead").

## 15. Backlog recovery

When the queue has grown beyond what the team can clear in normal work:

1. **Size it.** Count by age, priority, and contact reason. A backlog is usually a few causes repeated many times.
2. **Stop the inflow where possible.** Fix or publish a workaround for the top cause; put a banner or article where those customers look first; correct the bot answer.
3. **Be honest at the door.** Change the automatic acknowledgement and the contact page to the real current reply time.
4. **Triage the whole backlog once.** Merge duplicates, close spam, answer the one-touch tickets, and bulk-reply to groups with the same cause (still personalised with name and the specific detail).
5. **Split the team:** some work new tickets so the backlog stops growing, some work oldest-first within each priority. Do not let everyone work only new tickets.
6. **Old tickets get a different opening:** acknowledge the wait in one sentence, ask whether the problem still exists only if it may have resolved itself, and otherwise answer fully.
7. **Do not mass-close** unanswered tickets to make the number look better. If a bulk "are you still affected?" is the only option, say why, apologise for the delay, and keep the ticket open for replies.
8. **Report** daily until normal: backlog size, oldest ticket age, inflow, outflow. Then find out why it happened: volume spike, staffing gap, product change, or a process fault.

## 16. Checklist

- [ ] Every new ticket has a contact reason, a priority set from impact and urgency, and one owner.
- [ ] Duplicates are merged and known-issue tickets are linked to the parent.
- [ ] Targets exist for first response, next update, and resolution, with the clock defined.
- [ ] The queue is worked by priority and time to breach.
- [ ] Escalations carry the full note; the customer knows what is happening and when they will hear next.
- [ ] Bug reports are reproducible, deduplicated, free of unnecessary personal data, and linked to tickets.
- [ ] Escalated cases keep their update clock and are chased on schedule.
- [ ] During an incident: public notice early, updates on time, one source of truth, no guessed causes or dates.
- [ ] After an incident: every affected customer is told, automation restored, cost counted, knowledge updated.
