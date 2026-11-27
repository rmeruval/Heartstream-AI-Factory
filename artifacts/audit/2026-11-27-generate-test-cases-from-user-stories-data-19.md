# Agent Audit — /generate-test-cases-from-user-stories — data-19

| Field | Value |
|-------|-------|
| **Date** | 2026-11-27 |
| **Command / Agent** | /generate-test-cases-from-user-stories / test-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS. Approval gate BLOCKED. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/2026-11-27-msd-open-dq.json |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 0 |
| **Gate reason** | open_blocking DQ-TC-APPROVAL-001 |

## What

- Recorded the operator waiver of the four role gaps on user story 116767.
- Wrote 27 positive cases in `artifacts/intake/test_cases/2026-11-27_TestCases_data (19).xlsx`.
- Did not push Test Cases to Azure DevOps.

## Why

- `generation-gate` was clear after the waiver. Each stated acceptance criterion has one positive case.
- `DQ-TC-APPROVAL-001` withholds the upload.

## How

- Opportunity navigation uses the Sales Hub sitemap. Dictionary field names for user story 116917 come from sheet `9.Opportunity (Opportunity)` in `HS D365CE_Business_Data_Dictionary.xlsx`.
- `story_class` is blank. The workbook records `Story type not identified` for each story.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Shape status | PASS | `validate-msd-test-case-xlsx.py` critical 0 |
| Traceability | PASS | 27 cases |
| Immutable sources | PASS | `verify-immutable` |
| Open DQ gate | FAIL | exit 2, DQ-TC-APPROVAL-001 |

## Workflow status

`workflow_status: BLOCKED`

```
BLOCKED

Open Questions:
- DQ-TC-APPROVAL-001 Approve test-case package for ADO push?

Action Required:
Answer or waive the listed DQs.
```

| Field | Value |
|-------|-------|
| blocking_row_count | 1 |
| open_blocking_ids | DQ-TC-APPROVAL-001 |
| open_blocking_questions | Approve, Reject, or Review First |
| gate_reason | open_blocking |

Waived with operator message `Waive`: DQ-TC-GAP-001, DQ-TC-GAP-002, DQ-TC-GAP-003, DQ-TC-GAP-004.

## Manual Effort Summary

Copied from `artifacts/intake/user_stories/2026-11-27-generate-test-cases-from-user-stories-data-19-manual-effort-summary.md`.

```
Manual Effort Summary
---------------------

Stories Generated: 0

Clarification Activity
- Questions Raised: 4
- Questions Answered: 0
- Questions Waived: 4
- Decisions:
  - DQ-TC-GAP-001: Waive
  - DQ-TC-GAP-002: Waive
  - DQ-TC-GAP-003: Waive
  - DQ-TC-GAP-004: Waive

Review Activity
- Stories Requiring Review: 0
- Stories Reviewed: 0
- Review Status: Not required

Approval Activity
- Requested: Yes
- Decision: Reject
- Status: Open

Manual Triggers
- Generate Test Cases

Human Touchpoints
- Clarification Responses: 4
- Review Actions: 0
- Approval Actions: 1
- Total: 5

Workflow Status: BLOCKED
```

## Workflow Metrics Summary

Copied from `artifacts/metrics/2026-11-27-generate-test-cases-from-user-stories-5.md`.

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-11-27T09:41:21+00:00
End: 2026-11-27T10:16:02+00:00
Duration: 34m 41s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 4
- Blocking questions answered: 0

Human actions
- Review actions: 0
- Approval actions: 1
- Total human interventions: 5

Workflow Status: BLOCKED
```

## Open items

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-GAP-001 | requirement_gap | true | waived | Operator message: Waive |
| DQ-TC-GAP-002 | requirement_gap | true | waived | Operator message: Waive |
| DQ-TC-GAP-003 | requirement_gap | true | waived | Operator message: Waive |
| DQ-TC-GAP-004 | requirement_gap | true | waived | Operator message: Waive |
| DQ-TC-APPROVAL-001 | human_package_approval | true | open | Operator message: Reject. The row stays open and the upload did not run. |

## Next command

Not written. `workflow_status` is `BLOCKED`.
