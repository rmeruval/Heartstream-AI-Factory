# FNO sitemap map — Project management and accounting coordinator pass 4

## What

Dedicated tab **0e0f03**: PMA flyout tour for TC003, TC008, TC014; updated `project-management-and-accounting-reference.md`.

## Why

Coordinator final module after CC; isolated tab per protocol.

## How

1. `browser_navigate` new tab `?cmp=HSUS`; lock **0e0f03**.
2. **Modules → Project management and accounting** flyout; leaf opens:
   - **All projects** → `mi=ProjProjectsListPage`
   - **Project invoice proposals** → `mi=ProjInvoiceProposalListPage`
   - **Setup → Posting → Project groups** → `mi=ProjGroup`
3. Unlock tab; leave open.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab | PASS — **0e0f03** |
| New `mi` count | **+3** (6 distinct FNO-aligned leaves; `ProjTable` pass 1 superseded for flyout by `ProjProjectsListPage`) |
| TC004–TC014 | Partial — TC003/008/014 verified; flyout **Journals → Hour/Expense/Item/Fee** and project **Manage** journals not opened |
| Dummy deleted | N/A |
| Post/save | Not run |

## Workflow status

COMPLETE

## Manual Effort Summary

None.

## Workflow Metrics Summary

not reported

## Open Items

- Flyout journal leaves TC004–TC007; TC009–TC012 project **New**/stage/reverse; re-flyout **Project quotations** / **Project contracts** on **0e0f03**.

## Next command

—