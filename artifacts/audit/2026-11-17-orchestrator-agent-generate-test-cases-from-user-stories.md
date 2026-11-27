# Agent Audit — /generate-test-cases-from-user-stories — lead scoring

| Field | Value |
|-------|-------|
| **Date** | 2026-11-17 |
| **Command / Agent** | /generate-test-cases-from-user-stories / orchestrator-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS. Critical 0. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | `artifacts/intake/test_cases/2026-11-17-msd-open-dq.json` |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 0 |
| **Gate reason** | open_blocking |

## What

Wrote `artifacts/intake/test_cases/2026-11-17-msd-user-story-test-cases.xlsx` from `67 - Lead Scoring & Qualification Business Process User Stories.csv`. Seventeen scenarios, twenty-eight cases, one hundred fifty register rows. Azure DevOps push was not run.

## Why

The operator invoked `/generate-test-cases-from-user-stories` for that CSV.

## How

Intake-safety exit 0. Output-path gate CLEAR. `extract-stories` wrote 17 stories. Case JSON was checked for acceptance coverage, precondition coherence, and distinct outcomes, then `msd_test_case_xlsx.py write`, then `validate-msd-test-case-xlsx.py`. The operator waived `DQ-TC-LINK-001`, `DQ-TC-EXC-05`, `DQ-TC-EXC-06`, `DQ-TC-EXC-09`, `DQ-TC-EXC-12`, `DQ-TC-EXC-13`, `DQ-TC-EXC-15`, `DQ-TC-EXC-18`, and `DQ-TC-OPT-001`. `test_case_approval.py` then opened `DQ-TC-APPROVAL-001`. `artifacts/intake/user_stories/2026-11-17-ado-push-result.json` is not on disk, so the approval question lists every case as unresolved. CRM Playwright sentences come from the CRM sitemap skill. Dynamics 365 / ZINFI has no sitemap. Harness files were not updated because the gate exit is 2.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | Pass | CSV present. Intake-safety CLEAN. Rulebook present. |
| DoD checklist | Blocked | `DQ-TC-LINK-001` is open. Push not run. |
| Tests / evals | Shape PASS | `artifacts/intake/test_cases/2026-11-17-msd-test-case-validation.json` |
| Shape status | PASS | critical 0 |
| Open DQ gate | FAIL | exit 2 |
| Scope allowlist | Pass | Intake artifacts and the audit only |

## Workflow status

`workflow_status: BLOCKED`

`blocking_row_count: 1`

`open_blocking_ids: DQ-TC-APPROVAL-001`

`open_blocking_questions: Approve test-case package for ADO push? Unresolved cases are every TC01 through TC17 case. Choose Approve, Reject, or Review First.`

`gate_reason: open_blocking`

Operator message on the waived rows: "waive DQ-TC-LINK-001, DQ-TC-EXC-05, DQ-TC-EXC-06, DQ-TC-EXC-09, DQ-TC-EXC-12, DQ-TC-EXC-13, DQ-TC-EXC-15, DQ-TC-EXC-18, DQ-TC-OPT-001".

```
BLOCKED

Open Questions:
- DQ-TC-APPROVAL-001 Approve test-case package for ADO push?

Action Required:
Answer Approve, Reject, or Review First, or waive DQ-TC-APPROVAL-001.
```

## Manual Effort Summary

Manual Effort Summary
---------------------

Stories Generated: 0

Clarification Activity
- Questions Raised: 1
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
Start: 2026-11-17T11:24:23+00:00
End: 2026-11-17T11:27:21+00:00
Duration: 2m 58s

Tokens
- Prompt Tokens: not reported
- Completion Tokens: not reported
- Total Tokens: not reported

Clarification
- Blocking questions raised: 2
- Blocking questions answered: 0

Human actions
- Review actions: 0
- Approval actions: 0
- Total human interventions: 1

Workflow Status: BLOCKED
```

## Open items

- Named rows waived. `DQ-TC-APPROVAL-001` is open. Push not started.

## Next command

Not announced. The run is BLOCKED.
