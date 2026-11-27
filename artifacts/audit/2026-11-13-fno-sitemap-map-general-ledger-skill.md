# Audit — FNO sitemap General ledger merge

## What

Merged **General ledger** navigation into `.cursor/skills/fno-sitemap-map/` driven by **FNO.xlsx** sheet **General Ledger** (TC001–TC021): new `general-ledger-reference.md`, new `## Module: General ledger` in `SKILL.md`, FNO config `reference` list, and `ps-step-improviser` note for dual reference files.

## Why

Workshop GL Playwright steps need the same provenance pattern as Fixed assets: flyout labels, verified `mi`, columns, and action-pane commands without inventing controls.

## How

1. Parsed `FNO.xlsx` General Ledger actions for navigation targets and cross-module cases.
2. HSUS browser tour (2026-11-13): **Modules → General ledger** flyout inventory; opened **General journals**, **Exchange rate types**, **Currency exchange rates**, **Voucher transactions** via `mi=` URLs; expanded **More** on general journals.
3. Wrote reference + skill sections; updated `.cursor/config.yaml` FNO `reference` to a two-file list.
4. Follow-up HSUS pass: **General journals** **Lines** → **Journal voucher** (HSUS-000001 : GenJrn); **New** → **HSUS-000267**; documented FA-batch mixing on `LedgerJournalTable`; attempted `mi=` probes for remaining leaves (failed).

## Validation

| Check | Result |
| --- | --- |
| Verified `mi` only where URL loaded | PASS — LedgerJournalTable, ExchangeRateType, ExchangeRate, LedgerTransVoucher |
| FNO TC002–TC021 GL paths mapped to flyout sections | PASS — table in general-ledger-reference.md |
| Cross-module TC001, TC004, TC018–TC019 called out | PASS |
| Unopened leaves not given invented commands | PASS — partial list in reference |
| Config + improviser reference list | PASS |

## Workflow status

COMPLETE

## Manual Effort Summary

None (skill merge only).

## Workflow Metrics Summary

not reported

## Open Items

- **Main accounts**, **Financial dimensions**, **Periodic journals**, **Trial balance**, **Foreign currency revaluation**, **Accrual schemes**, **Process allocation request**, **Allocation journals**: flyout labels recorded; `mi` and action panes still pending (direct `mi=` probes failed on 2026-11-13 follow-up; use flyout or search navigation).
- **General journals** follow-up (2026-11-13): **Lines** and **New** clicked; **Journal voucher** line commands/columns recorded; **Validate**/**Post**/**Print** dialogs not captured on a empty dummy batch; **Delete** not confirmed.
- Optional cleanup in HSUS: user-created batches **HSUS-000266** / **HSUS-000267** (and **HSUS-000265** if still unposted) from exploration.
- Optional: settled capture JSON under `artifacts/intake/.pipeline/fno-tour-pages/` for opened GL pages.

## Next command

Use updated `fno-sitemap-map` when generating or executing FNO Playwright steps for GL cases from `FNO.xlsx`, or run a second tour pass to verify remaining `mi` values and button dialogs.
