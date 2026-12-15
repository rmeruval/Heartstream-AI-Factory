# Agent Audit — /generate-test-cases-from-user-stories — Lead_Scoring

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.
> `workflow_status` is copied from the validation report. Do not infer it from shape PASS or FAIL.

| Field | Value |
|-------|-------|
| **Date** | 2026-12-12 |
| **Command / Agent** | /generate-test-cases-from-user-stories |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS on both workbooks. Critical 0. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/Lead_Scoring/2026-12-12-msd-open-dq.json |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 3 |
| **Gate reason** | open_blocking |

## What

- `Sprints/Sprint_1/Lead_Scoring/2026-12-12_TestCases_Lead_Scoring.xlsx` — 8 stories, 26 cases (7 Not Executed, 19 Blocked - Pending Clarification)
- `Sprints/Sprint_2/Lead_Scoring/2026-12-12_TestCases_Lead_Scoring.xlsx` — 7 stories, 37 cases (22 Not Executed, 15 Blocked - Pending Clarification)
- Case folders under each sprint feature folder: `test-case-details.md` and `manual-checks.md`
- Working rows `artifacts/intake/test_cases/Lead_Scoring/2026-12-12-msd-test-case-rows.json` (63 cases)
- Traceability workbook `artifacts/intake/test_cases/Lead_Scoring/2026-12-12-cursor-requirement-traceability.xlsx`
- Parent feature named on the CSV: 115273, 67 - Lead Scoring & Qualification. The approval link map has each User Story id. It has no Feature id because no user-story push result was supplied.

## Why

The operator asked for test cases from `Lead_Scoring.csv`, with the listed User Story ids in Sprint 1 and Sprint 2.

## How

Intake safety exit 0. Output-path gate CLEAR. Stories extracted. Requirement layer generation gate clear. One case per stated branch. Standard Dynamics 365 actions use the Sales Hub recipes and the 2026-11-17 CRM sitemap where the capture and Learn differ. Iteration 1 Observe found one precondition gap and four traceability mismatches. Those were corrected and both validators returned shape PASS. `verify-immutable` PASS. Azure DevOps push was not run.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | PASS | `Lead_Scoring.csv`, 15 stories |
| DoD checklist | BLOCKED at approval | Workbooks written. Push waiting. |
| Tests / evals | PASS | `validate-msd-test-case-xlsx.py` critical 0 on both workbooks |
| Shape status | PASS | Sprint 1 and Sprint 2 validation JSON |
| Open DQ gate | FAIL | exit 2 |
| Scope allowlist | PASS | Sprint feature folders and intake test_cases |
| Traceability | PASS | 63 cases |
| Immutable sources | PASS | `verify-immutable` |

## Workflow status

`workflow_status: BLOCKED`

### BLOCKED

```
BLOCKED

Open Questions:
- DQ-TC-APPROVAL-001 Approve test-case package for ADO push?

TC-110464-001: User Story 110464
TC-110464-002: User Story 110464
TC-110464-003: User Story 110464
TC-110464-004: User Story 110464
TC-110464-005: User Story 110464
TC-110464-006: User Story 110464
TC-110465-001: User Story 110465
TC-110465-002: User Story 110465
TC-110465-003: User Story 110465
TC-110465-004: User Story 110465
TC-110466-001: User Story 110466
TC-110466-002: User Story 110466
TC-110466-003: User Story 110466
TC-110466-004: User Story 110466
TC-110467-001: User Story 110467
TC-110467-002: User Story 110467
TC-110468-001: User Story 110468
TC-110468-002: User Story 110468
TC-110469-001: User Story 110469
TC-110469-002: User Story 110469
TC-110469-003: User Story 110469
TC-110470-001: User Story 110470
TC-110470-002: User Story 110470
TC-110470-003: User Story 110470
TC-110471-001: User Story 110471
TC-110471-002: User Story 110471
TC-110473-001: User Story 110473
TC-110473-002: User Story 110473
TC-110473-003: User Story 110473
TC-110473-004: User Story 110473
TC-110473-005: User Story 110473
TC-110473-006: User Story 110473
TC-110473-007: User Story 110473
TC-110473-008: User Story 110473
TC-110473-009: User Story 110473
TC-110473-010: User Story 110473
TC-110473-011: User Story 110473
TC-110473-012: User Story 110473
TC-110473-013: User Story 110473
TC-110473-014: User Story 110473
TC-110473-015: User Story 110473
TC-110473-016: User Story 110473
TC-110473-017: User Story 110473
TC-110473-018: User Story 110473
TC-110473-019: User Story 110473
TC-110475-001: User Story 110475
TC-110475-002: User Story 110475
TC-110475-003: User Story 110475
TC-110475-004: User Story 110475
TC-110475-005: User Story 110475
TC-110476-001: User Story 110476
TC-110476-002: User Story 110476
TC-110476-003: User Story 110476
TC-110476-004: User Story 110476
TC-110477-001: User Story 110477
TC-110477-002: User Story 110477
TC-110478-001: User Story 110478
TC-110479-001: User Story 110479
TC-110479-002: User Story 110479
TC-110479-003: User Story 110479
TC-110479-004: User Story 110479
TC-121020-001: User Story 121020
TC-121020-002: User Story 121020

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
| open_blocking_questions | Approve test-case package for ADO push? (63 cases, each linked to its User Story id) |
| gate_reason | open_blocking |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| TC-LEAD-NAV | Lead cases open from the Leads sitemap item | CRM sitemap capture 2026-11-17 | explicit |
| TC-LEAD-CREATE | New lead uses New, Topic, Last Name, then Save | OOB-LEAD-CREATE-001 and the lead form capture | explicit |
| TC-LEAD-QUALIFY | Qualify uses More commands, Process, Qualify, then Finish | 2026-11-17 capture; OOB-LEAD-QUALIFY-001 cited | derived |
| TC-LEAD-SHARE | Share uses the Learn share dialog | OOB-REC-SHARE-001; Share was not on the captured lead overflow | explicit |
| BR-001 | Authorized view is stated; unauthorized view is not | AC-110464-01 | derived |
| BR-002 | Authorized reactivation is stated; unauthorized reactivation is not | AC-110477-01 | derived |

## Open items

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-APPROVAL-001 | human_package_approval | true | open | Operator answer: Review First. The row stays open. Azure DevOps push is blocked. |
| DQ-TC-OOB-FIELDS-110479-NOTE | oob_fields_unconfirmed | false | open | Which fields are required on a Timeline note for TC-110479-001? |
| DQ-TC-OOB-RECIPE-110479-NOTE | oob_recipe_missing | false | open | Which desktop steps update a Timeline note for TC-110479-002? |
| DQ-TC-OOB-FIELDS-110479-TASK | oob_fields_unconfirmed | false | open | Which fields are required on a Timeline task for TC-110479-003? |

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
- Decision: Review First
- Status: Open

Manual Triggers
- Generate Test Cases

Human Touchpoints
- Clarification Responses: 0
- Review Actions: 1
- Approval Actions: 0
- Total: 1

Workflow Status: BLOCKED
```

## Workflow Metrics Summary

Source: `artifacts/metrics/2026-12-12-generate-test-cases-from-user-stories.md`

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-12-12T11:53:15+00:00
End: 2026-12-12T12:23:17+00:00
Duration: 30m 2s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 0
- Blocking questions answered: 0

Human actions
- Review actions: 1
- Approval actions: 0
- Total human interventions: 1

Workflow Status: BLOCKED
```

The validation report is the gate record: `blocking_row_count` 1, `open_blocking_ids` DQ-TC-APPROVAL-001, `gate_reason` open_blocking.
