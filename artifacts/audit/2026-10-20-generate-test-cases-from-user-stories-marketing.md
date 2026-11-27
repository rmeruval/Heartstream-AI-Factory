# Agent Audit — /generate-test-cases-from-user-stories — marketing

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.

| Field | Value |
|-------|-------|
| **Date** | 2026-10-20 |
| **Command / Agent** | /generate-test-cases-from-user-stories / test-agent `from-user-story-excel` |
| **Iteration** | 1 of 3 |
| **Validation** | PASS |

## What
- Public workbook `artifacts/intake/2026-10-20-msd-e2e-test-cases.xlsx` (6 scenarios, 60 cases, 186 steps).
- Source stories, case JSON, extraction notes, validation JSON, and working register CSV.
- Azure DevOps Test Cases 1781–1840 in Heartstream_agile.

## Why
- Operator invoked `/generate-test-cases-from-user-stories` on `artifacts/intake/2026-10-20-user-stories-from-transcript.xlsx`.

## How
- Output-path gate CLEAR. Intake-safety on the converted workbook CSV exit 0.
- `msd_test_case_xlsx.py extract-stories` (47 stories, 6 groups). No supplemental inputs, so no enrich.
- Cases follow the MSD rulebook: one positive case per story outcome, one exception case per evidenced constraint, no numeric cap. Writer script produced the workbook. Validator exit 0 on iteration 1, so the loop stopped.
- `push-test-cases-to-ado.py` created 60 Test Case work items. The token was not printed.

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | Pass | User Story Excel present; MSD rulebook loaded |
| DoD checklist | Pass | Gate CLEAR, safety 0, validator PASS, audit written |
| Tests / evals | Pass | `validate-msd-test-case-xlsx.py` status PASS, critical 0 |
| Scope allowlist | Pass | Intake artifacts and ADO Test Cases only |

## Behavior provenance
| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| TC01–TC06 | Case text from User Story titles, descriptions, and acceptance criteria | `artifacts/intake/2026-10-20-user-stories-from-transcript.xlsx` | derived |
| ASSUMPTION-MSDTC-APP | Microsoft Dynamics when a story names no application | decisions.md 2026-10-09 | assumption |

## Open items
- DQ-MSDTC-EX-04: Scenario 4 has no evidenced control, so no exception case.
- DQ-MSDTC-LINK-01: Test Cases 1781–1840 are not linked to User Stories because story IDs are blank.
- DQ-MSDTC-BP-01: Business process labels keep the leading hyphen from prefix stripping.

## Next command
`/expand-test-coverage` is independent. Review `artifacts/intake/2026-10-20-msd-e2e-test-cases.xlsx`.

**Output path:** `artifacts/audit/2026-10-20-generate-test-cases-from-user-stories-marketing.md`
