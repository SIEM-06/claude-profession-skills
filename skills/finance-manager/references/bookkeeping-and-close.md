# Bookkeeping and the close

Read this when setting up or cleaning books, writing journal entries, deciding when income or a cost belongs to a period, reconciling accounts, or running a month-end or year-end close.

Account names, numbering, mandatory charts of accounts, and document rules differ by country (several countries prescribe a uniform chart). Use the local chart if one is required and treat the structure below as the logic underneath it.

## Contents

1. The accounting equation and double entry
2. Chart of accounts
3. Source documents and the audit trail
4. Journal entries: the common ones, worked
5. Accruals, deferrals, and cut-off
6. When revenue counts
7. Fixed assets and depreciation
8. Inventory and cost of goods sold
9. Sales taxes, payroll, and foreign currency
10. Reconciliations
11. The month-end close
12. Year-end additions
13. Cleaning up neglected books

## 1. The accounting equation and double entry

```text
Assets = Liabilities + Equity
Equity at end = Equity at start + Income - Expenses + Owner contributions - Distributions
```

Every transaction touches at least two accounts, and total debits equal total credits.

| Account type | Increases with | Decreases with | Normal balance |
|---|---|---|---|
| Asset | Debit | Credit | Debit |
| Expense | Debit | Credit | Debit |
| Liability | Credit | Debit | Credit |
| Equity | Credit | Debit | Credit |
| Income | Credit | Debit | Credit |

A quick test for any entry: say in one sentence what happened ("we received a service this month that we will pay for next month"), name what the business now has or owes, then write the entry. If the sentence is unclear, the entry will be wrong.

## 2. Chart of accounts

Design rules:

- **Follow the statements.** Order: assets, liabilities, equity, income, cost of sales, operating expenses, other income and expense, tax.
- **Number in ranges with gaps** so accounts can be added later (for example 1000s assets, 2000s liabilities, 3000s equity, 4000s income, 5000s cost of sales, 6000s to 7000s operating expenses, 8000s other, 9000s tax).
- **As few accounts as answer the questions asked.** A small business rarely needs more than 60 to 100. If an account has had no postings in a year, merge it.
- **Use dimensions, not accounts, for who and what.** Department, project, product line, or location belong in tags or cost centres. "Travel - Sales" and "Travel - Engineering" as separate accounts multiply the chart for no gain.
- **Separate what behaves differently:** cost of sales from operating expenses (gross margin depends on it); recurring from one-off; payroll from contractors; tax-deductible from non-deductible where local rules require it.
- **Control accounts** (receivables, payables, payroll, sales tax) are posted only through their subledgers, never by direct journal, so the two always agree.
- **Write a one-line definition** for every account so two people post the same thing to the same place.

## 3. Source documents and the audit trail

No entry without a document: invoice, receipt, bank statement line, contract, payroll report, or a signed calculation for estimates. Each entry carries a date, a description a stranger could understand, a reference to the document, and who posted it. Store documents so that they can be found from the entry and the entry from the document. Retention periods are set by law and vary by country: to verify locally.

## 4. Journal entries: the common ones, worked

Amounts are illustrative. Sales tax lines apply only where the business is registered; rates are examples, not facts.

**Sale on credit, 1,000 net plus 20 percent tax**

```text
Dr Accounts receivable        1,200
   Cr Revenue                         1,000
   Cr Sales tax payable                 200
```

**Customer pays**

```text
Dr Bank                       1,200
   Cr Accounts receivable             1,200
```

**Supplier invoice for services, 500 net plus 20 percent tax**

```text
Dr Expense (by nature)          500
Dr Sales tax recoverable        100
   Cr Accounts payable                  600
```

**Paying the supplier**

```text
Dr Accounts payable             600
   Cr Bank                              600
```

**Customer pays 12,000 upfront for a 12-month subscription**

```text
On receipt:
Dr Bank                      12,000
   Cr Deferred revenue                12,000
Each month for 12 months:
Dr Deferred revenue           1,000
   Cr Revenue                          1,000
```

**Annual insurance of 2,400 paid in advance**

```text
On payment:
Dr Prepaid expenses           2,400
   Cr Bank                             2,400
Each month:
Dr Insurance expense            200
   Cr Prepaid expenses                   200
```

**Cost incurred this month, invoice not yet received (accrual), estimate 800**

```text
Month end:
Dr Expense                      800
   Cr Accrued liabilities                800
First day of next month (reversal, so the real invoice posts normally):
Dr Accrued liabilities          800
   Cr Expense                            800
```

**Payroll for the month (simplified; structure varies by country)**

```text
Dr Salaries expense (gross)          10,000
Dr Employer social costs              2,000
   Cr Net pay payable                         7,500
   Cr Employee tax and social withheld        2,500
   Cr Employer social costs payable           2,000
```

**Equipment bought for 6,000, used for 5 years, straight line, no residual value**

```text
Purchase:
Dr Equipment                  6,000
   Cr Bank                             6,000
Each month (6,000 / 60):
Dr Depreciation expense         100
   Cr Accumulated depreciation           100
```

**Loan repayment of 1,000, of which 150 is interest**

