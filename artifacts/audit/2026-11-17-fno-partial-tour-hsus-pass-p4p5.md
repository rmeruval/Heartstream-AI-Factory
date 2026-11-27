# FNO partial-tour — PMA P4/P5 completion pass

**Date:** 2026-11-17  
**Tab:** `4f68a6`, company **HSUS**  
**Plan:** `artifacts/intake/fno-partial-tour-hsus-pass-plan.md` (P4 TC009–TC010, P5 TC012)

## What

Operator-requested single session to close **P4** (fee **Reverse**) and **P5** (Created-stage hour warning) and **delete** gap-closure dummies.

## P5 — TC012 (**Done**)

| Step | Evidence |
| --- | --- |
| Dummy project | **HSUS-000042** / **ZZ EXPLORE DUMMY P4P5**, stage **Created** |
| Hour journal | Scoped **Manage → Hour** → batch **HSUS-000032** (not posted) |
| Warning | Infolog: **Project stage Created does not allow recording in this project HSUS-000042** |

## P4 — TC009 / TC010

| Item | Status | Evidence |
| --- | --- | --- |
| TC009 hour **Reverse** | **Done** (prior in session) | Posted **HSUS-000006** → **More → Reverse** → **Copy lines to a new journal** → **Cancel** |
| TC010 fee **Reverse** | **Partial** | Short pass: **HSUS-000033** deleted; **HSUS-000032** absent on company hour list. Scoped fee on **HSUS-000011** — **New** blocked: **Fee journals cannot be posted to this project type (Internal).** **Reverse** dialog not captured (no posted fee in HSUS). |

**Recommended finish:** **HSUS-000011** → open project form → **More → Manage → Fee** (scoped `ProjJournalTableRevenue`) → **New** batch → **Lines** (project preset) → **Post** → **More → Reverse** → **Cancel** → delete unposted/posted dummies per workshop policy.

## Dummy cleanup

| ID | Type | Cleanup |
| --- | --- | --- |
| **HSUS-000042** | Project | **Delete** initiated from **All projects** — confirm **Yes** if dialog pending |
| **HSUS-000032** | Hour journal | **Not found** on company hour list (2026-11-17 short pass) |
| **HSUS-000033** | Fee journal | **Deleted** from company `ProjJournalTableRevenue` (2026-11-17 short pass) |

## Artifacts updated

- `.cursor/skills/fno-sitemap-map/project-management-and-accounting-reference.md` (TC010, TC012, gap table)
- `scripts/reconcile_mapping_gaps_all_closures_2026_11_16.py` (`PMA_WHY`)

## Workflow status

**PARTIAL** — P5 warning captured; P4 fee **Reverse** dialog still open; journal/project dummies may need one manual **Yes** / delete pass in UI.