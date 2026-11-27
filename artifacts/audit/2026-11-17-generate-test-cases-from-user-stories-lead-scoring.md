# Agent Audit — /generate-test-cases-from-user-stories — lead scoring

| Field | Value |
|-------|-------|
| **Date** | 2026-11-17 |
| **Command / Agent** | /generate-test-cases-from-user-stories / test-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Shape PASS. Critical 0. |
| **Workflow status** | BLOCKED |
| **Open DQ register** | `artifacts/intake/test_cases/2026-11-17-msd-open-dq.json` |
| **Blocking open count** | 1 |
| **Non-blocking open count** | 8 |
| **Gate reason** | open_blocking |

## What

Public workbook `artifacts/intake/test_cases/2026-11-17-msd-user-story-test-cases.xlsx`. Seventeen user stories, twenty-eight test cases.

## Why

`/generate-test-cases-from-user-stories` on `67 - Lead Scoring & Qualification Business Process User Stories.csv`.

## How

Mode `from-user-story-excel`. Rulebook `docs/intake/msd-test-case-rulebook.yaml`. No bootstrap execution-plan workbook was read. Playwright `PS` sentences for CRM follow the CRM sitemap skill. ZINFI cases have no `PS` rows.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | Pass | CSV and rulebook present |
| DoD checklist | Blocked | Link row open |
| Tests / evals | Shape PASS | validation JSON critical 0 |
| Shape status | PASS | |
| Open DQ gate | FAIL | exit 2 |
| Scope allowlist | Pass | test-agent write paths |

## Workflow status

`workflow_status: BLOCKED`

`blocking_row_count: 1`

`open_blocking_ids: DQ-TC-LINK-001`

`gate_reason: open_blocking`

```
Action Required:
Answer or waive DQ-TC-LINK-001.
```

## Manual Effort Summary

Copied from `artifacts/intake/user_stories/2026-11-17-generate-test-cases-from-user-stories-manual-effort-summary.md`. Workflow Status: BLOCKED. Questions Raised: 1. Questions Answered: 0.

## Workflow Metrics Summary

Copied from `artifacts/metrics/2026-11-17-generate-test-cases-from-user-stories.md`. Duration 10m 8s. Model and tokens not reported. Workflow Status: BLOCKED.

## Open items

`DQ-TC-LINK-001` blocks the Azure DevOps push. Seven missing-exception rows and `DQ-TC-OPT-001` are non-blocking.

## Next command

Not announced. The run is BLOCKED.
