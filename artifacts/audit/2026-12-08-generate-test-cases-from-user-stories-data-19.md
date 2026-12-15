# Agent Audit — /generate-test-cases-from-user-stories — data (19)

| Field | Value |
|-------|-------|
| **Date** | 2026-12-08 |
| **Command / Agent** | /generate-test-cases-from-user-stories |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS, critical 0. Open DQ gate FAIL. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/data (19)/2026-12-08-msd-open-dq.json |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 1 |
| **Gate reason** | open_blocking |

## What
- Wrote `Sprints/Sprint_1/data (19)/2026-12-08_TestCases_data (19).xlsx`: 23 cases, 5 scenarios, 158 import rows.
- Traceability workbook: `artifacts/intake/test_cases/data (19)/2026-12-08-cursor-requirement-traceability.xlsx`.

## Why
- Operator request: `/generate-test-cases-from-user-stories` on `data (19).csv`.
- The workbook is written. The Azure DevOps push waits for `DQ-TC-APPROVAL-001`.

## How
- test-agent mode `from-user-story-excel`. Application `CRM / Sales` from the answered `DQ-TC-APP-001`. Pretest Test Data copied after the operator answer `approve` on `DQ-TC-DATA-001`.
- `scripts/validate-msd-test-case-xlsx.py` shape PASS. `scripts/test_case_approval.py` opened package approval and did not record an answer.

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | PASS | CSV and MSD rulebook |
| DoD checklist | BLOCKED | Workbook exists. Push not run. |
| Shape status | PASS | critical 0 |
| Open DQ gate | FAIL | exit 2, `DQ-TC-APPROVAL-001` |

## Workflow status

`workflow_status: BLOCKED`

### BLOCKED

```
BLOCKED

Open Questions:
- DQ-TC-APPROVAL-001 Approve test-case package for ADO push? Reply Approve, Reject, or Review First.

Action Required:
Answer or waive the listed DQs.
```

| Field | Value |
|-------|-------|
| blocking_row_count | 1 |
| open_blocking_ids | DQ-TC-APPROVAL-001 |
| open_blocking_questions | Approve test-case package for ADO push? |
| gate_reason | open_blocking |

## Open items

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-APP-001 | missing_application | true | answered | Applicatio -CRM / --sales. Application / ISV stored as CRM / Sales. |
| DQ-TC-DATA-001 | pretest_data_confirmation | true | answered | Operator: approve. |
| DQ-TC-OOB-001 | oob_fields_unconfirmed | false | open | Timeline activity fields for story 116937 are unconfirmed. |
| DQ-TC-APPROVAL-001 | human_package_approval | true | open | Approve, Reject, or Review First. |

## Manual Effort Summary

See `artifacts/intake/test_cases/data (19)/2026-12-08-manual-effort.md`. Workflow Status: BLOCKED. Questions Raised: 2. Questions Answered: 2. Approval Status: Requested.

## Workflow Metrics Summary

See `artifacts/metrics/2026-12-08-generate-test-cases-from-user-stories.md`. Workflow Status: BLOCKED. Duration 40m 3s. Model and token counts: not reported.
