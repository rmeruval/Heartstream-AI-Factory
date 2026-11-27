# FNO sitemap map — FNO.xlsx Project management and accounting (TC001–TC014)

## What

Pass 1–4 HSUS tour for **FNO.xlsx** sheet **Project Mgmt and Accounting**: flyout inventory (**227** leaves), verified `mi` map, TC alignment, gaps. Updated `.cursor/skills/fno-sitemap-map/project-management-and-accounting-reference.md` and `.cursor/skills/fno-sitemap-map/SKILL.md`.

## Why

Operator requested pass 4 after **~8 minute** idle: finish TC004–TC014 `mi` via PMA flyout only on a locked tab; stop if shared tab hijacks continue.

## How

1. **Pass 4:** ~8 min wait; locked tab `5a0467`; flyout-only opens recorded URL `mi` for **Project groups** (`ProjGroup`) and **Project invoice proposals** (`ProjInvoiceProposalListPage`).
2. Attempted **All project forecasts** and **Journals → Hour**; tab navigated externally to `mi=TSTimesheetEntryGridViewUnpostedTimesheets` before further leaf `mi` capture.
3. No post/save; no dummy data.

## Validation

| Check | Result |
| --- | --- |
| Flyout inventory (pass 2) | PASS — 227 labels |
| FNO TC routing rows | PASS — 14/14 |
| Distinct verified `mi` | **5** (was 3; +`ProjGroup`, +`ProjInvoiceProposalListPage`) |
| TC rows with verified flyout `mi` | **6/14** (TC001–TC003, TC008, TC013, TC014) |
| TC004–TC007 flyout / Manage journal `mi` | FAIL — open |
| TC009–TC012 dialogs / reverse | FAIL — open |
| Pass 4 ~8 min idle before lock | PASS |
| Quiet single-tab completion | PARTIAL — hijack mid-pass |

## Workflow status

PARTIAL — pass 4 added two TC014/TC008 list `mi` values; journal, forecast, and dialog targets remain.

## Manual Effort Summary

Four browser passes; pass 4 partial after shared-session navigation to timesheets.

## Workflow Metrics Summary

not reported.

## Open Items

- Flyout: **All project forecasts**, **Journals → Hour / Expense / Item / Fee**, re-verify **All projects** flyout `mi`.
- Project **Manage** hour/expense/item/fee journals; cancelled **New** / **Reverse** for TC009–TC013.

## Next command

None. Optional pass 5 on exclusive PMA tab.