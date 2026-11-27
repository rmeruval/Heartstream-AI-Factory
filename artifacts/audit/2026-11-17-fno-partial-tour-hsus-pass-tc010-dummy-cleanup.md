# F&O TC010 dummy cleanup + gap sheet refresh (2026-11-17)

## What

Removed **ZZ EXPLORE DUMMY TC010** artifacts from HSUS (tab **4f68a6**) after the partial TC010 fee path. Refreshed **Why** text for the PMA **Reverse posted hour and fee journals** gap and rebuilt gap workbooks.

## Why

Operator requested delete all TC010 tour dummies and update the mapping gap sheet without closing TC010 (fee **Reverse** dialog was not captured).

## How

| Entity | ID | F&O action | Result |
| --- | --- | --- | --- |
| Fee journal | **HSUS-000034** | **More** → **Delete** on scoped `ProjJournalTableRevenue` | Grid empty (Not posted) |
| Project | **HSUS-000045** | **All projects** → **Delete** → **Yes** | Row absent after confirm |
| Project contract | **HSUS-000003** | **Project contracts** Show **All** → **Delete** → **Yes** | Grid empty after **Refresh** |

Post-delete verification: **All projects** has no **ZZ EXPLORE** row; **Project contracts** (Show **All**) has no **HSUS-000003**.

Gap pipeline:
- `scripts/reconcile_mapping_gaps_all_closures_2026_11_16.py` — **PMA_WHY** updated for TC010 attempt + cleanup; **47** rows, **removed=0**
- `python scripts/sort_fno_mapping_gaps_2026_11_17.py` — **39** FNO rows → `artifacts/intake/fno-mapping-gaps.xlsx`

Docs: `.cursor/skills/fno-sitemap-map/project-management-and-accounting-reference.md` — TC010 **Partial** + dummy log rows.

## Validation

| Check | Status |
| --- | --- |
| TC010 fee **Reverse** dialog captured | **No** — gap row remains open |
| Dummies removed in HSUS | **Yes** — IDs above |
| Workbooks regenerated | **Yes** — `mapping-gaps.xlsx`, `fno-mapping-gaps.xlsx` |

## Workflow status

COMPLETE (cleanup + gap sheet refresh; TC010 fee gap still **Partial**)

## Manual Effort Summary

Operator approved destructive delete of tour-tagged PMA records.

## Open Items

- TC010: recreate T&M + contract only if fee **Reverse** dialog must be closed; post fee, **More → Reverse** → **Cancel**, then refresh PMA **Why** and reconcile.

## Next command

None required for cleanup; optional follow-up TC010 fee **Reverse** capture pass.