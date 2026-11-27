# Agent Audit — generate-user-stories-from-transcript — finance-v2

| Field | Value |
|-------|-------|
| **Date** | 2026-10-23 |
| **Command / Agent** | generate-user-stories-from-transcript / business-analyst-agent + work-item-mapping-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Observe pass. Validators exit 0. Mapping matched 1 of 1. Azure DevOps push not run. |

## What

Wrote a new finance-v2 Excel and a separate INVEST scorecard from the 28 September 2026 general-ledger workshop. The earlier finance workbook and the Marketing workbooks were not overwritten. No work items were created in Azure DevOps.

## Why

The operator chose a new finance-v2 output set and then directed that this run must not push to Azure DevOps.

## How

Output-path gate CLEAR on the `-finance-v2` paths. Intake-safety exit 0 on the transcript, minutes, pre-read, and Feature BPM. No separate prerequisite file: the pre-read is the scope authority (DQ-PREREQ-FIN-V2-001). Extraction used the two `Feature-BPM.txt` topics. `artifacts/work-items/SOW.json` is the Marketing annexure and was not the catalog (DQ-SOW-FIN-V2-001). A leading list number on a Feature BPM line is removed before the topic is used, so `1)Accrual & Deferral Management` maps as Accrual & Deferral Management.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR (`-finance-v2`) | operator chose new |
| Intake safety | CLEAN | transcript, minutes, pre-read, Feature BPM |
| Workshop scope | PASS | 1 User Story |
| Feature BPM coverage | PASS | 2 topics |
| MSD365 entity | PASS | Finance / Record to Report / General Ledger |
| CSV | PASS | 3 rows |
| Mapping | 1 matched, Annexure ID1 blank | `feature_topic` |
| INVEST | Pass 7.7 | separate CSV |
| Mapper regression | 9 tests OK | `scripts/test_map_user_stories_to_sow.py` |
| Azure DevOps | not run | operator instruction |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-FIN-V2-001 | Monthly accrual and provision entries are manual, recurring, and posted for each company code. | transcript 1:11:15 and minutes section 5 | explicit |
| RISK-FIN-V2-001 | The financial-reporting hierarchy is not confirmed. | minutes Risk row; transcript 50:58 | explicit |

## Open items

- DQ-PREREQ-FIN-V2-001 — no separate prerequisite file.
- DQ-SOW-FIN-V2-001 — Marketing `SOW.json` was not the extraction catalog.
- DQ-AREA-FIN-V2-001 — Workshop area path `HeartStream\Finance\WS-02` is taken from the minutes session name.
- DQ-GL-FIN-V2-001 — basic GL decisions are outside the two Feature BPM topics and were not authored as User Stories.
- DQ-ALLOC-FIN-V2-001 — Ledger Allocation was not completed and has no implementable requirement.
- DQ-ADO-FIN-V2-001 — Azure DevOps push was not run, by operator instruction.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-23-user-stories-from-transcript-finance-v2.xlsx`.
