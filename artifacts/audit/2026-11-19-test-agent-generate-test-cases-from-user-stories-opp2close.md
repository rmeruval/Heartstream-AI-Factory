# Agent Audit — test-agent — generate-test-cases-from-user-stories (OPP2CLOSE)

| Field | Value |
|-------|-------|
| **Date** | 2026-11-19 |
| **Command / Agent** | test-agent / from-user-story-excel |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS, critical 0 |
| **Workflow status** | COMPLETE |
| **Open DQ register** | `artifacts/intake/test_cases/2026-11-19-OPP2CLOSE-test-cases-open-dq.json` |
| **Blocking open count** | 0 |
| **Non-blocking open count** | 4 |
| **Gate reason** | clear |

## What

19 cases in `artifacts/intake/test_cases/2026-11-19-OPP2CLOSE-test-cases.xlsx`. One scenario per user story. Eight stories also have the constraint stated on that story. Azure DevOps Test Cases 2525–2543 were created after `DQ-TC-APPROVAL-001` was waived.

## Why

`/generate-test-cases-from-user-stories` for the BPM 14 Opportunity-to-Close user-story CSV. The operator waived the package approval.

## How

Extracted stories with `scripts/msd_test_case_xlsx.py extract-stories`. Authored positive and exception cases from the acceptance criteria. Wrote `TS` steps from the CRM sitemap skill. `scripts/msd_test_case_xlsx.py write` produced the workbook. `scripts/validate-msd-test-case-xlsx.py` returned shape PASS. `scripts/push-test-cases-to-ado.py` created Test Cases 2525–2543. The CSV User Story ids are not work items in Heartstream_agile, so the relation add failed and the created cases have no User Story link.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Validator shape | PASS | critical 0 |
| Open DQ gate | PASS | exit 0; `DQ-TC-APPROVAL-001` waived |
| ADO push | Created | 2525–2543; relations not attached |

## Workflow status

`workflow_status: COMPLETE`

## Open items

`DQ-TC-APPROVAL-001` is waived. Non-blocking rows: `DQ-TC-EXC-006`, `DQ-TC-EXC-009`, `DQ-TC-EXC-011`, `DQ-TC-ENRICH-001`.

## Next command

Review `artifacts/intake/test_cases/2026-11-19-OPP2CLOSE-test-cases.xlsx`.
