# Audit — fno-sitemap-map AP partial dialogs pass 2

**Date:** 2026-11-13  
**Agent:** cursor agent (fno-sitemap-map skill maintenance)  
**Task:** Second HSUS browser pass for FNO.xlsx Accounts Payable gap dialogs/lines  

## What

Second pass on `heartstreamworkshop.operations.dynamics.com/?cmp=HSUS` for AP partial controls from pass 1. Updated:

- `.cursor/skills/fno-sitemap-map/accounts-payable-reference.md` — § partial dialogs pass 2, `mi` row **Output:VendAgingBalance**, FNO alignment rows, shrunk gap table  
- `.cursor/skills/fno-sitemap-map/SKILL.md` — AP pass 2 note, aging `mi`, payment journal lines  

## Why

Operator directed **AP pass 2** after GL pass 3; capture observed dialogs and journal line navigation for Playwright **PS** steps without posting or saving hold changes.

## How

Browser tour (cursor-ide-browser): `VendTable` (**Edit** → **On hold** → **Change vendor status**, **Escape**), `Output:VendAgingBalance` (**Cancel**), `LedgerJournalTable9` (batch **More**, **Vendor invoice journal** lines **More** overflow), `LedgerJournalTable5` (**Vendor payments** lines, **Payment proposal** / action search — proposal dialog not in tree). Browser unlocked at end.

## Validation

| Check | Result |
| --- | --- |
| Only observed labels recorded | PASS |
| Gap table reflects remaining partial areas | PASS |
| No invent beyond browser tree + prior GL print blocker pattern | PASS |

## Workflow status

COMPLETE (skill reference update; not a public slash command).

## Manual Effort Summary

None required for this artifact.

## Workflow Metrics Summary

Not reported (ad-hoc skill maintenance).

## Open Items

- **Settle transactions** on populated vendor lines (TC006/008)  
- **Create payment proposal** parameter dialog (TC008)  
- **Reverse** on posted **APInvoice** batch (TC005)  
- **Print** nested flyout / SSRS dialog on invoice/payment journals (TC019; same as GL TC008)  
- Vendor **New** detail, PO workflow, duplicate vendor, site warning (unchanged)  

## Next command

None (operator-driven). Continue FNO.xlsx next module, **AP pass 3** on remaining rows above, or Playwright step authoring from updated reference.
