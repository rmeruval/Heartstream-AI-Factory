# FNO sitemap map — Project management and accounting coordinator pass 5

## What

Gap-fill on dedicated tab **0e0f03**: TC004–TC007 flyout journals, TC009–TC012 Manage paths; updated `project-management-and-accounting-reference.md`.

## Why

Close pass 4 journal / forecast / project Manage gaps on isolated PMA tab.

## How

1. Lock **0e0f03**; **Modules → Project management and accounting** flyout.
2. Verified flyout `mi`: `ProjJournalTableEmpl`, `LedgerjournalTable7`, `InventJournalTableProject`, `ProjJournalTableRevenue`, `ProjForecastListPage`.
3. **All projects** `ProjProjectsListPage`: **Manage → Hour**; posted batch **HSUS-000006**; **New** project **Cancel** (TC011).
4. Unlock **0e0f03**; leave open.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab | PASS — **0e0f03** |
| New `mi` count | **+5** journal/forecast leaves (10 distinct module `mi` with pass 4) |
| TC004–TC007 | Partial — flyout `mi` + project hour list; no post |
| TC009–TC012 | Partial — posted hour seen; **Reverse** / stage change not opened |
| Dummy deleted | N/A — **New project** cancelled |
| Post/save | Not run |

## Workflow status

COMPLETE

## Manual Effort Summary

None.

## Workflow Metrics Summary

not reported

## Open Items

- TC009–TC010 **Reverse** cancel dialog; TC008 project **Invoice proposal** Manage; TC012 stage warning; TC013 contract **New**.

## Next command

—