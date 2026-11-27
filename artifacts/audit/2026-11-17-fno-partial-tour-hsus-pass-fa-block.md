# F&O partial tour — Fixed assets block (HSUS, tab 4f68a6)

**Date:** 2026-11-17  
**Plan:** `artifacts/intake/fno-partial-tour-hsus-pass-plan.md` block 2 (F1–F4)

## What

Completed HSUS partial-tour mapping for four Fixed assets gaps: Data management **Import**, disposals and roll-forward reports, and **Purchase orders** on fixed assets parameters.

## Why

Close `Partial tour (not opened)` rows on the FA mapping gaps sheet so Playwright step expanders can name controls for workshop FA test cases.

## How

| # | Gap | Evidence |
| --- | --- | --- |
| F1 | Data management Import | Dashboard **Data management** → `mi=DM_DataManagementWorkspaceMenuItem` → **Import** page (project header + **Selected entities** grid) |
| F2 | Fixed asset disposals report body | `mi=Output:AssetDisposal`, **Screen**, OK → SSRS viewer **Fixed asset disposals** |
| F3 | Roll forward report body | `mi=Output:AssetRollForward`, required dates + **Format mapping**; OK → GER **AssetRollForward.xlsx** blob tab (embedded browser pop-up toast) |
| F4 | Purchase orders from FA | `mi=AssetParameters` — **Purchase orders** fast tab (no separate PO flyout leaves) |

Tour rule: no **Import now**, no **New** PO, no posting.

## Validation

- Reference: `.cursor/skills/fno-sitemap-map/fixed-assets-reference.md` — **Partial tour block 2**
- Reconcile: `scripts/reconcile_mapping_gaps_all_closures_2026_11_16.py` (`FA_WHY`)
- Sort: `scripts/sort_fno_mapping_gaps_2026_11_17.py`

## Workflow status

COMPLETE (block 2 targets F1–F4).

## Manual Effort Summary

Operator session in signed-in F&O; no DQ gates.

## Workflow Metrics Summary

not reported

## Open Items

- Roll forward: in-app SSRS grid N/A (GER Excel export); allow pop-ups in desktop Edge for full viewer parity.
- Remaining FA gaps not in block 2 (workflows, transfer form, budget journal lines, company list, etc.) unchanged.

## Next command

Per plan: **Block 3 — Accounts receivable (R1)** (`mi=SalesTable`, SO-000222, cancel-only Sell / Pick and pack / Invoice dialogs).