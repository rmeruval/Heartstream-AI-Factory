# FNO sitemap map — FNO.xlsx Budgeting pass 2 (TC001–TC010)

## What

Pass 2 HSUS browser tour for **FNO.xlsx** sheet **Budgeting**: full **Modules → Budgeting** flyout inventory, verified **`mi=BudgetTransactions`** for **Budget register entries**, register **New** / validation / dummy draft **Delete**, and updated `.cursor/skills/fno-sitemap-map/budgeting-reference.md`.

## Why

Pass 1 was **BLOCKED** (partial flyout, zero verified `mi`, shared browser contention). Operator requested pass 2 with dedicated tab to unblock the audit.

## How

1. Locked HSUS tab `?cmp=HSUS&mi=DefaultDashboard`.
2. **Modules → Budgeting → Expand all** — recorded Workspaces, Inquiries and reports (Basic budgeting, Budget planning, Budget control), Periodic, and Setup leaves.
3. Flyout click **Budget register entries** (not `BudgetRegisterEntry` URL probe) → verified **`mi=BudgetTransactions`**, caption **Budget register entry**.
4. On `BudgetTransactions`: **New** (draft header), **Revert** (budget model/code validation messages), **Delete** on tour-created empty draft row (11/16/2026).
5. Invalid direct probes recorded: `BudgetTransactionsDraft`, `BudgetVsActual`, `BudgetRegisterEntry`, etc.
6. TC006/TC007 cross-module routing unchanged: `LedgerJournalTable`, `PurchTable` from GL/AP references.
7. Inquiry pages (**Actual vs. budget**, **Budget control statistics**, **Budget account entries**) — menu labels on flyout; URL `mi` gaps documented (dialogs not opened).

## Validation

| Check | Result |
| --- | --- |
| ≥1 verified Budgeting `mi` | PASS — `BudgetTransactions` |
| Full flyout inventory (Workspaces, Inquiries, Periodic, Setup) | PASS |
| TC001–TC010 page or documented gap | PASS — table in budgeting-reference.md |
| Budget register via flyout (not failed probe alone) | PASS |
| Dummy create/delete log | PASS — empty draft **New** + **Delete** |
| All inquiry `mi` verified | FAIL — documented gaps TC003, TC008, TC010 |
| Draft workspace `mi` verified | FAIL — documented gap TC009 menu leaf |

## Workflow status

COMPLETE (pass 2 skill artifact per operator criteria: ≥1 verified `mi` and 10/10 TC rows with page or gap).

## Manual Effort Summary

One pass 2 tour on dedicated tab; intermittent parallel navigation from other factory tours earlier in session. No Open DQ.

## Workflow Metrics Summary

not reported (ad-hoc skill maintenance).

## Open Items

- Uncontested flyout clicks for **Actual vs. budget**, **Budget control statistics**, **Budget account entries**, and **Draft budget register entries** to fill inquiry/draft `mi` rows.
- Locate **Update budget balances** periodic task label or command for TC001/TC006 (not on pass 2 flyout under that title).

## Next command

None.