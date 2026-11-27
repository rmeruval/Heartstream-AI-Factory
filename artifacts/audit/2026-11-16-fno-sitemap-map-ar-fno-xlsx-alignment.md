# FNO sitemap map — FNO.xlsx Accounts Receivable pass 1 (TC001–TC017, TC019)

## What

HSUS browser tour and skill update for **FNO.xlsx** sheet **Accounts Receivable**: flyout inventory, verified `mi` values for FNO-critical leaves, and TC routing table. Added `.cursor/skills/fno-sitemap-map/accounts-receivable-reference.md`; expanded `.cursor/skills/fno-sitemap-map/SKILL.md`; wired `accounts-receivable-reference.md` into `.cursor/config.yaml` and the ps-step-improviser reference list.

## Why

Operator asked for Accounts Receivable mappings from FNO.xlsx, using the same signed-in HSUS pattern as Accounts Payable.

## How

1. Loaded TC actions from `FNO.xlsx` sheet **Accounts Receivable** (TC001–TC017 and TC019; the sheet skips TC018).
2. Signed-in HSUS: **Modules → Accounts receivable** flyout (**Expand all**); opened the list and setup pages that match those steps.
3. Recorded the wrong probe `LedgerJournalTable6` (**Invoice register**). Customer payments load as `LedgerJournalTable_CustPaym`.
4. Opened **Create customer** and **Create sales order**, then **Cancel**. Opened **Settle and post sales tax**, then **Cancel**. Did not post, save a customer, or confirm a sales order.
5. Opened **Credit and collections → Credit limit adjustments** (`CredManCreditLimitAdjTable`). The list was empty. **New** was not clicked.

## Validation

| Check | Result |
| --- | --- |
| FNO AR cases TC001–TC017 and TC019 have an HSUS navigation row | PASS — table in accounts-receivable-reference.md |
| Verified `mi` only where the URL loaded | PASS — 11 pages, including the tax parameter dialog |
| No invented dialog fields for unopened post/settle/hold paths | PASS — gap table |
| Config FNO `reference` includes accounts-receivable-reference.md | PASS |

## Workflow status

COMPLETE (skill/reference artifact; not a public slash command).

## Manual Effort Summary

One browser pass. Session was already signed in as HSUS. No Open DQ.

## Workflow Metrics Summary

not reported (ad-hoc skill maintenance).

## Open Items

- Customer hold field and sales tax group on an existing customer (TC007, TC008, TC013). Action search **Invoicing and delivery on hold** did not return that field.
- Free-text header, lines, **Post**, **Sales tax**, **Totals**, **Credit invoicing**, **New from template**, required-field save (TC003, TC005, TC010, TC012, TC019).
- Customer payment journal **Lines** and **Settle transactions** (TC004).
- Sales order confirm, picking list, packing slip, and invoice (TC002). **Create sales order** was cancelled; **SO-000261** was not left on the grid.
- Credit limit adjustment **Lines** and **Post** (TC009). The list was empty.
- Sales tax settlement **OK** (TC006). The parameter dialog was cancelled.

## Next command

None. This is skill maintenance. A later pass can open the gap dialogs only with **Cancel** or **Escape**, still without posting.
