# FNO partial-tour — TC010 fee Reverse finish attempt

**Date:** 2026-11-17  
**Tab:** 4f68a6  
**Goal:** Close PMA **TC010** — fee journal **More → Reverse** → **Copy lines to a new journal** → **Cancel**

## Findings

| Check | Result |
| --- | --- |
| Posted hour **HSUS-000006** line project | **HSUS-000011** (**Internal**) — same tour project that blocks fee **New** |
| Company fee **ProjJournalTableRevenue** **Show = Posted** | **Empty** (no row for **Reverse**) |
| **All projects** (Show = All) | Only **Internal** / **Investment** visible — no **Time and material** row |
| Scoped fee on **011** / **015** | **New** → infolog fee journals not allowed for project type (prior + confirmed) |
| Dummy contract slide-in | **New project contract** opened (**HSUS-000002** id on form, **ZZ EXPLORE DUMMY TC010**, funding **ACC-US-201**, **USD**); **OK** not confirmed — contracts list still empty after navigate |

## TC010 status

**PARTIAL** — fee **Reverse** dialog still **not** captured. Blocker is data/setup: need a **billable project type** that allows fee post (**Time and material** + **HS-TM** group + funded contract), then post one fee batch and run **Reverse** cancel-only (mirror **TC009**).

## Operator finish recipe (tab 4f68a6)

1. **Project contracts** → **New** → name **ZZ EXPLORE DUMMY TC010**, funding **ACC-US-201**, **USD** → **OK** (confirm row appears).
2. **All projects** → **New** → **Time and material**, group **HS-TM**, contract from step 1, name **ZZ EXPLORE DUMMY TC010** → **Create project**.
3. Select new project → action search **Fee journal** → **New** → **Lines** (fee category, **Billable**, **1.00 USD**) → **Save** → **Post** → **OK**.
4. **Show = Posted** → select batch → **More → Reverse** → record **Copy lines to a new journal** / **Reverse** → **Cancel** only.
5. Delete unposted dummies if any; optional delete dummy project/contract after mapping.

## Artifacts touched

- `.cursor/skills/fno-sitemap-map/project-management-and-accounting-reference.md` (TC010)
- `scripts/reconcile_mapping_gaps_all_closures_2026_11_16.py` (`PMA_WHY` Reverse row)

**Workflow status:** PARTIAL