```text
Dr Loan liability               850
Dr Interest expense             150
   Cr Bank                             1,000
```

**Receivable unlikely to be collected, 400 (allowance method)**

```text
Dr Bad debt expense             400
   Cr Allowance for doubtful accounts    400
```

**Owner puts money in or takes money out** goes to equity (or to an owner loan account), never to income or expense.

## 5. Accruals, deferrals, and cut-off

Under accrual accounting, the period gets the income it earned and the costs it consumed. Four cases cover almost everything:

| Case | Cash | Event | Balance sheet account until settled |
|---|---|---|---|
| Accrued expense | Later | Cost already incurred | Accrued liabilities |
| Prepaid expense | Already paid | Cost consumed later | Prepaid expenses (asset) |
| Accrued income | Later | Income already earned, not invoiced | Accrued income or contract asset |
| Deferred income | Already received | Income earned later | Deferred revenue (liability) |

Cut-off checks at period end:

- Goods or services received before the end date with no invoice yet: accrue.
- Invoices dated in the period for goods or services delivered after it: defer.
- Sales invoices raised in the first days of the next period: which period was the delivery in?
- Recurring costs with a missing month (rent, software, utilities, contractors): a gap usually means a missing accrual.
- Bonuses, commissions, holiday pay earned, audit and tax fees: accrue through the year, not when paid.

Keep a standing accruals schedule: item, basis of estimate, amount, month it reverses. Compare last month's accruals to the invoices that arrived, and improve the estimates that were off.

## 6. When revenue counts

Both IFRS 15 and the US standard ASC 606 use the same five-step model. Many local frameworks for small entities are simpler; verify which applies.

1. Identify the contract with the customer.
2. Identify the separate promises in it (performance obligations).
3. Determine the price, including discounts and variable amounts.
4. Allocate the price to the promises.
5. Recognise revenue as each promise is fulfilled, at a point in time or over time.

Practical consequences:

- A signature is a booking, an invoice is billing, a payment is a collection, and none of the three is revenue by itself. Track all four separately.
- Subscriptions and service contracts are recognised over the period served.
- Setup fees that do not deliver something separate are usually spread over the contract.
- Multi-element deals (licence plus implementation plus support) are split.
- Refund rights, credits, and volume rebates reduce revenue; estimate them.
- If the business only arranges a sale for someone else and never controls the goods, revenue is the commission, not the gross amount.

Complex contracts go to a qualified accountant. Say so, and describe the contract terms they will need.

## 7. Fixed assets and depreciation

- Set a capitalisation threshold (items below it are expensed). The amount is a policy choice within local rules: to verify.
- Keep a register: asset, date, cost, useful life, method, accumulated depreciation, net book value, location.
- Straight line is the default: (cost minus residual value) divided by useful life. Declining balance and units of production exist where they fit better.
- Tax depreciation often follows different rates from book depreciation. Keep the two calculations separate and let the tax adviser handle the difference.
- Leases: under IFRS 16 most leases go on the balance sheet as a right-of-use asset and a liability; small-entity frameworks often keep operating leases as a simple expense. To verify for the entity.
- On disposal, remove cost and accumulated depreciation and book the gain or loss.
- Internally developed software and development costs have strict capitalisation conditions. Ask before capitalising.

## 8. Inventory and cost of goods sold

```text
Cost of goods sold = Opening inventory + Purchases (and production costs) - Closing inventory
```

- Inventory cost includes purchase price, import duties, inbound freight, and direct production costs. It excludes selling and general administration costs.
- Cost flow methods: first in first out (FIFO) and weighted average are widely accepted. LIFO is prohibited under IFRS and permitted in some systems.
- Carry inventory at the lower of cost and what it can be sold for after selling costs. Write down slow, damaged, and obsolete stock.
- Count physically at least once a year, more often for fast-moving or high-value items; investigate differences rather than only adjusting them.

## 9. Sales taxes, payroll, and foreign currency

- **VAT or GST:** tax collected on sales is a liability and recoverable tax on purchases is an asset; neither is income nor cost for a registered business. Report tables net of tax. Registration thresholds, rates, reverse-charge rules, and filing dates are local: to verify.
- **Payroll:** gross pay, employee deductions, and employer costs are three different numbers. The cost of an employee to the business is gross plus employer costs plus benefits. Calculations belong to a payroll provider or a qualified person.
- **Foreign currency:** record each transaction at the rate on its date. At period end, restate monetary balances (bank, receivables, payables, loans) at the closing rate and book the difference as an exchange gain or loss. Name the rate source and use it consistently.

## 10. Reconciliations

A reconciliation proves that a ledger balance agrees with independent evidence, and explains every difference.

| Account | Reconcile to | Frequency |
|---|---|---|
| Bank and payment processors | Statements and settlement reports | Weekly or daily; at least monthly |
| Credit cards | Card statements | Monthly |
| Accounts receivable | Aged subledger total; customer statements for large balances | Monthly |
| Accounts payable | Aged subledger total; supplier statements | Monthly |
| Sales tax | Returns filed and the calculation from the ledgers | Each filing period |
| Payroll liabilities | Payroll reports and payments to authorities | Monthly |
| Prepaids, accruals, deferred revenue | Supporting schedules | Monthly |
| Fixed assets | Asset register | Monthly or quarterly |
| Inventory | Stock records and counts | Monthly; count at least yearly |
| Loans | Lender statements and the repayment schedule | Monthly or quarterly |
| Intercompany and owner accounts | The other party's books | Monthly |

