# FNO gap closure — General ledger (HSUS, 2026-11-16)

## What

Dedicated browser tab **6d30a6** (`?cmp=HSUS`, locked) tour for F&O **General ledger** mapping gaps from `artifacts/intake/mapping-gaps.xlsx`. Updated `general-ledger-reference.md`, `fno-sitemap-map/SKILL.md`, and pruned closed rows from the workbook.

## Why

Close FNO.xlsx GL TC dialog/line gaps for Playwright step authoring without inventing controls.

## How

1. New tab → HSUS → direct `mi` navigation (**Expand all** deferred; used verified `mi` URLs).
2. **Allocation journals** (`LedgerJournalTable_Allocation`): **HSUS-000104** / **AllocJrn** → action search **Lines** → **Journal voucher** lines recorded.
3. **General journals** (`LedgerJournalTable`): **HSUS-000055** / **GenJrn** → action search **Validate** → message center **Journal is OK.**
4. **Periodic journals** (`LedgerJournalTable2`): confirmed **HSUS-000092** / **PerJrn**; action search **Retrieve** returned no hit on periodic list.
5. Tab **6d30a6** was intermittently redirected by parallel factory tours (Credit and collections, Bank accounts); GL steps were repeated after hijack.
6. No production **Post**; no **HS-MAP-FNO-20261116** batch persisted (dummy **deleted: 0**).

## Validation

| Check | Result |
| --- | --- |
| Dedicated locked tab | PASS — **6d30a6** (with contention noted) |
| Allocation journal lines gap | CLOSED |
| Validate batch messaging | CLOSED — **Journal is OK.** |
| GL gaps at start | 9 |
| GL gaps closed | 2 |
| GL gaps remaining | 7 |
| Dummy HS-MAP-FNO-20261116 deleted | 0 (none saved) |

## Workflow status

COMPLETE (partial closure per operator scope; remaining gaps documented with plain SME reasons).

## Manual Effort Summary

None beyond this tour.

## Workflow Metrics Summary

not reported

## Open Items

- **Posted** filter → **Reverse** on posted **GenJrn**
- **More → Print** flyout expansion
- **Main accounts** duplicate-ID error
- **Ledger accruals** dialog from GenJrn **Functions**
- **LedgerExchAdj** history row → **Reverse**
- **Posted transactions by journal** menu or `mi`
- **Retrieve** periodic into GenJrn (action label on voucher)

## Next command

—