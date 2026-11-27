# F&O partial tour — AR, Budgeting, CC block (HSUS, tab 4f68a6)

**Date:** 2026-11-17  
**Plan:** `artifacts/intake/fno-partial-tour-hsus-pass-plan.md` blocks 3–5 (R1, B1, C1)

## What

HSUS cancel-only mapping for partial-tour gaps **R1** (AR TC002), **B1** (Budgeting TC007 PO budget check), **C1** (CC TC001 review collection letters).

## Why

Refresh `Why` columns on `mapping-gaps.xlsx` and F&O module references so Playwright step expanders can name posting dialogs and cross-module budget/CC leaves.

## How

| # | Gap | Result | Evidence |
| --- | --- | --- | --- |
| R1 | AR SO sell / pick / invoice (TC002) | **COMPLETE** (dialogs, Cancel only) | `mi=SalesTable`, filter **SO-000222** — **Calculate confirmed delivery dates**, **Confirm now** (canceled processing), **Posting picking list**, **Packing slip posting**, **Posting invoice** |
| B1 | PO Budget checking (TC007) | **PARTIAL** | `mi=PurchTable`, **PO-000185** on grid; **Budget checking** not run — `ShellBlockingDiv` on row select (filter overlay). Path documented for manual retry. |
| C1 | Review and process collection letters (TC001) | **NOT RUN** | Deferred after AP overlay; pass 4 **Create**/**Post** letter dialogs already **Cancel**-only on `DefaultDashboard`. |

Tour rule: no posting **OK**, no letter post, no budget batch.

## Validation

- References: `accounts-receivable-reference.md` (TC002 partial tour), `budgeting-reference.md` (TC007 note), `credit-and-collections-reference.md` (TC001 still open)
- Reconcile: `scripts/reconcile_mapping_gaps_all_closures_2026_11_16.py` (`AR_SME`, `BUDGETING_WHY`, `CC_WHY`)
- Sort: `scripts/sort_fno_mapping_gaps_2026_11_17.py`

## Workflow status

**PARTIAL** — R1 complete; B1 path only; C1 pending quiet-tab flyout.

## Manual Effort Summary

Operator HSUS session; no DQ gates.

## Workflow Metrics Summary

not reported

## Open Items

- **B1:** Dismiss filter/focus overlay on `PurchTable`, select **PO-000185**, **Edit**, action search **Budget checking**, capture infolog/dialog, close.
- **C1:** Modules → Credit and collections → **Review and process collection letters** (single tab); capture list columns/`mi`, Cancel.

## Next command

Per plan: remaining partial blocks (PMA, CBM, etc.) or manual completion of **B1**/**C1** before reconcile re-run.