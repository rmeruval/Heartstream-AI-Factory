# Audit — F&O sitemap map — Accounts receivable dummy CRUD

Date: 2026-11-16
Agent: fno-sitemap-map
Task: dummy AR records and CRUD named in FNO.xlsx Accounts Receivable
Iteration: 1
Workflow status: COMPLETE

This is a skill artifact. It is not a public slash command.

## What

Created customer **C-000118** (**ZZ EXPLORE DUMMY**) and exercised the hold change and a new free text invoice for that customer. Recorded the results in `accounts-receivable-reference.md` and `SKILL.md`.

## Why

The operator asked to create dummy data where needed and to explore CRUD named in the Accounts Receivable test cases.

## How

Signed-in HSUS session at `heartstreamworkshop.operations.dynamics.com`. Company **HSUS**. No password typed. Existing lookup values only: customer group **50**, and main-account lookup rows that the page returned.

## Validation

- Customer form title **C-000118 : ZZ EXPLORE DUMMY** after **Save**.
- Hold **All** message: **Customer C-000118 is stopped for All.**
- Hold returned to **No** with **Record saved successfully**.
- Later new invoice accepted **C-000118** with no stopped warning.
- Line **Save** message: **Field 'Main account' must be filled in.** The list row was **Not posted** for **C-000118** until it was deleted after the mapping write.
- **Post** was not completed.
- After mapping, only the **Not posted** / **C-000118** invoice was marked. Confirmation: **Are you sure you want to delete all marked records?** **Yes** returned **Record deleted successfully**.
- Customer filter **Account** **C-000118** showed only **ZZ EXPLORE DUMMY**. The same confirmation and **Yes** returned **Record deleted successfully**. The filter then showed no customer. Workshop posted invoices were not marked.

## Workflow status

COMPLETE for the observations that loaded. Remaining FNO actions stay in the reference gap table.

## Manual Effort Summary

Operator approval was requested for **Post** on the dummy free text invoice. That click was not completed.

## Workflow Metrics Summary

Skill maintenance. No public-command metrics run.

## Open Items

- Free text **Post**, payment **Settle transactions** / **Validate** / **Post**, sales-order confirm / pick / pack / invoice, credit-limit line **Post**, template **New** / **Save**, setup **New** / **Save** on methods of payment, terms of payment, customer groups, and reason codes.
- Sales tax group lookup still returned no values.
- Sales-tax settlement **OK** was not used.

## Next command

None. The dummy customer and the not-posted free text invoice were deleted after the mapping write. Remaining AR actions were not run.
