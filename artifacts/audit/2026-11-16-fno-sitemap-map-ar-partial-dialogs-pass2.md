# FNO sitemap map — Accounts Receivable pass 2 (gap fill)

## What

Second HSUS tour for the Accounts Receivable gaps left after pass 1. Updated `.cursor/skills/fno-sitemap-map/accounts-receivable-reference.md` and the Accounts receivable section in `.cursor/skills/fno-sitemap-map/SKILL.md`.

## Why

Operator asked for a second run to fill the Accounts Receivable gaps from the FNO.xlsx mapping.

## How

1. Opened customer **ACC-US-001** from the account hyperlink. Recorded **Miscellaneous details**, **Confirmation, delivery and invoicing on hold**, and **Invoice and delivery** sales tax fields. Did not change values.
2. Opened posted free text invoice **HSUS-000001**. Recorded header, lines, financial dimensions, **Posted sales tax** (`TaxTrans`), **Totals**, **Credit invoicing** (Cancel), and **New from template** (closed without OK). Did not click **Post**. **New** showed the required controls. **Save** was not used.
3. Opened customer payment **Lines** for not-posted **HSUS-000273** and posted **HSUS-000004**. **Settle transactions** was disabled on both.
4. Opened sales order **SO-000222** and recorded **Sell**, **Pick and pack**, and **Invoice** command names. Did not run confirm, picking list, packing slip, or invoice.
5. **New** on credit limit adjustments created empty **HSUS-000001**. **Lines** was recorded. **Post** was not clicked. The empty journal was deleted so the list returned to empty.

## Validation

| Check | Result |
| --- | --- |
| Hold field label and list recorded from the loaded customer form | PASS — **Confirmation, delivery and invoicing on hold** |
| Free-text header, lines, sales tax, totals, credit invoicing, new from template recorded from loaded pages | PASS |
| Payment **Lines** page recorded; settle dialog only if the button enabled | PASS — button disabled; dialog not invented |
| No post, confirm, or tax settlement **OK** | PASS |
| Empty credit-limit journal created for **Lines** removed | PASS — **HSUS-000001** deleted; not-posted list empty |
| New free-text invoice left behind | PASS — **Status** **Not posted** empty after leaving **New** |

## Workflow status

COMPLETE (skill/reference artifact; not a public slash command).

## Manual Effort Summary

One browser pass. Session was already signed in as HSUS. No Open DQ.

## Workflow Metrics Summary

not reported (ad-hoc skill maintenance).

## Open Items

- Running **Confirm now**, picking list, packing slip, or invoice on a sales order (TC002).
- **Post** on a free text invoice (TC003, TC010).
- **Settle transactions** dialog (TC004). The command is disabled without an open settlement line, and creating a line was out of scope.
- **OK** on **Settle and post sales tax** (TC006).
- Changing and saving the customer hold value (TC008, TC013).
- **Post** on a credit limit adjustment (TC009).
- The exact save message when a free text invoice has no customer account (TC019). Required controls are recorded.

## Next command

None. A later pass can open the remaining dialogs only with **Cancel**, still without posting.
