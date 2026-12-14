# Cash and working capital

Read this when forecasting cash, working out runway, managing collections and payments, reducing the cash tied up in the business, or handling a cash shortage.

## Contents

1. Why profit and cash differ
2. The 13-week cash forecast
3. Runway and burn
4. Working capital and the cash conversion cycle
5. Receivables: getting paid
6. Payables: paying well
7. Inventory
8. Cash reserves, banking, and financing
9. When cash is short
10. Payment safety

## 1. Why profit and cash differ

A bridge from profit to cash movement for a period:

```text
Net profit
+ Depreciation and amortisation (cost without cash)
- Increase in receivables (sold, not yet collected)
- Increase in inventory (bought, not yet sold)
+ Increase in payables and accruals (incurred, not yet paid)
+ Increase in deferred revenue (collected, not yet earned)
= Cash from operations
- Purchases of equipment and other long-term assets
+ New loans and owner contributions
- Loan repayments, dividends, and owner drawings
= Change in cash
```

When someone asks "why is profit up but the bank balance down", fill in this bridge with their numbers. The answer is nearly always one of: customers paying more slowly, stock built up, suppliers paid faster, tax or loan payments, equipment bought, or owner drawings.

Growth usually consumes cash: the business pays for stock, staff, and marketing before the customers it wins pay their invoices. A fast-growing profitable business can fail on cash alone.

## 2. The 13-week cash forecast

Thirteen weeks is one quarter: long enough to see a problem while there is still time to act, short enough to forecast from real documents instead of assumptions. Use the direct method (actual receipts and payments by week), not profit adjusted for non-cash items.

### Layout

```text
                             Wk1    Wk2    Wk3   ...  Wk13
Opening bank balance          X      X      X          X
RECEIPTS
  Collections from customers  X      X      X          X
  Card and online payouts     X      X      X          X
  Other (tax refunds, grants, loan drawdowns, owner funds)
Total receipts                X      X      X          X
PAYMENTS
  Payroll and payroll taxes   X      X      X          X
  Suppliers                   X      X      X          X
  Rent and utilities          X      X      X          X
  Software and subscriptions  X      X      X          X
  Marketing                   X      X      X          X
  Sales tax and income tax    X      X      X          X
  Loan repayments and interest
  Equipment and one-offs      X      X      X          X
Total payments                X      X      X          X
Net cash flow                 X      X      X          X
Closing bank balance          X      X      X          X
Minimum balance required      X      X      X          X
Headroom (closing - minimum, plus unused credit lines)
```

Keep it to roughly eight to twelve lines. A line that is a few percent of the flow does not need its own row; a line that is a fifth of it does.

### Build steps

1. **Start from the actual bank balance today,** across all accounts, reconciled. Not last week's forecast figure.
2. **Receipts from the receivables ledger, invoice by invoice** for large customers: expected payment week is the due date adjusted by how that customer actually pays (average days late from history). For many small customers, apply a collection pattern to each week's invoicing, for example "40 percent in the month of invoice, 45 percent the month after, 12 percent the next, 3 percent never", derived from the business's own history.
3. **Receipts from sales not yet invoiced:** take the sales forecast, cut it to what is realistically closable, and lag it by invoicing delay plus payment terms. For later weeks this is the least certain line: show it separately.
4. **Online and card sales:** use the processor's payout delay and deduct fees and expected refunds.
5. **Payments from known dates:** payroll calendar, rent, loan schedule, tax calendar, subscriptions.
6. **Supplier payments from the payables ledger** by due date, plus planned purchases not yet invoiced.
7. **Lumpy items on their real dates:** quarterly sales tax, annual insurance, bonuses, annual software renewals, tax instalments, equipment.
8. **Set a minimum balance** (see section 8) and highlight any week that falls below it.
9. **Sense check:** total receipts for the quarter against invoiced plus forecast sales; total payroll against headcount.

### Running it weekly

- Same day each week: enter last week's actuals beside what was forecast, reset the opening balance to the actual bank figure, drop the finished week, add a new week 13.
- Explain each material difference as **timing** (it will still happen, in another week) or **permanent** (it will not happen, or it is a new item). Timing differences move; permanent ones change the total.
- Track accuracy. Near weeks rest on known dates and should be close; far weeks are estimates by design. Published practitioner guidance suggests a mature process settles to within a few percent in total for near weeks after a month or so of running it; persistent wide gaps usually point to weak collection or supplier payment assumptions.
- Keep the previous versions. The record of how the forecast moved is itself information.

### Scenarios to hold ready

- The largest customer pays 30 days late.
- Sales not yet invoiced come in at half.
- A planned funding or loan drawdown slips by two months.

