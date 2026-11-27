# Agent Audit — generate-user-stories-from-transcript — finance-v4

| Field | Value |
|-------|-------|
| **Date** | 2026-10-23 |
| **Command / Agent** | generate-user-stories-from-transcript / business-analyst-agent + work-item-mapping-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Observe pass. Workshop scope, MSD365 entity, and CSV validators exit 0. Mapping matched 3 of 3. Azure DevOps push created 8 work items. |

## What

Wrote a new finance-v4 Excel and a separate INVEST scorecard from the 28 September 2026 general-ledger workshop. Marketing, the earlier finance workbook, finance-v2, and finance-v3 were not overwritten. Azure DevOps received Epic 1962, Features 1963, 1965, and 1967, User Stories 1964, 1966, and 1968, and Issue 1969.

## Why

The operator chose a new finance-v4 output set after the default working CSV already existed. `Feature-BPM.txt` now lists five topics.

## How

Output-path gate CLEAR on the `-finance-v4` paths. Intake-safety exit 0 on the transcript, minutes, pre-read, and Feature BPM. No separate prerequisite file: the pre-read is the scope authority (DQ-PREREQ-FIN-V4-001). Extraction used the five `Feature-BPM.txt` topics. `artifacts/work-items/SOW.json` is the Marketing annexure and was not the catalog (DQ-SOW-FIN-V4-001), so `validate-sow-coverage.py` was not run against it. A leading list number on a Feature BPM line is removed before the topic is used.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR (`-finance-v4`) | operator chose new |
| Intake safety | CLEAN | transcript, minutes, pre-read, Feature BPM |
| Workshop scope | PASS | 3 User Stories |
| MSD365 entity | PASS | Finance / Record to Report / General Ledger |
| CSV | PASS | 5 rows |
| Mapping | 3 matched, Annexure ID1 blank | `feature_topic` |
| INVEST | Pass 7.7, 7.2, 7.3 | separate CSV |
| Azure DevOps | Epic 1962; Features 1963, 1965, 1967; User Stories 1964, 1966, 1968; Issue 1969 | `artifacts/intake/2026-10-23-ado-push-result-finance-v4.json` |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-FIN-V4-001 | Monthly accrual and provision entries are manual, recurring, and posted for each company code. | transcript 1:11:15–1:11:55 and minutes section 5 | explicit |
| US-FIN-V4-002 | Journals are to be posted automatically after approval. | transcript 1:08:52 and minutes section 5 | explicit |
| US-FIN-V4-003 | Payroll processing is a manual journal prepared from the payroll reports. | transcript 1:11:05–1:11:13 | explicit |
| RISK-FIN-V4-001 | The financial-reporting hierarchy is not confirmed. | minutes Risk row; transcript 50:58 | explicit |

## Open items

- DQ-PREREQ-FIN-V4-001 — no separate prerequisite file.
- DQ-SOW-FIN-V4-001 — Marketing `SOW.json` was not the extraction catalog.
- DQ-AREA-FIN-V4-001 — Workshop area path `HeartStream\Finance\WS-02` is taken from the minutes session name.
- DQ-GL-FIN-V4-001 — basic GL decisions are outside the five Feature BPM topics and were not authored as User Stories.
- DQ-ALLOC-FIN-V4-001 — Ledger Allocation was not completed and has no implementable requirement.
- DQ-COST-FIN-V4-001 — Cost & Revenue Allocation was not discussed.
- DQ-PAY-FIN-V4-001 — payroll integration behavior was not stated. The manual journal was authored.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-23-user-stories-from-transcript-finance-v4.xlsx`.
