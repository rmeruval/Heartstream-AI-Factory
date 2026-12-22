# Agent Audit — orchestrator-agent — /generate-test-cases-from-user-stories

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.
> `workflow_status` is copied from the validation report. Do not infer it from shape PASS or FAIL.

| Field | Value |
|-------|-------|
| **Date** | 2026-12-12 |
| **Command / Agent** | orchestrator-agent /generate-test-cases-from-user-stories |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS on both workbooks. Critical 0. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/Lead_Scoring/2026-12-12-msd-open-dq.json |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 3 |
| **Gate reason** | open_blocking |

## What

Routed `/generate-test-cases-from-user-stories` for `Lead_Scoring.csv`. The operator split the 15 stories into Sprint 1 and Sprint 2. Public workbooks:

- `Sprints/Sprint_1/Lead_Scoring/2026-12-12_TestCases_Lead_Scoring.xlsx` (26 cases)
- `Sprints/Sprint_2/Lead_Scoring/2026-12-12_TestCases_Lead_Scoring.xlsx` (37 cases)

Primary procedure: test-agent mode `from-user-story-excel`. Command audit: `artifacts/audit/2026-12-12-generate-test-cases-from-user-stories-Lead_Scoring.md`.

## Why

The operator asked for Microsoft Dynamics test cases from `Lead_Scoring.csv` for the listed Sprint 1 and Sprint 2 User Story ids.

## How

Intake safety, extract, requirement layer, case authoring, workbook write, MSD validation, traceability, immutable check, case packs, then `scripts/test_case_approval.py`. The approval row is open. No Azure DevOps push.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | PASS | `Lead_Scoring.csv` |
| DoD checklist | BLOCKED at approval | Both workbooks exist |
| Tests / evals | PASS | shape critical 0 |
| Shape status | PASS | both validation reports |
| Open DQ gate | FAIL | exit 2 |
| Scope allowlist | PASS | Sprint_1 and Sprint_2 Lead_Scoring folders |

## Workflow status

`workflow_status: BLOCKED`

### BLOCKED

```
BLOCKED

Open Questions:
- DQ-TC-APPROVAL-001 Approve test-case package for ADO push?

See the case list on `artifacts/intake/test_cases/Lead_Scoring/2026-12-12-msd-open-dq.json` and in `artifacts/audit/2026-12-12-generate-test-cases-from-user-stories-Lead_Scoring.md`.

- Approve
- Reject
- Review First

Action Required:
Answer or waive the listed DQs.
```

| Field | Value |
|-------|-------|
| blocking_row_count | 1 |
| open_blocking_ids | DQ-TC-APPROVAL-001 |
| open_blocking_questions | Approve test-case package for ADO push? |
| gate_reason | open_blocking |

## Behavior provenance

See the command audit. No behavior was added in the orchestrator pass.

## Open items

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-APPROVAL-001 | human_package_approval | true | open | Operator answer: Review First. The row stays open. Azure DevOps push is blocked. |
| DQ-TC-OOB-FIELDS-110479-NOTE | oob_fields_unconfirmed | false | open | Timeline note fields for TC-110479-001 |
| DQ-TC-OOB-RECIPE-110479-NOTE | oob_recipe_missing | false | open | Desktop note update for TC-110479-002 |
| DQ-TC-OOB-FIELDS-110479-TASK | oob_fields_unconfirmed | false | open | Timeline task fields for TC-110479-003 |

## Manual Effort Summary

Copied from `artifacts/intake/test_cases/Lead_Scoring/2026-12-12-manual-effort.md`. Approval requested. Decision Review First. Status Open. Review actions 1. Workflow Status BLOCKED.

## Workflow Metrics Summary

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-12-22T05:58:30+00:00
End: 2026-12-22T06:00:04+00:00
Duration: 1m 34s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 1
- Blocking questions answered: 0

Human actions
- Review actions: 0
- Approval actions: 0
- Total human interventions: 0

Workflow Status: BLOCKED
```
