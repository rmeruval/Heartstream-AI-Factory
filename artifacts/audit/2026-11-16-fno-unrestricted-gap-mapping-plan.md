# F&O unrestricted gap mapping — operator plan (2026-11-16)

## Policy (operator)

- **No tour-rule skips:** Click **Post**, **OK**, **Validate**, **Write off**, **Reconcile account**, **Save** when needed to expose dialogs for Playwright naming.
- Dummy prefix **`HS-MAP-FNO-20261116`**. Delete dummies after mapping — operator approval required before delete.
- **One HSUS browser tab** for this pass. Close other F&O module worker tabs to avoid `ShellBlockingDiv` / URL hijack.

## Target gap rows (from `mapping-gaps.xlsx`)

| Module | Module / Functionality topic |
| --- | --- |
| AR | Customer payment journal Post (TC004) |
| AR | Credit limit adjustment Post (TC009) |
| AR | Settle and post sales tax OK (TC006) |
| Budgeting | Budget register lines Save (TC004–TC005) |
| Budgeting | General journal Post after budget register (TC006) |
| CC | Aged balances Write off dialog |
| CC | Customer account statement run (TC007) |
| CC | Customer aging report output (TC009) |
| PMA | Project journal Validate and Post (TC004–TC007) |
| CBM | Reconcile account and manual match (TC005) |

## `mi` entry points

- `LedgerJournalTable_CustPaym`, `CredManCreditLimitAdjTable`, `Action:TaxReport`
- `BudgetTransactions`, `LedgerJournalTable`
- `CustCollectionsPoolsListPage`, customer account statement (periodic task flyout), `Output:CustAgingBalance`
- `LedgerjournalTable7` / project Manage journals, `BankAccountTableListPage`

## In progress (parent tab **4f68a6**)

- Customer payment journal **HSUS-000286** created; **CustPay** name set; **Save** pending before **Lines** / **Post** mapping.

## Workflow status

IN_PROGRESS