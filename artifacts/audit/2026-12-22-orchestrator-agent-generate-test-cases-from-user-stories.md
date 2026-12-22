# Agent Audit — /generate-test-cases-from-user-stories — data.xlsx DualWrite

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.
> `workflow_status` is copied from the validation report. Do not infer it from shape PASS or FAIL.

| Field | Value |
|-------|-------|
| **Date** | 2026-12-22 |
| **Command / Agent** | /generate-test-cases-from-user-stories / orchestrator-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS, critical 0. Traceability PASS. Immutable PASS. Open DQ gate FAIL. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | artifacts/intake/test_cases/data/2026-12-22-msd-open-dq.json |
| **Blocking open count** | 2 |
| **Non-blocking open count** | 3 |
| **Gate reason** | open_blocking |

## What
- Applied the operator instruction to skip the flagged SDD extract lines. Original SDD docx files were not modified. Redacted extracts scanned clean.
- Requirement layer stayed CLEAR. Gap quotes GAP-001 through GAP-005 are verbatim. GAP-006 is unmatched FDD, non-blocking.
- Authored 16 DualWrite cases for stories 119291–119294, one case per stated acceptance-criteria list item.
- Wrote workbook `C:\Users\314653\Documents\test-suite-heartstream\Sprints\Sprint_1\PR-032 & 033 - Products _ PIM Core Module Operations\2026-12-22_TestCases_data.xlsx`.
- Packed `test-case-details.md` and `manual-checks.md` under each case folder. Did not write `test-data.md`.
- Did not push the test-suite remote. Did not push Azure DevOps.

## Why
- Operator answered DQ-TC-SAFETY-001 with: Skip those lines in the SDD.
- DualWrite run from `data.xlsx --DualWrite`.
- Story 119294 does not name Dual-write direction. Cases for that story are blocked shells.

## How
- Redacted extracts: `artifacts/intake/.pipeline/crm-sdd.redacted.txt`, `fno-sdd.redacted.txt`.
- Dual-write recipes `OOB-DW-MAP-OPEN-001` and `OOB-DW-MAP-RUN-001` on F&O-to-CRM cases where direction is stated.
- F&O navigation from FNO SDD where sitemap does not list the page. Difference recorded in extraction notes.
- CRM reads use sitemap items when recorded: Accounts, Price Lists, Orders, Products, Unit Groups label unused because 119294 is blocked on direction.
- No currency or dimension-group create/update recipe. Those steps stay blocked.

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | Yes | 4 stories, DualWrite SDDs attached |
| DoD checklist | Not met | Blocking DQs open |
| Tests / evals | PASS shape | `validate-msd-test-case-xlsx.py --dual-write` status PASS, critical 0 |
| Shape status | PASS | validation JSON |
| Open DQ gate | FAIL | exit 2; DQ-TC-DIR-119294, DQ-TC-APPROVAL-001 |
| Scope allowlist | Public workbook in clone; working files in factory | `.cursor/scope.yaml` |
| Traceability | PASS | 16 cases |
| Immutable | PASS | source hashes unchanged |

## Workflow status

`workflow_status: BLOCKED`

```
BLOCKED

Open Questions:
- DQ-TC-DIR-119294 Story 119294 F&O - Units (uoms) says units of measure configured for integration should synchronize between D365 F&O and CRM. Which application is the Dual-write source, and which application is the target?
- DQ-TC-APPROVAL-001 Approve test-case package for ADO push?

Action Required:
Answer or waive the listed DQs.
```

| Field | Value |
|-------|-------|
| blocking_row_count | 2 |
| open_blocking_ids | DQ-TC-DIR-119294, DQ-TC-APPROVAL-001 |
| open_blocking_questions | Dual-write direction for story 119294; package approval |
| gate_reason | open_blocking |

## Behavior provenance
| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| TC-SDD-SKIP | Flagged SDD extract lines skipped; originals unchanged | operator: Skip those lines in the SDD | explicit |
| TC-119291-AC1 | Currencies enabled for integration in D365 F&O should synchronize to the corresponding CRM currency records. | data.xlsx#row-2 | explicit |
| TC-119294-DIR | Units synchronize between D365 F&O and CRM; direction not named | data.xlsx#row-5 | explicit |
| TC-DW-MAP | Dual Write tile, table map, Run, Run in the dialog box | OOB-DW-MAP-OPEN-001, OOB-DW-MAP-RUN-001 | explicit |

## Open items
- DQ-TC-FEATURE-001 answered
- DQ-TC-CONTENT-001 answered
- DQ-TC-SAFETY-001 answered: Skip those lines in the SDD
- DQ-TC-DIR-119294 open, blocking
- DQ-TC-APPROVAL-001 open, blocking
- DQ-TC-OOB-119291, DQ-TC-OOB-119292, DQ-TC-OOB-119293 open, non-blocking
- GAP-001 through GAP-006 open, non-blocking
- Content-repo push to dualwrite not asked as a completed yes. Remote not pushed.

## Manual Effort Summary

Manual Effort Summary
---------------------

Stories Generated: 0

Clarification Activity
- Questions Raised: 4
- Questions Answered: 3
- Questions Waived: 0
- Decisions:
  - DQ-TC-FEATURE-001: PR-032 & 033 - Products / PIM Core Module Operations
  - DQ-TC-CONTENT-001: Local can be changed but the remote should not be altered. Also change to dualwrite branch before
  - DQ-TC-SAFETY-001: Skip those lines in the SDD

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
- Clarification Responses: 3
- Review Actions: 0
- Approval Actions: 0
- Total: 3

Workflow Status: BLOCKED

## Workflow Metrics Summary

```
Workflow Metrics Summary
------------------------

Command: /generate-test-cases-from-user-stories
Model Used: not reported
Start: 2026-12-22T16:50:16+00:00
End: 2026-12-22T16:56:23+00:00
Duration: 6m 7s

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
- Total human interventions: 0

Workflow Status: BLOCKED
```

## Next command
Not announced. Run is BLOCKED.
