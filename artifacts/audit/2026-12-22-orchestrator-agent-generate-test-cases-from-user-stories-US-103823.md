# Agent Audit — /generate-test-cases-from-user-stories — US-103823 Monitor financial performance

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.
> `workflow_status` is copied from the validation report. Do not infer it from shape PASS or FAIL.

| Field | Value |
|-------|-------|
| **Date** | 2026-12-22 |
| **Command / Agent** | /generate-test-cases-from-user-stories / orchestrator-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS. Traceability PASS. Immutable PASS. Open DQ gate FAIL. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/US-103823_Monitor financial performance/2026-12-22-msd-open-dq.json |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 12 |
| **Gate reason** | open_blocking. DQ-TC-APPROVAL-001. |

## What
- Recorded operator answer `skip the flagged lines` on `DQ-TC-SAFETY-001`.
- Skipped flagged FNO SDD extract lines. Redacted extract `artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt` scanned CLEAN. Original SDD docx unchanged.
- Attached the redacted FNO SDD. FDD unmatched, GAP-002 non-blocking.
- Authored 8 blocked cases for story 103823. No FNO recipe matched. Security Role stays Not Confirmed.
- Wrote `C:\Users\314653\Documents\test-suite-heartstream\Sprints\Sprint_1\Sheet1\2026-12-22_TestCases_Sheet1.xlsx`.
- Wrote companion `C:\Users\314653\Documents\test-suite-heartstream\Sprints\Sprint_1\Sheet1\2026-12-22_FunctionalTestCases_Sheet1.xlsx`.
- Packed case folders `Sprints/Sprint_1/Sheet1/103823/TC-103823-001` through `TC-103823-008`.
- `scripts/test_case_approval.py` opened blocking `DQ-TC-APPROVAL-001`. Parent Feature id unresolved. `DQ-TC-LINK-001` was not opened.
- Did not push Azure DevOps. Did not push the test-suite remote. Clone remains on branch `fno`.

## Why
- Operator skipped the flagged SDD extract lines so Act could continue.
- After validator PASS the command asks whether to push Sprints and Business_Sub_Process to branch `fno`, then stops for package approval. Silence is not yes.

## How
- Loaded the command file, intake-safety skill, design-documents skill, FNO recipes, and FNO sitemap.
- Requirement layer, case authoring, workbook write, companion, pack-cases, MSD validator, traceability, immutable check.
- `scripts/test_case_approval.py`, `scripts/open-dq-gate.py` exit 2, `scripts/clarification_priority.py --blocked`.
- `scripts/manual_effort_summary.py` and `scripts/workflow_metrics.py finish --workflow-status BLOCKED`.

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | Yes | workbook, FNO, Sheet1, redacted SDD |
| Feature folder | PASS | Sheet1 |
| Intake safety workbook CSV | PASS | earlier exit 0 |
| Intake safety redacted SDD extract | PASS | CLEAN |
| MSD validator shape | PASS | critical 0 |
| Traceability | PASS | 8 cases |
| Immutable | PASS | |
| Open DQ gate | FAIL | exit 2, DQ-TC-APPROVAL-001 |
| Scope allowlist | PASS | public files in clone Sheet1 |

## Workflow status

`workflow_status: BLOCKED`

