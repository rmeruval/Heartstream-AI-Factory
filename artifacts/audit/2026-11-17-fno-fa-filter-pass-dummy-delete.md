# F&O FA filter pass + tour dummy delete (2026-11-17)

## What

Closed the **Fixed assets** tour dummy cleanup with a two-list filter pass and delete on HSUS tab **4f68a6**.

## Why

Prior checks on `AssetTable` alone missed **ITEQ-000000012** because it lived on **Fixed assets not acquired** only.

## How

| Step | `mi` | Evidence |
| --- | --- | --- |
| Filter pass (acquired) | AssetTable | **Fixed asset number** **begins with** **ITEQ-000000012** → **Apply** → no data rows |
| Locate dummy | AssetTableNotAcquiredListPage | Row **ITEQ-000000012** / **HS-MAP-FNO-20261116** (IT Equip, SLLR, HQ_1ST_FL) |
| Delete | AssetTable form from not-acquired list | **More** → **Delete** → **Yes**; form advanced to **ITEQ-000000011** |
| Filter pass (not acquired) | AssetTableNotAcquiredListPage | Same filter → no data rows; unfiltered list: **010**, **011** only |

## Validation

- Skill: `.cursor/skills/fno-sitemap-map/fixed-assets-reference.md` — section **Opened 2026-11-17**
- Audit row updated: `artifacts/audit/2026-11-17-fno-unrestricted-gap-mapping-dummy-cleanup.md`

## Workflow status

COMPLETE

## Open items

None for FA tour dummy **ITEQ-000000012**.

## Next command

None required for FA dummy closure.