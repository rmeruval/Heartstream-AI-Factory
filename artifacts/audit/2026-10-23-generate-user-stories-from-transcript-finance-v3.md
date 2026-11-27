# Agent Audit — generate-user-stories-from-transcript — finance-v3

| Field | Value |
|-------|-------|
| **Date** | 2026-10-23 |
| **Command / Agent** | generate-user-stories-from-transcript / business-analyst-agent + work-item-mapping-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Observe pass. Workshop scope, MSD365 entity, and CSV validators exit 0. Mapping matched 1 of 1. Azure DevOps push created 4 work items. |

## What

Wrote a new finance-v3 Excel and a separate INVEST scorecard from the 28 September 2026 general-ledger workshop. Marketing, the earlier finance workbook, and finance-v2 were not overwritten. Azure DevOps received Epic 1958, Feature 1959, User Story 1960, and Issue 1961.

## Why

The operator chose a new finance-v3 output set after the default working CSV was already the Marketing workshop.

## How

Output-path gate CLEAR on the `-finance-v3` paths. Intake-safety exit 0 on the transcript, minutes, pre-read, and Feature BPM. No separate prerequisite file: the pre-read is the scope authority (DQ-PREREQ-FIN-V3-001). Extraction used the two `Feature-BPM.txt` topics. `artifacts/work-items/SOW.json` is the Marketing annexure and was not the catalog (DQ-SOW-FIN-V3-001), so `validate-sow-coverage.py` was not run against it. A leading list number on a Feature BPM line is removed before the topic is used.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR (`-finance-v3`) | operator chose new |
| Intake safety | CLEAN | transcript, minutes, pre-read, Feature BPM |
| Workshop scope | PASS | 1 User Story |
| MSD365 entity | PASS | Finance / Record to Report / General Ledger |
| CSV | PASS | 3 rows |
| Mapping | 1 matched, Annexure ID1 blank | `feature_topic` |
| INVEST | Pass 7.7 | separate CSV |
| Azure DevOps | Epic 1958, Feature 1959, User Story 1960, Issue 1961 | `artifacts/intake/2026-10-23-ado-push-result-finance-v3.json` |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-FIN-V3-001 | Monthly accrual and provision entries are manual, recurring, and posted for each company code. | transcript 1:11:15–1:11:55 and minutes section 5 | explicit |
| RISK-FIN-V3-001 | The financial-reporting hierarchy is not confirmed. | minutes Risk row; transcript 50:58 | explicit |

## Open items

- DQ-PREREQ-FIN-V3-001 — no separate prerequisite file.
- DQ-SOW-FIN-V3-001 — Marketing `SOW.json` was not the extraction catalog.
- DQ-AREA-FIN-V3-001 — Workshop area path `HeartStream\Finance\WS-02` is taken from the minutes session name.
- DQ-GL-FIN-V3-001 — basic GL decisions are outside the two Feature BPM topics and were not authored as User Stories.
- DQ-ALLOC-FIN-V3-001 — Ledger Allocation was not completed and has no implementable requirement.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-23-user-stories-from-transcript-finance-v3.xlsx`.