For each, find the first week below the minimum balance and decide now what would be done.

## 3. Runway and burn

```text
Gross burn  = total cash payments in a month
Net burn    = cash payments - cash receipts in a month
Runway      = cash available / average net burn (months)
```

- Use cash figures, not profit figures. Use an average of the last three months, adjusted for known changes (a hire starting, a contract ending); a single month misleads.
- Count only cash that is free to use. Exclude customer deposits held in trust, tax collected for the authority, and restricted balances.
- Runway under the plan differs from runway at current burn. Show both.
- State the date cash reaches the minimum balance, not only the date it reaches zero. A business must act well before zero: raising money, selling, or cutting costs all take months.
- The default question to answer: "At what date do we have to decide, and what are the options at that date?"

## 4. Working capital and the cash conversion cycle

```text
Days sales outstanding (DSO)       = Receivables / Credit sales x days in period
Days inventory outstanding (DIO)   = Inventory / Cost of goods sold x days in period
Days payables outstanding (DPO)    = Payables / Cost of goods sold (or purchases) x days in period
Cash conversion cycle (CCC)        = DSO + DIO - DPO
```

The cycle is how many days the business funds its own operations between paying suppliers and being paid by customers. Each day removed frees roughly one day of cost of sales or of revenue in cash.

Worked example: annual credit sales 1,200,000; cost of goods sold 720,000; receivables 150,000; inventory 90,000; payables 60,000.

```text
DSO = 150,000 / 1,200,000 x 365 = 45.6 days
DIO =  90,000 /   720,000 x 365 = 45.6 days
DPO =  60,000 /   720,000 x 365 = 30.4 days
CCC = 45.6 + 45.6 - 30.4        = 60.8 days
Cutting DSO by 10 days frees about 1,200,000 / 365 x 10 = 32,900 in cash, once.
```

Use the same period and the same basis each time. Seasonal businesses should compute on recent months, not on the year. Averages hide the problem: always look at the aged list as well.

## 5. Receivables: getting paid

**Before the sale**

- Decide credit terms by customer type; new or weak customers pay upfront, by card, or a deposit.
- For large exposures, check the customer: public filings, credit report, references, payment history with you.
- Put payment terms, late interest (where law allows: to verify), and who approves invoices on the customer's side into the contract or order.
- Collect the customer's invoicing requirements at the start: purchase order number, legal name, tax number, billing contact, portal.

**Invoicing**

- Invoice the day the work is delivered or the milestone is met, not at month end.
- An invoice that can be paid without a question: correct legal entity, PO number, clear description, due date as a date, bank details, tax shown as local rules require.
- Offer the payment methods customers actually use. Direct debit or card on file removes the collection problem for recurring charges.
- Milestone or upfront billing beats billing at the end. Annual upfront subscriptions change the whole cash profile.

**Collections routine**

| When | Action |
|---|---|
| 7 days before due (large invoices) | Friendly check: was the invoice received and approved, is anything needed |
| Due date + 1 to 3 | Reminder with the invoice attached |
| + 7 to 10 | Second reminder; phone call for larger amounts; ask for a payment date |
| + 15 to 30 | Call from someone senior; ask what is blocking; agree a dated commitment in writing |
| + 30 to 45 | Formal notice: services may be paused, late charges per contract |
| + 60 and beyond | Final demand; then the route allowed locally (collection agency, legal claim), decided by the owner |

Rules that make collections work:

- Find out early whether it is a "cannot pay" or a "will not pay yet" (a dispute, a missing PO, a lost invoice). Disputes are resolved, not chased.
- Always get a specific date and follow up on that date.
- Keep notes on every contact in one place.
- Involve the salesperson or account owner for relationship customers; they often unblock it in one call.
- Offer a payment plan to a good customer in temporary trouble; get it in writing.
- Stay polite and factual. The aim is payment and a customer who orders again.

**Reading the aged receivables report**

Columns are current, 1 to 30, 31 to 60, 61 to 90, and over 90 days past due. Look at: the share past due and whether it is rising; the five largest balances; anything over 90 days (probability of collection falls with age: provide for it); credit balances and unapplied cash (often errors); concentration (one customer above 20 to 25 percent of receivables is a risk to name).

**Early payment discounts.** Know the cost before offering one. "2 percent off if paid in 10 days instead of 30" pays 2 percent for 20 days:

```text
Annualised cost ≈ (discount / (1 - discount)) x (365 / days gained)
                = (0.02 / 0.98) x (365 / 20) ≈ 37 percent a year
```

Worth it only if cash is that scarce. The same arithmetic says: take such a discount when a supplier offers it and cash allows.

