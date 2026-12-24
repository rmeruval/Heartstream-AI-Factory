# Agent Audit — /generate-test-cases-from-user-stories — US-103823 Monitor financial performance

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.
> `workflow_status` is copied from the validation report. Do not infer it from shape PASS or FAIL.

| Field | Value |
|-------|-------|
| **Date** | 2026-12-23 |
| **Command / Agent** | /generate-test-cases-from-user-stories / orchestrator-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Intake-safety PASS. Extract PASS. Generation gate FAIL. Open DQ gate FAIL. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/US-103823_Monitor financial performance/2026-12-23-msd-open-dq.json |
| **Blocking open count** | 5 |
| **Non-blocking open count** | 1 |
| **Gate reason** | open_blocking. DQ-TC-GAP-001, DQ-TC-GAP-002, DQ-TC-GAP-003, DQ-TC-APP-001, DQ-TC-FEATURE-001. |

## What
- Converted the User Story workbook to a working CSV and scanned it CLEAN.
- Extracted one story, id 103823, title Monitor financial performance.
- Application profile resolve exited 2. Area Path is blank and the story cites no Application / ISV token.
- Design documents stayed unmatched because the application is unresolved.
- Requirement layer opened three blocking full-step gaps. No case JSON and no public workbook were written.
- Feature folder resolve exited 2. The workbook has no Feature title. Worksheet name is Sheet1.

## Why
- Convert `US-103823_Monitor financial performance.xlsx` into one Dynamics 365 test-case workbook.
- Full-step gaps withhold Act. Case JSON waits until those rows are answered or waived.

## How
- Loaded the command file, intake-safety skill, MSD rulebook, design-documents skill, and requirement-gap-analyzer.
- `scripts/intake-safety-scan.py`, `scripts/msd_test_case_xlsx.py extract-stories`, `scripts/resolve_d365_application_profile.py`, `scripts/resolve_design_documents.py`, `scripts/cursor_tc_requirement_layer.py prepare`, `generation-gate`, `verify-immutable`.
- `scripts/open-dq-gate.py` exit 2. `scripts/clarification_priority.py --blocked`.
- `scripts/manual_effort_summary.py` and `scripts/workflow_metrics.py finish --workflow-status BLOCKED`.

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | Workbook supplied | sources/workbooks/US-103823_Monitor financial performance.xlsx |
| Intake safety workbook CSV | PASS | exit 0, CLEAN |
| Extract stories | PASS | 1 story, locator present |
| Application profile | FAIL | exit 2, missing_application |
| Design documents | unmatched | application blank |
| Generation gate | FAIL | exit 2, GAP-001 GAP-002 GAP-003 |
| Immutable | PASS | source hashes unchanged |
| Open DQ gate | FAIL | exit 2 |
| Case JSON / workbook | not written | Act withheld |
| Scope allowlist | PASS | working files only under artifacts/intake/test_cases |

## Workflow status

`workflow_status: BLOCKED`

```
BLOCKED

Open Questions:
- DQ-TC-GAP-002 Which roles or permissions apply to "Reports are available in Financial reporting and Power BI with role-based access."?
- DQ-TC-GAP-003 Which items are on the agreed list named in this requirement?
- DQ-TC-APP-001 No cited application. Supply Area Path Node2 CRM, Finance, or SCM, an Application / ISV token, or --DualWrite.
- DQ-TC-GAP-001 Is "Budgeting feature" in scope for this story? The source states this outcome only when that condition is in scope.
- DQ-TC-103823-EXC-001 Story 103823 states reporting outcomes and does not state what the tester sees when a management report cannot be opened, refreshed, or compared. What does the business do when that reporting step fails?

Additional run mechanics exist and will be presented after business clarification is resolved.

Action Required:
Answer or waive the listed DQs.
```

| Field | Value |
|-------|-------|
| blocking_row_count | 5 |
| open_blocking_ids | DQ-TC-GAP-001, DQ-TC-GAP-002, DQ-TC-GAP-003, DQ-TC-APP-001, DQ-TC-FEATURE-001 |
| open_blocking_questions | Budgeting scope; role-based access roles; agreed KPI list; cited application; Feature name Sheet1 |
| gate_reason | open_blocking |

## Behavior provenance
| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-103823 | Monitor financial performance | US-103823_Monitor financial performance.xlsx#row-2 | explicit |
| GAP-001 | Budget comparison is stated only when Budgeting is in scope | AC-103823-02 | explicit |
| GAP-002 | Reports use role-based access and the roles are not named | AC-103823-03 | explicit |
| GAP-003 | Key KPIs are named with examples only | AC-103823-05 | explicit |

## Manual Effort Summary

Manual Effort Summary
---------------------

Stories Generated: 0

Clarification Activity
- Questions Raised: 5
- Questions Answered: 0
- Questions Waived: 0

Review Activity
- Stories Requiring Review: 0
- Stories Reviewed: 0
- Review Status: Not required

Approval Activity
- Requested: No
- Decision: (none)
- Status: Not requested

Manual Triggers
- Generate Test Cases

Human Touchpoints
- Clarification Responses: 0
- Review Actions: 0
- Approval Actions: 0
- Total: 0

Workflow Status: BLOCKED

## Workflow Metrics Summary

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-12-23T03:46:43+00:00
End: 2026-12-23T03:50:03+00:00
Duration: 3m 20s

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

## Open items
| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-GAP-001 | requirement_gap | true | open | Is "Budgeting feature" in scope for this story? The source states this outcome only when that condition is in scope. |
| DQ-TC-GAP-002 | requirement_gap | true | open | Which roles or permissions apply to "Reports are available in Financial reporting and Power BI with role-based access."? |
| DQ-TC-GAP-003 | requirement_gap | true | open | Which items are on the agreed list named in this requirement? |
| DQ-TC-APP-001 | missing_application | true | open | No cited application. Supply Area Path Node2 CRM, Finance, or SCM, an Application / ISV token, or --DualWrite. |
| DQ-TC-FEATURE-001 | missing_required_input | true | open | The workbook has no Feature title. Confirm this feature name, or give another: Sheet1 |
| DQ-TC-103823-EXC-001 | missing_exception_evidence | false | open | Story 103823 states reporting outcomes and does not state what the tester sees when a management report cannot be opened, refreshed, or compared. What does the business do when that reporting step fails? |

## Next command
Not announced. The run is BLOCKED.
