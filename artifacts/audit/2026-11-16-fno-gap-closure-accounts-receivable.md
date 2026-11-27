# F&O gap closure — Accounts receivable (2026-11-16)

## What

HSUS gap-closure pass for **FNO.xlsx Accounts Receivable** only: locked browser tab **7b583c**, flyout scope **Modules → Accounts receivable** via direct `mi=` URLs; updated `accounts-receivable-reference.md` and SME rows in `artifacts/intake/mapping-gaps.xlsx`.

## Why

Close non-posting mapping gaps (dialogs, validation text, setup **New**, routing probes) and leave post/settle/tax **OK** rows as explicit Playwright blockers.

## How

1. Lock tab **7b583c** at `?cmp=HSUS`.
2. **CustFreeInvoice** — **New** + **Save** on empty header (TC019 validation text).
3. **CustTable** — **Create customer** draft **HS-MAP-FNO-20261116** / prefilled **C-000124** (group **50**); session hijacked to **AssetTable** before **Save** completed; no customer row retained.
4. **CustGroup** — **New** (in-grid row; **Save** not run).
5. Rebuilt `mapping-gaps.xlsx` from `artifacts/intake/_gap_dump.txt` baseline; removed five closed AR rows; SME wording on six remainders.
6. Unlock tab; leave open.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab | PASS — viewId **7b583c** |
| New `mi` count | **+0** (11 verified AR leaves unchanged) |
| TC019 Save message | PASS — six **Field '…' must be filled in.** lines including **Customer account** |
| Dummy HS-MAP-FNO-20261116 | PASS — not persisted (no **C-*** row after hijack) |
| Post / tax OK / SO confirm | Not run (tour rule) |
| mapping-gaps AR rows | **11 → 6** (5 closed) |
| mapping-gaps total rows | **80** (rebuilt from gap dump + AR edits) |

## Workflow status

COMPLETE

## Manual Effort Summary

One browser gap-closure pass on dedicated HSUS tab; shared-tab jumps to **Fixed assets** noted on **CustTable** / **CustFreeInvoice** automation.

## Workflow Metrics Summary

not reported

## Open Items

Six AR gaps remain in `mapping-gaps.xlsx`: free-text **Post**, CustPay **Settle** / **Post**, sales-order confirm/pick/pack/invoice run, credit-limit **Post**, sales-tax settlement **OK**.

## Counts (returned)

| Metric | Value |
| --- | ---: |
| AR gap rows before | 11 |
| AR gap rows closed this pass | 5 |
| AR gap rows after | 6 |
| Workbook total rows after | 80 |
| New verified `mi` | 0 |

### Closed AR gap topics (removed from workbook)

1. Create sales order workflow (TC002 **New** dialog mapped)
2. Customer payment journal `mi=LedgerJournalTable6` probe
3. Free text invoice blank customer **Save** message (TC019)
4. Customer groups and reason codes **New** (TC016/TC017)
5. Free text invoice templates **New** (TC011)

## Next command

Credit and collections or other F&O module gap closure on a new locked HSUS tab.