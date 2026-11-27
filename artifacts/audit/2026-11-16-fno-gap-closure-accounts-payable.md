# FNO gap closure — Accounts payable (2026-11-16)

## What

Gap-closure HSUS tour on dedicated tab **a38c95** (locked) for **Accounts payable** rows in `artifacts/intake/mapping-gaps.xlsx`. Updated `accounts-payable-reference.md` and `SKILL.md` Accounts payable section. Added **SME Module** column workbook-wide.

## Why

Playwright step naming for FNO TC001/010/011 vendor detail, TC019 payment print, and re-check TC005/TC006/TC013/TC018/TC020/TC002 blockers needed HSUS observation with provenance.

## How

1. Loaded `mapping-gaps.xlsx` (8 Accounts payable rows per intake ledger) and `accounts-payable-reference.md`.
2. New tab **a38c95**, locked; `cmp=HSUS` only.
3. **Modules → Accounts payable → Vendors → All vendors** (`VendTable`) → **New** → mapped **General**, **Addresses**, **Contact information**; **Back** without **Group** → infolog **Field 'Group' must be filled in.** Dummy **HS-MAP-FNO-20261116** not persisted.
4. **Payments → Vendor payment journal** (`LedgerJournalTable5`) → action search **Vendor payment journal Print** → **Print journal** dialog (Specifications / Totals / Accrual schemes; destination **Screen**); **Cancel** only.
5. **Invoices → Invoice journal** (`LedgerJournalTable9`), **Show** = **Posted** → **HSUS-000005** lines → **Settle transactions** disabled; **Reverse transaction** search yielded no dialog.
6. **Purchase orders → All purchase orders** — **New** blocked by Copilot overlay; PO site/warning and workflow gaps not exercised.
7. Pruned closed AP rows from `mapping-gaps.xlsx`; refreshed **Why** on reverse, settle, and validate rows; **SME Module** = **Accounts payable** on AP rows.

## Validation

| Check | Result |
| --- | --- |
| Dedicated tab **a38c95** locked | PASS |
| Vendor **New** address/contact fast tabs | PASS |
| Vendor payment **Print journal** dialog | PASS |
| Posted APInvoice lines (settle/reverse) | PARTIAL — settle disabled; no reverse dialog |
| PO **New** / site warning | BLOCKED — Copilot overlay |
| Dummy **HS-MAP-FNO-20261116** deleted | N/A — not saved |
| **SME Module** column | PASS |

## Workflow status

COMPLETE

## Manual Effort Summary

One browser gap-closure tour; no human gates.

## Workflow Metrics Summary

not reported (skill maintenance)

## Open Items

- Duplicate vendor account message (TC013).
- PO site/warehouse warning (TC018, TC020).
- PO workflow, receipt, invoice (TC002).
- Reverse posted vendor invoice journal (TC005).
- Settle transactions (TC006, TC008).
- Validate and Post result dialogs (post not run).

## Counts

| Metric | Value |
| --- | ---: |
| AP gaps at start | 8 |
| Gaps closed this pass | 2 |
| AP gaps remaining | 6 |
| Workbook rows after pass | 77 |
| Dummy records created | 0 |

**Closed:** New vendor address and contact (TC001, TC010, TC011); Vendor payment journal print (TC019 payment leg).

**Remaining:** six rows above in Open Items.

## Next command

None. Use updated `accounts-payable-reference.md` for Accounts payable PS steps.