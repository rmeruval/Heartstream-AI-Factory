# FNO sitemap map — FNO.xlsx General Ledger full alignment (TC001–TC021)

## What

HSUS browser tour and skill update mapping **every** row on `FNO.xlsx` sheet **General Ledger** (TC001–TC021) to module paths, verified `mi` values, and observed commands. Updated `.cursor/skills/fno-sitemap-map/general-ledger-reference.md` and `.cursor/skills/fno-sitemap-map/SKILL.md`.

## Why

Operator requested cross-module exploration and end-to-end alignment with all General Ledger workshop test cases, not only General ledger flyout leaves.

## How

1. Loaded TC actions from `FNO.xlsx` sheet **General Ledger**.
2. Signed-in HSUS session: direct `mi=` navigation where flyout clicks had failed, Atlas/Microsoft naming for trial balance (`LedgerTrialBalanceListPage`), FC revaluation (`LedgerExchAdj`), process allocation (`Action:LedgerAllocationRequest`), allocation journals (`LedgerJournalTable_Allocation`).
3. Cross-module: `OMLegalEntities`, `TaxTable`, `LedgerJournalTable9`.
4. Merged with prior captures: `LedgerJournalTable`, `ExchangeRateType`, `ExchangeRate`, `LedgerTransVoucher`, journal voucher lines.

## Validation

| Check | Result |
| --- | --- |
| 21 FNO cases have HSUS navigation row | PASS — table in general-ledger-reference.md |
| Verified `mi` only where URL loaded | PASS — 17 menu/dialog pages + general journal subflows |
| No invented controls | PASS — gaps listed as partial |
| Config FNO `reference` still includes general-ledger-reference.md | PASS — unchanged |

## Workflow status

COMPLETE (skill/reference artifact; not a public slash command).

## Manual Effort Summary

One browser tour pass; no Open DQ.

## Workflow Metrics Summary

not reported (ad-hoc skill maintenance).

## Open Items

- Dialog/report paths: journal **Print**, **Reverse**, periodic **retrieve**, **Ledger accruals** on invoice lines, FC revaluation run/reverse, **Posted transactions by journal** output `mi`, dimension **values**, tax **Calculation** value rows.

## Next command

Use `/generate-test-cases-from-user-stories` or `/execute-test-steps-playwright` with FNO application flag when PS rows should cite these `mi` values.
