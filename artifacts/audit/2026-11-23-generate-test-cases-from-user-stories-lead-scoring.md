# Agent Audit — /generate-test-cases-from-user-stories — lead scoring

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Command / Agent** | /generate-test-cases-from-user-stories / test-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS. Open DQ gate exit 2 |
| **Workflow status** | BLOCKED |
| **Open DQ register** | `artifacts/intake/test_cases/2026-11-23-msd-open-dq.json` |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 8 |
| **Gate reason** | open_blocking |

## What

test-agent mode `from-user-story-excel` wrote 50 functional test cases for 17 Lead Scoring and Qualification user stories. Public file: `artifacts/intake/test_cases/2026-11-23-msd-user-story-test-cases.xlsx`.

## Why

One stated acceptance-criterion branch is one test case. The source is the operator CSV.

## How

`extract-stories`, then case authoring from the story text and the CRM sitemap skill, then `msd_test_case_xlsx.py write`, then `validate-msd-test-case-xlsx.py`. No `TS` rows. No Playwright expander. No Azure DevOps create.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Shape status | PASS | critical 0, 50 cases, 17 scenarios |
| Acceptance coverage | PASS | each stated criterion has a case and is quoted in Description |
| Precondition coherence | PASS | local check critical 0 |
| Distinct outcomes | PASS | local check 0 findings |
| Open DQ gate | FAIL | exit 2 |

## Workflow status

`workflow_status: BLOCKED`

blocking_row_count: 1

open_blocking_ids: DQ-TC-APPROVAL-001

gate_reason: open_blocking

Action Required:
Answer or waive DQ-TC-APPROVAL-001.

## Manual Effort Summary

Copied from `artifacts/intake/user_stories/2026-11-23-generate-test-cases-from-user-stories-lead-scoring-manual-effort-summary.md`.

```
Manual Effort Summary
---------------------

Stories Generated: 0

Clarification Activity
- Questions Raised: 0
- Questions Answered: 0
- Questions Waived: 0

Review Activity
- Stories Requiring Review: 0
- Stories Reviewed: 0
- Review Status: Not required

Approval Activity
- Requested: Yes
- Decision: (none)
- Status: Requested

Manual Triggers
- Generate Test Cases

Human Touchpoints
- Clarification Responses: 0
- Review Actions: 0
- Approval Actions: 0
- Total: 0

Workflow Status: BLOCKED
```

## Workflow Metrics Summary

Copied from `artifacts/metrics/2026-11-23-generate-test-cases-from-user-stories-5.md`.

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-11-23T11:13:57+00:00
End: 2026-11-23T11:32:20+00:00
Duration: 18m 23s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 0
- Blocking questions answered: 0

Human actions
- Review actions: 0
- Approval actions: 0
- Total human interventions: 0

Workflow Status: BLOCKED
```

## Open Items

`DQ-TC-APPROVAL-001` is open. Eight non-blocking rows are in the register: one missing optional input, and seven stories with no stated exception.

## Next command

None until `DQ-TC-APPROVAL-001` is answered Approve or waived.