Bank reconciliation layout:

```text
Balance per bank statement at period end                   X
+ Deposits recorded in the books, not yet on the statement X
- Payments recorded in the books, not yet cleared         (X)
= Adjusted bank balance                                    X

Balance per ledger                                         X
+ Receipts on the statement not yet in the books           X
- Charges, fees, direct debits not yet in the books       (X)
+/- Errors found                                           X
= Adjusted ledger balance                                  X   (must equal the adjusted bank balance)
```

Rules: reconciling items are listed individually with dates; nothing stays unexplained; items older than one or two months are investigated, not carried; a second person reviews; the reconciliation is saved with the statement. Payment processors (card and marketplace settlements) net fees and refunds from payouts: reconcile gross sales, fees, refunds, and payout separately.

## 11. The month-end close

Aim for a close that is predictable first and fast second. Published surveys of finance teams commonly report closes of around five to ten business days, with more automated teams at the shorter end; treat that as orientation and set the target by what decisions wait on the numbers.

**During the month (so that the close is mostly review)**

- Post bank feeds and code transactions at least weekly.
- Enter supplier invoices as they arrive; chase missing ones for known costs.
- Invoice customers promptly; apply receipts to invoices.
- Collect receipts for card and expense claims.

**Close calendar (adjust the days to the business)**

| Day | Step |
|---|---|
| Last days of month | Remind everyone of the cut-off; collect outstanding invoices and expense claims; count inventory if applicable |
| Day 1 | Post remaining bank and card transactions; confirm all sales invoices for the period are raised; post payroll |
| Day 1 to 2 | Close receivables and payables subledgers for the period; reconcile bank, cards, and processors |
| Day 2 to 3 | Post recurring entries: depreciation, prepaid releases, deferred revenue releases, loan interest |
| Day 2 to 3 | Post accruals and reverse last month's; revalue foreign currency balances; book inventory adjustments |
| Day 3 to 4 | Reconcile every balance sheet account to its schedule; clear suspense and uncategorised accounts to zero |
| Day 4 | Review: trial balance scan, month-on-month and budget variance review, margin sense check |
| Day 4 to 5 | Correct what the review found; second review of journals above the threshold |
| Day 5 | Lock the period; produce the management pack; record lessons and open items |

**Review tests before locking**

- The balance sheet balances and retained earnings roll forward (opening plus profit minus distributions).
- No balance sits in suspense, "ask accountant", or uncategorised accounts.
- No asset account has a credit balance and no liability a debit balance without a reason.
- Each expense line is compared with last month and with budget; any change above the threshold has a written cause.
- Gross margin percent is in its usual range, or the change is explained.
- Revenue agrees with the billing system or the sales records.
- Cash in the ledger equals the reconciled bank total.
- Payroll expense agrees with the payroll report.
- The sales tax balance agrees with what the next return will show.

Lock the period after sign-off. Later corrections go into the open period with a note, not into the closed one, unless the error is material; then reopen deliberately, correct, and tell the readers of the report.

## 12. Year-end additions

- Full inventory count and valuation review.
- Review receivables for bad debts; review payables for old items.
- Review the fixed asset register for assets no longer held or impaired.
- Accrue bonuses, unused holiday, audit and accounting fees, and taxes.
- Confirm loan balances and owner account balances in writing.
- Review estimates and provisions (warranties, claims, returns).
- Prepare schedules the external accountant or auditor will ask for: reconciliations of every balance sheet account, fixed asset movements, loan agreements, significant contracts, payroll summaries, tax returns filed, minutes of owner decisions.
- Check upcoming changes in standards that affect presentation. Example: IFRS 18 replaces IAS 1 for annual periods beginning on or after 1 January 2027, introduces operating, investing, and financing categories in the income statement and a required operating profit subtotal, and requires comparatives to be restated. Whether and when it applies to a given entity depends on the jurisdiction: to verify.

## 13. Cleaning up neglected books

Work in this order and do not start analysis until step 4 is done.

1. **Establish a trusted starting point:** the last period that was filed or signed off. Opening balances come from there.
2. **Bank first:** import every statement since that date for every account and card, and reconcile month by month. Missing statements are requested, not guessed.
3. **Receivables and payables:** rebuild from invoices; confirm large balances with customers and suppliers.
4. **Balance sheet accounts:** build a schedule for each (loans, tax, payroll, prepaids, fixed assets) and correct the ledger to the evidence.
5. **Income statement review:** look for miscoded items, personal spending, duplicated entries, and missing recurring costs.
6. **Document what was unknown** and how it was treated; list items for the external accountant.
7. **Put the monthly routine in place** so that it does not recur.

Never force the books to agree with a plug entry to "sundry" or "adjustment". An unexplained difference is recorded as an open item with its amount and is chased.
