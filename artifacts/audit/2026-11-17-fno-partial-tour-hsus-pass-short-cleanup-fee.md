# FNO partial-tour — short pass dummy cleanup + fee TC010 attempt

**Date:** 2026-11-17  
**Tab:** `4f68a6`, company **HSUS**

## What

Follow-up pass: delete **HSUS-000032** / **HSUS-000033** and close fee **Reverse** (TC010) via scoped **Manage → Fee** on **HSUS-000011**.

## Dummy cleanup

| ID | Result |
| --- | --- |
| **HSUS-000033** | **Deleted** — company `ProjJournalTableRevenue`, **Show** = Not posted, **Delete** → **Yes**; grid empty after refresh |
| **HSUS-000032** | **Not found** — company `ProjJournalTableEmpl` **Show** = Not posted shows only **HSUS-000020** (likely removed with **HSUS-000042**) |

## TC010 fee Reverse on HSUS-000011

| Step | Result |
| --- | --- |
| Scoped fee journal | **HSUS-000011** selected → action search **Fee** → **Fee Project > Journals** → caption **Fee journal HSUS-000011 : Test** |
| **New** batch | Infolog: **Fee journals cannot be posted to this project type (Internal).** (**New** disabled on list after message) |
| Company **Posted** fees | **Empty** — no row to open **More → Reverse** |

## Workflow status

**PARTIAL** — dummies cleaned; TC010 fee **Reverse** dialog still open (post blocked on **Internal** tour project).

## Next step (operator)

Use an **Investment** / **In process** project (e.g. **HSUS-000015**): scoped **Fee journal** → **New** → **Lines** → **Post** → **Show** = Posted → **More → Reverse** → **Copy lines to a new journal** → **Cancel**; then delete any unposted reverse batch if created.

## Artifacts touched

- `scripts/reconcile_mapping_gaps_all_closures_2026_11_16.py` (`PMA_WHY` — Reverse row)
- `.cursor/skills/fno-sitemap-map/project-management-and-accounting-reference.md` (TC010, gap table)