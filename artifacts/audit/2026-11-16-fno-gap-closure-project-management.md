# F&O gap-closure — Project management and accounting — 2026-11-16

## What

Browser gap-closure on HSUS **Project management and accounting** only: dedicated tab **d7aaf6**, cancel-only dummy paths, SME sync to `mapping-gaps.xlsx`, update `project-management-and-accounting-reference.md`.

## Why

Nine PMA rows in `artifacts/intake/mapping-gaps.xlsx` blocked PS naming for FNO.xlsx **Project Mgmt and Accounting** TC001–TC014. Pass 5 left contract **New**, funding warning, quotation **New**, and project **Manage** expense/item/fee journals open.

## How

1. New browser tab → `?cmp=HSUS`; lock **d7aaf6**.
2. Verified `mi` navigation: `SalesQuotationsListPage_Proj`, `ProjProjectContractsListPage`, `ProjProjectsListPage`.
3. **Create quotation** opened; **Cancel**/**Escape** (no save).
4. **New project contract** opened; **OK** without funding → **The funding source is not specified.**; **Cancel**/**Escape**.
5. **New project** slide-in (**ZZ EXPLORE DUMMY** / **HSUS-000041**); **Create project** blocked by shell overlay; **Escape**; grid refresh — no dummy row.
6. **HSUS-000011** → **Manage → Expense** → `LedgerjournalTable7`.
7. Updated reference § gap-closure pass and dummy log; pruned closed rows from `mapping-gaps.xlsx`.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab | PASS — **d7aaf6** locked |
| TC001 quotation **New** form | PASS — **Create quotation** fields; no save |
| TC002 contract **New** / funding fields | PASS — slide-in captured |
| TC013 funding warning | PASS — **The funding source is not specified.** |
| TC011 project **New** slide-in | PASS — fields; cancel/no persist |
| TC005 Manage **Expense** `mi` | PASS — `LedgerjournalTable7` |
| TC006–TC007 Manage **Item** / **Fee** | FAIL — not opened pass 6 |
| TC008 Manage invoice proposal | FAIL — not opened |
| TC009–TC010 **Reverse** cancel | FAIL — not opened |
| TC012 stage / warning | FAIL — menu seen only on list |
| TC014 project group **New** | FAIL — not opened |
| TC004–TC007 **Validate** / **Post** | N/A — tour rule |
| Dummy cleanup | PASS — no quotation/contract/project list rows added |

### Gap counts (PMA rows in `mapping-gaps.xlsx`)

| Metric | Count |
| --- | --- |
| PMA gaps at start | **9** |
| Rows removed (closed) | **2** (TC002 contract **New**/funding; TC013 funding warning) |
| PMA gaps remaining | **7** |
| TC rows fully mapped for PS (dialog cancel only) | **+4** partial vs pass 5 (TC001 **New**, TC002, TC013, TC005 Manage expense) |

## Workflow status

COMPLETE

## Manual Effort Summary

One locked-tab PMA tour; no human gates.

## Workflow Metrics Summary

not reported

## Open Items

Remaining PMA mapping-gaps: quotation workflow/lines/send (TC001); Manage item/fee journals (TC005–TC007); invoice proposal Manage (TC008); journal Validate/Post (tour-blocked); Reverse dialogs (TC009–TC010); project stage warning (TC012); project group **New** (TC014).

## Next command

—