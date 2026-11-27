# Audit — fno-sitemap-map AP partial dialogs pass 3

**Date:** 2026-11-13  
**Agent:** cursor agent (fno-sitemap-map skill maintenance)  
**Task:** Third HSUS browser pass for settle / payment proposal / print / reverse (FNO.xlsx AP TC005/006/008/019)

## What

Third pass on `heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`. Updated:

- `.cursor/skills/fno-sitemap-map/accounts-payable-reference.md` — § partial dialogs pass 3, FNO alignment notes, gap tables
- `.cursor/skills/fno-sitemap-map/SKILL.md` — AP pass 3 note

## Why

Operator directed **AP pass 3** on remaining pass-2 gaps: **Settle transactions**, **Create payment proposal**, **Print**, **Reverse** on posted invoice journal, with explicit reasoning when not capturable.

## How

Browser tour (cursor-ide-browser):

- `LedgerJournalTable5` — **Vendor payments** lines; action search **Create payment proposal** → full **Vendor payment proposal** dialog (**Cancel**); **Settle transactions** disabled on toured lines
- `LedgerJournalTable9` — **Show** = **Posted**; posted **APInvoice** **HSUS-000005**; batch **More** (no **Reverse**); action search **Reverse** (no hits); action search **Invoice journal Print** → **Print journal** dialog (**Cancel**)

No post, proposal **OK**, print **OK**, or reverse commit.

## Validation

| Check | Result |
| --- | --- |
| Proposal + invoice print fields observed in tree | PASS |
| Gaps documented with environment-specific reasoning | PASS |
| No invented labels beyond browser snapshot | PASS |

## Workflow status

COMPLETE (skill reference update; not a public slash command).

## Manual Effort Summary

None required for this artifact.

## Workflow Metrics Summary

Not reported (ad-hoc skill maintenance).

## Open Items

- **Settle transactions** dialog (enabled line with open vendor balance)
- **Reverse** posted AP invoice (TC005) — batch and action-search paths tried; line-level or alternate AP path TBD
- **Vendor payment journal Print** (and related print actions) parameter dialogs
- Pass 2 items unchanged: vendor **New** detail, PO workflow, duplicate vendor, site warning

## Next command

None (operator-driven). Playwright **PS** authoring from updated reference, or manual follow-up on settle/reverse with known voucher rows.
