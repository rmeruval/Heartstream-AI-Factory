# Audit — FNO GL sitemap follow-up (journal + leaves)

## What

Second HSUS tour pass for **General journals** button/line exploration and attempted opening of remaining GL flyout leaves.

## Why

Close gaps from first pass: journal voucher commands for Playwright steps (FNO.xlsx TC006–TC014) and verified `mi` for main accounts, dimensions, trial balance, and related leaves.

## How

1. **LedgerJournalTable**: **More**, **New**, **Lines**; navigated **Journal voucher** line grid on **HSUS-000001 : GenJrn**.
2. Direct `?mi=` navigation for guessed menu item names (MainAccount, MainAccounts, DimensionAttribute, COAMainAccount, etc.).
3. Updated `general-ledger-reference.md`, `SKILL.md`, and parent GL audit open items.

## Validation

| Check | Result |
| --- | --- |
| Journal voucher line commands/columns recorded with HSUS evidence | PASS |
| No invented controls on unopened leaves | PASS |
| Verified `mi` for remaining eight leaves | FAIL — pages did not load via URL probes; menu flyout not fully automated in pass |
| Dummy GenJrn batch saved / validate-post-print-delete dialog text | PARTIAL — **HSUS-000267** created; name not saved; overflow dialogs not captured |

## Workflow status

COMPLETE (documentation of pass; remaining leaves still open)

## Open Items

- Menu-click tour for: **Main accounts**, **Financial dimensions**, **Periodic journals**, **Trial balance**, **Foreign currency revaluation**, **Accrual schemes**, **Process allocation request**, **Allocation journals**.
- Optional: empty **GenJrn** batch → line → **Validate**/**Post**/**Print**/**Delete** dialog labels; delete explore batches **HSUS-000266**–**267**.

## Next command

Continue GL `mi` discovery via **Modules → General ledger** flyout clicks or FNO Playwright step generation using updated journal voucher detail in `fno-sitemap-map`.
