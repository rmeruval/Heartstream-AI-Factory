# FNO sitemap map — Budgeting coordinator pass 3 (TC001–TC010)

## What

Pass 3 HSUS tour on dedicated tab **8dbc01**: verified **5** Budgeting `mi` values via flyout navigation for FNO.xlsx **Budgeting** TC001–TC010; updated `budgeting-reference.md`.

## Why

Coordinator protocol: isolated tab per module; close inquiry `mi` gaps from pass 2.

## How

1. `browser_tabs` new → navigate `?cmp=HSUS`; lock tab **8dbc01** only.
2. **Modules → Budgeting** flyout (expanded); flyout clicks only.
3. Verified URL `mi`: `BudgetTransactions`, `BudgetBalancesActualsByFocus`, `BudgetControlStatisticsByDimension`, `BudgetTransactionInquiry`, `BudgetTransactionDraft`.
4. Unlock tab; leave open for operator.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab | PASS — viewId **8dbc01** |
| New `mi` count | **+4** (5 total Budgeting leaves; was 1) |
| TC001–TC010 routing/`mi` | PASS — 10/10 (TC006–TC007 cross-module ref) |
| Dummy created/deleted | N/A |
| Post/save/reconcile | Not run (tour rule) |

## Workflow status

COMPLETE

## Manual Effort Summary

None.

## Workflow Metrics Summary

not reported

## Open Items

- **Update budget balances** batch (TC001/006): menu title gap.
- TC006–TC007 GL/AP pages not re-toured pass 3.

## Next command

Cash and bank management pass 2+ on new HSUS tab.