**Selling or borrowing against invoices** (factoring, invoice discounting) converts receivables to cash at a cost. Compare the full annualised cost, including fees, with the alternatives, and check the contract terms about who bears non-payment.

## 6. Payables: paying well

- Pay on the due date, not early and not late, unless an early discount is worth more than the cash.
- Agree longer terms when negotiating the purchase, not by paying late afterwards. Late payment damages supply, pricing, and reputation, and in some countries triggers statutory interest.
- Run payments on fixed days (for example weekly or twice a month). Batching improves control and forecasting.
- Three-way match before paying goods invoices: purchase order, receipt of goods, invoice. For services: approval by the person who received the service.
- Keep an aged payables report and know which suppliers are critical (payroll, tax authority, the few suppliers the business cannot operate without).
- Review recurring charges twice a year: unused software seats, duplicate tools, auto-renewals, bank and processor fees.

## 7. Inventory

- Cash in stock earns nothing. Measure turnover and days on hand by product group; find the items that do not move.
- A small share of items usually carries most of the sales. Manage those closely (availability matters most there) and hold the long tail lean or to order.
- Reorder point = demand during the supplier's lead time + safety stock. Review it when lead times or demand change.
- Clear dead stock: discount, bundle, return to supplier, or write off. Holding it costs storage and hides the loss.
- Negotiate smaller, more frequent deliveries or consignment where the supplier allows.

## 8. Cash reserves, banking, and financing

- **Minimum balance:** a policy figure, commonly expressed as a number of weeks or months of fixed payments (payroll, rent, debt service). The right level depends on how volatile receipts are and how fast costs can be cut. Choose it with the owner and write it down.
- **Tax money is not the business's money.** Sales tax collected and payroll tax withheld belong to the authority. Hold them aside, ideally in a separate account, as they arise.
- **Separate accounts** for operating cash, tax reserve, and longer reserves make the real position visible.
- **Concentration risk:** deposits above the local deposit guarantee limit in one bank are exposed. Spread large balances; the limit is local: to verify.
- **Match funding to use:** short-term needs (seasonal stock, a slow-paying customer) with short-term facilities (overdraft, credit line, invoice finance); long-lived assets with long-term loans or leases; losses with equity, not short-term debt.
- **Arrange credit before it is needed.** A facility negotiated from strength costs less and actually exists when required.
- **Know the covenants** in any loan (ratios to maintain, reports to send, actions that need consent) and forecast them alongside cash. A breach forecast is told to the owner early, never hidden.
- **Foreign currency:** if costs and income are in different currencies, estimate the exposure for the next quarter. Natural matching (paying costs from income in the same currency) comes before any hedging; hedging products are for a professional to arrange.

## 9. When cash is short

Order of work when the forecast shows a shortfall:

1. **Size and date it.** Which week, how much, for how long. Check the forecast for errors first.
2. **Bring cash in faster:** call the largest overdue customers today; invoice everything deliverable; ask good customers for early payment or deposits, with a discount if needed; convert stock and unused assets to cash.
3. **Slow cash out, openly:** ask suppliers for extended terms before missing a date; defer non-essential purchases and hires; pause discretionary spend.
4. **Rank payments.** Typically payroll and withheld taxes first, then critical suppliers, secured lenders, then others. In many countries unpaid payroll and withheld taxes carry personal liability for directors, and paying some creditors in preference to others when the business is insolvent has legal consequences: get professional advice immediately.
5. **Use facilities:** credit lines, invoice finance, owner funds, tax payment arrangements where the authority offers them.
6. **Cut costs structurally** if the shortfall is not temporary. Do it once and enough, based on the downside case.
7. **Tell the owner the truth with dates and options.** If the business may be unable to pay its debts as they fall due, say that a qualified insolvency or legal adviser is needed now.

Do not: stop communicating with creditors, use tax money as working capital, sell future revenue at any price without computing the cost, or take new credit knowing it cannot be repaid.

## 10. Payment safety

Payment fraud is a common and fast way to lose cash. Minimum rules:

- **Two people for every payment:** one prepares, another approves. Nobody approves their own.
- **Any change to a supplier's bank details is verified by calling a known number** from existing records, never one in the email asking for the change.
- **Urgent, secret, or unusual payment requests from an executive** by email or message are verified by voice on a known number. Urgency and secrecy are the signature of the fraud.
- New suppliers are checked (existence, tax number, address) before the first payment.
- Payment files are not editable between approval and upload.
- Bank access uses individual logins and strong authentication; access is removed the day someone leaves.
- Daily or weekly review of bank activity by someone who does not make payments.

An agent using this skill prepares payment proposals; it never executes or approves a payment, and never changes bank details. See the main skill's limits.
