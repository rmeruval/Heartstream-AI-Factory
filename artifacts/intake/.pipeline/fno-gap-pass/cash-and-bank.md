# Cash and bank management — gap pass (HSUS, 2026-11-16)

Company HSUS. Module Cash and bank management only.

## Counts

- Reviewed: 5
- Closed: 3
- Remaining: 2

## Closed

### Bank statement reconciliation flyout

Bank statement reconciliation, then Bank accounts, opens the same Bank accounts list used from Bank accounts. From that list, Reconcile, then Account reconciliation, opens the bank statement for the selected account.

### Bank reconciliation menu

Bank statement reconciliation, then Bank reconciliation, opens the Bank reconciliation page. Show can be All, Open, or Reconciled. The list shows Bank account, Reconcile ID, Description, Currency, Cut-off date, Last statement ID, Ending balance, Total amount, Reconciled, Snapshot, In use, and Status. Mark as reconciled was not used.

### Reconcile account and manual match

On Bank of US, a statement was saved and Transactions opened Account reconciliation. Show transactions can be All, Not cleared, or Cleared. The page offers Reconcile account, Mark check interval, Mark all transactions, Show cleared transaction summary, and Mark selected as cleared. Reconcile account was not used, so existing bank activity stayed uncleared. The statement was deleted.

## Remaining

### Customer payment journal settle and Post

The cash workbook starts this case in Accounts receivable, under Payments, on the customer payment journal. That journal is not on the Cash and bank menu, so settle and post were not run from Cash and bank.

### Vendor payment journal settle and Post

The cash workbook starts this case in Accounts payable, under Payments, on the vendor payment journal. That journal is not on the Cash and bank menu, so settle and post were not run from Cash and bank.

## Dummy cleanup

- Created: one bank statement named HSGAP on the existing Bank of US account. Date 11/16/2026. Ending balance 0.00. Not reconciled.
- Deleted: that statement. The page reported the record was deleted. The unreconciled statement list was empty afterward.
- Bank groups created: none.
- Bank accounts created: none.
- Payments posted: none.
- Bank lines marked cleared: none.
