# FNO partial-tour gaps — HSUS pass plan (2026-11-17)

## What

Ranked **12** FNO mapping gaps with **Gap class** `Partial tour (not opened)` into a single-tab HSUS pass plan with `mi` entry points, actions, and cancel-only done criteria.

## Why

Operator asked for partial-tour rows suitable for another HSUS browser pass after `fno-mapping-gaps.xlsx` classification.

## How

- Source: `artifacts/intake/fno-mapping-gaps.xlsx` (from `scripts/sort_fno_mapping_gaps_2026_11_17.py`)
- Operator playbook: `artifacts/intake/fno-partial-tour-hsus-pass-plan.md`
- Provenance: `.cursor/skills/fno-sitemap-map/*-reference.md` (AR **SalesTable**, PMA **ProjGroup** / **LedgerjournalTable7**, FA reports, CC collection letters)

| Block | Partial rows | FNO TC coverage |
| --- | ---: | --- |
| Project management and accounting | 6 | TC005–TC010, TC012, TC014 |
| Fixed assets | 4 | (report/flyout; no TC id on row) |
| Accounts receivable | 1 | TC002 |
| Budgeting | 1 | TC007 |
| Credit and collections | 1 | TC001 |
| **Total** | **12** | |

Tier **A** (8): cancel-only / read-only. Tier **B** (3): AR dialog open. Tier **C** (1): PO budget check + PMA stage warning.

## Validation

- Partial count matches workbook filter: **12**
- Combined workbook unchanged (**47** rows); execution not run in this task

## Workflow status

COMPLETE (plan only; browser pass not executed)

## Open items

- Operator chooses whether to run **Block 1–5** in one session or split by tier
- AR **SO-000222** and PMA **Reverse** require strict **Cancel**/**No** unless operator waives data change

## Next command

Execute plan in HSUS browser; then update references and reconcile mapping gaps.