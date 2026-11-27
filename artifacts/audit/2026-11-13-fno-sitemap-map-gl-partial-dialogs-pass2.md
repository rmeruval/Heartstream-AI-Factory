# Audit — fno-sitemap-map GL partial dialogs pass 2

**Date:** 2026-11-13  
**Agent:** cursor agent (fno-sitemap-map skill maintenance)  
**Task:** Second HSUS browser pass for FNO.xlsx TC001–TC021 gap dialogs/lines only  

## What

Second pass on `heartstreamworkshop.operations.dynamics.com/?cmp=HSUS` for partial controls from the first GL alignment tour. Updated:

- `.cursor/skills/fno-sitemap-map/general-ledger-reference.md` — pass 2 section, TC002/004/010/015/018 rows, shrunk gap table, `LedgerTransPerJour` failed probe.
- `.cursor/skills/fno-sitemap-map/SKILL.md` — pass 2 note and remaining partial list.

## Why

Operator requested a focused second pass on dialogs/lines not opened in the full-alignment tour, closing error dialogs before further navigation.

## How

Browser tour (cursor-ide-browser): `DimensionDetails` (**Dimension values**), `TaxTable` (**Values** sub-page per earlier same-session capture), `LedgerJournalTable` (**Print** in **More** — dialog not captured), `LedgerJournalTable9` (**Vendor invoice journal** lines), `LedgerExchAdj` (run dialog **Cancel**), `LedgerTransPerJour` (error → **Close**).

## Validation

| Check | Result |
| --- | --- |
| Only observed labels recorded | PASS |
| Gap table reflects remaining partial areas | PASS |
| Invalid `mi` documented with close-before-continue rule | PASS |

## Workflow status

COMPLETE (skill reference update; not a public slash command).

## Manual Effort Summary

None required for this artifact.

## Workflow Metrics Summary

Not reported (ad-hoc skill maintenance).

## Open Items

- General journal **Print** dialog fields  
- **Reverse** on posted general journal batch (**More**)  
- Periodic **Retrieve** into general journal lines  
- **Functions → Ledger accruals** on invoice journal lines  
- FC revaluation **Reverse** on a history row  
- **Posted transactions by journal** — correct output `mi` / flyout path  
- TC014 duplicate account/offset validation message (read-only explore only)

## Next command

None (operator-driven). Continue Playwright step authoring from updated `general-ledger-reference.md`.
