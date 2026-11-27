# FNO sitemap map — Credit and collections coordinator pass 4

## What

Dedicated tab **5a0467**: flyout-only CC tour for FNO TC001–TC009; updated `credit-and-collections-reference.md`.

## Why

Coordinator sequential protocol after Budgeting/Cash; replace wait-state pass 3 with isolated-tab verification.

## How

1. `browser_tabs` → lock **5a0467** only; **Modules → Credit and collections** flyout (**Expand all**).
2. Verified list `mi`: `CustCollectionsPoolsListPage` (**Aged balances**), `CustCollectionsCaseListPage` (**Collections cases**).
3. Verified overlay dialogs (URL `DefaultDashboard`): **Create collection letters**, **Post collection letters**, **Customer account statement**, **Customer aging report** — **Cancel** only.
4. Unlock tab; leave open.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab | PASS — **5a0467** |
| New `mi` count | **+2** (6 verified CC map rows incl. prior 4) |
| TC001–TC009 | PASS routing; TC002/005 customer **Collections** activity forms not opened; TC008 NSF/cross-AR not run |
| Dummy deleted | N/A |
| Post/OK | Not run |

## Workflow status

COMPLETE

## Manual Effort Summary

None.

## Workflow Metrics Summary

not reported

## Open Items

- **Review and process collection letters** dialog; TC002/004-tasks/005 **Appointment**/**Task**/**Event**; **Write off** dialog; **All customers** re-flyout on same tab.

## Next command

PMA pass 4 on new tab (completed in same coordinator run).