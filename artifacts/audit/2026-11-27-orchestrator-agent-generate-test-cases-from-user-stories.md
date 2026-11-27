# Agent Audit — /generate-test-cases-from-user-stories — lead-scoring

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.
> `workflow_status` is copied from the Open DQ gate. Shape validation was not run.

| Field | Value |
|-------|-------|
| **Date** | 2026-11-27 |
| **Command / Agent** | /generate-test-cases-from-user-stories / orchestrator-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Requirement layer generation gate exit 2. MSD workbook not written. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/2026-11-27-msd-open-dq.json |
| **Blocking open count** | 13 |
| **Non-blocking open count** | 0 |
| **Gate reason** | Open requirement_gap rows DQ-TC-GAP-001 through DQ-TC-GAP-013. generation-gate exit 2. |

## What
- Read Azure DevOps Feature 115273, title `67 - Lead Scoring & Qualification`, organization Heartstream, project Day 2. The supplied phrase did not match a Feature title. The Feature whose title is `67 - Lead Scoring & Qualification` was used.
- Wrote `inputs/67 - Lead Scoring & Qualification/67 - Lead Scoring & Qualification.xlsx` (15 User Stories).
- Intake-safety on `artifacts/intake/.pipeline/2026-11-27-lead-scoring-user-stories.csv` exited 0.
- Output-path gate on the 2026-11-27 test-case paths exited 0 (CLEAR).
- Wrote `artifacts/intake/test_cases/2026-11-27-msd-source-stories.json` (15 stories).
- Wrote the requirement corpus, gap register, clarification register, derived-rule register, input manifest, and Open DQ register. No case JSON and no test-case workbook.

## Why
- Operator request: `/generate-test-cases-from-user-stories` for Feature 67 - Lead scoring & Qualification Business process.

## How
- Command `.cursor/commands/generate-test-cases-from-user-stories.md`, test-agent mode `from-user-story-excel`, skills `intake-safety` and `msd-test-cases-from-user-stories`.
- `scripts/extract-ado-feature-stories.py --feature-id 115273 --project "Day 2" --org Heartstream`
- `scripts/output-path-gate.py --check` on the dated test-case paths
- `scripts/intake-safety-scan.py` on the pipeline CSV
- `scripts/msd_test_case_xlsx.py extract-stories`
- `scripts/cursor_tc_requirement_layer.py prepare` (exit 2)
- `scripts/clarification_priority.py --blocked`
- `scripts/open-dq-gate.py` exit 2
- `scripts/manual_effort_summary.py`
- `scripts/workflow_metrics.py finish --workflow-status BLOCKED`

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | PASS | Feature 115273, 15 stories |
| DoD checklist | BLOCKED | Gaps open before case JSON |
| Tests / evals | SKIP | Workbook not written |
| Shape status | SKIP | `validate-msd-test-case-xlsx.py` not run |
| Open DQ gate | FAIL | exit 2 |
| Scope allowlist | PASS | Artifacts under `artifacts/intake/**` and `artifacts/audit/**` |

## Workflow status

`workflow_status: BLOCKED`

### BLOCKED

```
BLOCKED

Open Questions:
- DQ-TC-GAP-001 Which fields are mandatory before qualification?
- DQ-TC-GAP-002 What should the tester observe when the record is blocked?
- DQ-TC-GAP-003 What should occur when a duplicate entry is detected?
- DQ-TC-GAP-004 Which status values are mapped?
- DQ-TC-GAP-005 What weighting determines lead priority?
- DQ-TC-GAP-006 Which roles can view, create, edit, assign, and delete leads within each region?
- DQ-TC-GAP-007 Which roles or permissions apply to the sales-leader story on lead visibility and access controlled by BU, role, and record ownership?
- DQ-TC-GAP-008 Which roles can create, view, update, delete?
- DQ-TC-GAP-009 What should occur when duplicate leads are detected?
- DQ-TC-GAP-010 Which roles or permissions apply to the Inside Sales story that restricts duplicate lead creation using status, email, and an existing active contact?
- DQ-TC-GAP-011 What should occur when a duplicate lead is detected?
- DQ-TC-GAP-012 Which roles can update, create?
- DQ-TC-GAP-013 What should occur when a duplicate contact is detected?

Action Required:
Answer or waive the listed DQs.
```

