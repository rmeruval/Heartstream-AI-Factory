# FNO sitemap map — Credit and collections coordinator pass 5

## What

Gap-fill on dedicated tab **5a0467**: TC002, TC004-tasks, TC005, TC008; updated `credit-and-collections-reference.md`.

## Why

Close pass 4 open items (activity forms, collections list `mi`, NSF visibility) without cross-tab workers.

## How

1. Lock **5a0467**; **Modules → Credit and collections** flyout only.
2. **Collections → Collections activities** → `mi=CustCollectionsActivitiesListPage`; **Collect → Appointment / Task / Event**; **Escape** cancel.
3. **Customers → All customers** → `mi=CustTableListPage`; customer **ACC-US-001** **Collect** commands.
4. **Payments → Customer payment journal** → `mi=LedgerJournalTable_CustPaym` (reconfirm).
5. Unlock **5a0467**; leave open.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab | PASS — **5a0467** |
| New `mi` count | **+2** (`CustCollectionsActivitiesListPage`, `CustTableListPage`) |
| TC002 / TC004-tasks / TC005 | PASS — cancel-only activity forms |
| TC008 NSF | Partial — **NSF Payment** not observed |
| Dummy deleted | N/A |
| Post/OK | Not run |

## Workflow status

COMPLETE

## Manual Effort Summary

None.

## Workflow Metrics Summary

not reported

## Open Items

- TC008 **NSF Payment** after posted customer payment; TC004-writeoff **Write off**; TC001 **Review and process collection letters**.

## Next command

—