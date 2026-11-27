# Agent Audit — /generate-test-cases-from-user-stories — lead scoring

| Field | Value |
|-------|-------|
| **Date** | 2026-11-23 |
| **Command / Agent** | /generate-test-cases-from-user-stories / orchestrator-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS. Open DQ gate exit 2 |
| **Workflow status** | BLOCKED |
| **Open DQ register** | `artifacts/intake/test_cases/2026-11-23-msd-open-dq.json` |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 8 |
| **Gate reason** | open_blocking |

## What

Generated one Microsoft Dynamics test-case workbook from `67 - Lead Scoring & Qualification Business Process User Stories.csv`.

- Public workbook: `artifacts/intake/test_cases/2026-11-23-msd-user-story-test-cases.xlsx` (sheet `in`)
- 17 user stories, 50 test cases, 142 import rows
- Source stories, case rows, working CSV, extraction notes, validation report, clarification log, and link map are under `artifacts/intake/test_cases/2026-11-23-msd-*`

The Azure DevOps push did not run.

## Why

The operator invoked `/generate-test-cases-from-user-stories` for the Lead Scoring and Qualification user-story CSV.

## How

Output-path gate exit 0. Intake-safety exit 0. `extract-stories` wrote 17 groups. One case was authored for each stated acceptance-criterion branch. HTML numbered criteria in a single cell were split on the stated numbers. CRM steps use the Sales Hub sitemap where that sitemap names the control. ZINFI steps use the story words. `msd_test_case_xlsx.py write` wrote the workbook. `validate-msd-test-case-xlsx.py` shape status is PASS. `test_case_approval.py` opened `DQ-TC-APPROVAL-001`.

User Story ids come from the source `ID` column. No user-story push result contains these titles, so the link map is `artifacts/intake/test_cases/2026-11-23-msd-test-case-links.json`. No Feature title resolved, so no Feature id is on the map. The CSV Parent value was not treated as a Feature title.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | PASS | User Story CSV present. MSD rulebook Active |
| Intake safety | PASS | exit 0 |
| Output path | CLEAR | exit 0 before write |
| Shape status | PASS | critical 0 |
| Open DQ gate | FAIL | exit 2, `DQ-TC-APPROVAL-001` open |
| Scope allowlist | PASS | test-agent mode `from-user-story-excel` |

## Workflow status

`workflow_status: BLOCKED`

blocking_row_count: 1

open_blocking_ids: DQ-TC-APPROVAL-001

open_blocking_questions: Approve, Reject, or Review First for the test-case package. Each case maps to one User Story id. No parent Feature id resolved.

gate_reason: open_blocking

Action Required:
Answer or waive DQ-TC-APPROVAL-001.

## Manual Effort Summary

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

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-11-24T05:56:54+00:00
End: 2026-11-24T06:09:24+00:00
Duration: 12m 30s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 5
- Blocking questions answered: 0

Human actions
- Review actions: 0
- Approval actions: 0
- Total human interventions: 0

Workflow Status: BLOCKED
```

## Open Items

Blocking:

- `DQ-TC-APPROVAL-001` — Approve, Reject, or Review First.

Non-blocking:

- `DQ-MSDTC-OPT-001` — optional enrich inputs were not attached.
- `DQ-MSDTC-EX-110464`, `DQ-MSDTC-EX-110467`, `DQ-MSDTC-EX-110468`, `DQ-MSDTC-EX-110474`, `DQ-MSDTC-EX-110475`, `DQ-MSDTC-EX-110477`, `DQ-MSDTC-EX-119416` — those stories state no exception path.

## Next command

None. The push waits until `DQ-TC-APPROVAL-001` is answered Approve or waived.