| Field | Value |
|-------|-------|
| blocking_row_count | 13 |
| open_blocking_ids | DQ-TC-GAP-001, DQ-TC-GAP-002, DQ-TC-GAP-003, DQ-TC-GAP-004, DQ-TC-GAP-005, DQ-TC-GAP-006, DQ-TC-GAP-007, DQ-TC-GAP-008, DQ-TC-GAP-009, DQ-TC-GAP-010, DQ-TC-GAP-011, DQ-TC-GAP-012, DQ-TC-GAP-013 |
| open_blocking_questions | See Open items |
| gate_reason | generation-gate exit 2; open requirement_gap rows withhold case JSON and the workbook |

## Behavior provenance
| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| TC-SRC-115273 | Feature 115273 title is 67 - Lead Scoring & Qualification and it has 15 User Stories. | Azure DevOps Day 2 work item 115273 | explicit |

## Open items

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-GAP-001 | requirement_gap | true | open | 110464 Capture Complete Lead Inquiry Details for Consistent Qualification. Which fields are mandatory before qualification? |
| DQ-TC-GAP-002 | requirement_gap | true | open | 110466 Qualify Leads Using Mandatory Budget, Timeline, Buyer, Quantity, and Purchase-Intent Criteria. What should the tester observe when the record is blocked? |
| DQ-TC-GAP-003 | requirement_gap | true | open | 110470 Sync Partner Lead Status, Conversion, Loss, and Win/Loss Updates from ZINFI to Dynamics 365. What should occur when a duplicate entry is detected? |
| DQ-TC-GAP-004 | requirement_gap | true | open | 110470. Which status values are mapped? |
| DQ-TC-GAP-005 | requirement_gap | true | open | 110471 Score and Prioritize Leads Using Configurable Business Criteria. What weighting determines lead priority? |
| DQ-TC-GAP-006 | requirement_gap | true | open | 110473 Restrict Lead Access and Editing by Region, Role, and Authorization. Which roles can view, create, edit, assign, and delete leads within each region? |
| DQ-TC-GAP-007 | requirement_gap | true | open | 110473. Which roles or permissions apply to lead visibility and access controlled by BU, role, and record ownership? |
| DQ-TC-GAP-008 | requirement_gap | true | open | 110473 AC-110473-01. Which roles can create, view, update, delete? |
| DQ-TC-GAP-009 | requirement_gap | true | open | 110478 Detect and Review Duplicate Leads Using email, phone number Information. What should occur when duplicate leads are detected? |
| DQ-TC-GAP-010 | requirement_gap | true | open | 110478. Which roles or permissions apply to duplicate lead creation restricted using status, email, and an existing active contact? |
| DQ-TC-GAP-011 | requirement_gap | true | open | 110478. What should occur when a duplicate lead is detected? |
| DQ-TC-GAP-012 | requirement_gap | true | open | 110479 Enable Team Collaboration on Opportunities While Retaining One Owner. Which roles can update, create? |
| DQ-TC-GAP-013 | requirement_gap | true | open | 121020 Qualify B2C Lead Without Account Creation. What should occur when a duplicate contact is detected? |

## Manual Effort Summary

Manual Effort Summary
---------------------

Stories Generated: 0

Clarification Activity
- Questions Raised: 13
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

Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-11-27T07:14:46+00:00
End: 2026-11-27T07:22:52+00:00
Duration: 8m 6s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 13
- Blocking questions answered: 0

Human actions
- Review actions: 0
- Approval actions: 0
- Total human interventions: 0

Workflow Status: BLOCKED

## Next command

Not written. `workflow_status` is BLOCKED.