```
BLOCKED

Open Questions:
- DQ-TC-103823-ROLE-001 GAP-001 was waived. Which Dynamics 365 security role should the tester use for story 103823? Security Role stays Not Confirmed. See Q-103823-01.
- DQ-TC-103823-FDD-001 GAP-002 remains open and non-blocking. No functional design document in inputs/design/FNO/FDD matches story 103823.
- DQ-TC-103823-BUDGET-001 Is the Budgeting feature in scope for story 103823, so that actual vs budget comparisons are available? The story states the comparison only when Budgeting is in scope. SDD section 14 says Budgeting is in scope. The SDD section 15 introduction says Budgeting is out of scope.
- DQ-TC-103823-KPI-001 Which key KPIs has Heartstream Finance agreed to include on the management reports for story 103823? The criterion names examples only: gross margin %, subscription vs device revenue.
- DQ-TC-APPROVAL-001 Approve test-case package for ADO push?

TC-103823-001: User Story 103823
TC-103823-002: User Story 103823
TC-103823-003: User Story 103823
TC-103823-004: User Story 103823
TC-103823-005: User Story 103823
TC-103823-006: User Story 103823
TC-103823-007: User Story 103823
TC-103823-008: User Story 103823

- Approve
- Reject
- Review First
- DQ-TC-103823-EXC-001 Story 103823 states reporting outcomes and does not state what the tester sees when a management report cannot be opened, refreshed, or compared. What does the business do when that reporting step fails?

Additional run mechanics exist and will be presented after business clarification is resolved.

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
| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-103823 | Monitor financial performance | US-103823_Monitor financial performance.xlsx#row-2 | explicit |
| TC-FEATURE | Feature folder name Sheet1 | operator: Sheet1 | explicit |
| TC-APP | Application FNO | operator: FNO | explicit |
| TC-SAFETY | Flagged SDD extract lines skipped | operator: skip the flagged lines | explicit |
| TC-103823-008 | SDD rules not stated by this story stay untested | artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt | derived |

## Manual Effort Summary

Manual Effort Summary
---------------------

Stories Generated: 0

Clarification Activity
- Questions Raised: 5
- Questions Answered: 5
- Questions Waived: 0
- Decisions:
  - DQ-TC-APP-001: FNO
  - DQ-TC-FEATURE-001: Sheet1
  - DQ-TC-CONTENT-001: No need of stash or save somewhere. Switch to fno branch without affecting the remote
  - DQ-TC-CONTENT-002: yes. can be deleted
  - DQ-TC-SAFETY-001: skip the flagged lines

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
- Clarification Responses: 5
- Review Actions: 0
- Approval Actions: 0
- Total: 5

Workflow Status: BLOCKED

## Workflow Metrics Summary

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-12-22T16:50:16+00:00
End: 2026-12-22T17:39:56+00:00
Duration: 49m 40s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 5
- Blocking questions answered: 5

Human actions
- Review actions: 0
- Approval actions: 0
- Total human interventions: 5

Workflow Status: BLOCKED
```

## Open items
| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-APP-001 | missing_application | true | answered | FNO |
| DQ-TC-FEATURE-001 | missing_required_input | true | answered | Sheet1 |
| DQ-TC-GAP-001 | requirement_gap | false | waived | Waive |
| DQ-TC-CONTENT-001 | scope_boundary | true | answered | Switch to fno without affecting the remote |
| DQ-TC-CONTENT-002 | scope_boundary | true | answered | yes. can be deleted |
| DQ-TC-SAFETY-001 | intake_safety | true | answered | skip the flagged lines |
| DQ-TC-103823-ROLE-001 | requirement_gap | false | open | Which Dynamics 365 security role should the tester use for story 103823? |
| DQ-TC-103823-BUDGET-001 | requirement_gap | false | open | Is the Budgeting feature in scope for story 103823? |
| DQ-TC-103823-KPI-001 | uncited_term | false | open | Which key KPIs has Heartstream Finance agreed to include? |
| DQ-TC-103823-OOB-001 | oob_recipe_missing | false | open | No FNO recipe matches viewing management P&L reports. |
| DQ-TC-103823-OOB-002 | oob_recipe_missing | false | open | No FNO recipe matches comparing actual results with the prior period. |
| DQ-TC-103823-OOB-003 | oob_recipe_missing | false | open | No FNO recipe matches comparing actual results with budget. |
| DQ-TC-103823-OOB-004 | oob_recipe_missing | false | open | No FNO recipe matches opening Financial reporting. |
| DQ-TC-103823-OOB-005 | oob_recipe_missing | false | open | No FNO recipe matches opening Power BI. |
| DQ-TC-103823-OOB-006 | oob_recipe_missing | false | open | No FNO recipe matches refreshing reports after period close. |
| DQ-TC-103823-OOB-007 | oob_recipe_missing | false | open | No FNO recipe matches viewing key KPIs. |
| DQ-TC-103823-EXC-001 | missing_exception_evidence | false | open | What does the business do when a reporting step fails? |
| DQ-TC-103823-FDD-001 | missing_optional_input | false | open | No FNO FDD matches story 103823. |
| DQ-TC-APPROVAL-001 | human_package_approval | true | open | Approve test-case package for ADO push? |

## Next command
Not announced. The run is BLOCKED.
