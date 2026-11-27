# Mapping gaps schema repair — 2026-11-16

## What

Removed accidental **SME Module** fourth column from `artifacts/intake/mapping-gaps.xlsx` after [Accounts payable gap closure](546885a8-cdca-4a07-9b8c-7d2050f3a1a8) shifted **Why** off-row. Restored three-column headers and backfilled **Why** from `artifacts/intake/_gap_dump.txt` plus AP closure **Why** updates.

## Validation

| Check | Result |
| --- | --- |
| Headers | `Application`, `Module/ Functionality`, `Why It can't be mapped` |
| Row count | 76 (AP closed rows remain pruned) |
| Empty Why | 0 after Budgeting TC006 fill |

## Workflow status

COMPLETE