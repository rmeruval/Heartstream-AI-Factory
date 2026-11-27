# Agent Audit — staged ADO push — user stories

| Field | Value |
|-------|-------|
| **Date** | 2026-11-01 |
| **Command / Agent** | Staged Azure DevOps push, stage 1 |
| **Iteration** | 1 of 3 |
| **Validation** | Reconcile preview written. Push exit 0. 3 created, 1 reused, 13 skipped. |
| **Workflow status** | COMPLETE |
| **Open DQ register** | `artifacts/intake/2026-10-31-open-dq.json` |
| **Blocking open count** | 0 |
| **Non-blocking open count** | 1 (`DQ-US-FA-FITGAP-001`) |
| **Gate reason** | `DQ-US-APPROVAL-001` is waived. The push created only rows whose live action was `create`. |

## What

- Restored reconcile in `scripts/push-user-stories-to-ado.py`. A same-title Feature is reused. A User Story already under that Feature is skipped. A description difference is recorded and is not patched.
- A reviewed skip is kept only when that work item is still a User Story under the reused Feature and its live title matches the reviewed title. Proposed ids that are not in the catalog stay creates.
- Wrote `artifacts/intake/2026-11-01-ado-push-preview.json`.
- Wrote `artifacts/intake/2026-11-01-ado-push-result.json`.

## Why

The live push script created every workbook row. Feature 2297 and 13 of its child stories already exist in Heartstream_agile. The waived package approval allows a push. It does not allow a second copy of those rows.

## How

1. `python scripts/push-user-stories-to-ado.py --xlsx artifacts/intake/2026-10-31-user-stories-from-transcript-v2.xlsx --reconcile --reviewed-preview artifacts/intake/2026-10-31-ado-push-preview-v2.json --out artifacts/intake/2026-11-01-ado-push-preview.json`
2. The same command without `--reconcile`, with `--register artifacts/intake/2026-10-31-open-dq.json`.
3. No token is stored in this audit.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Unit tests | PASS | `scripts/test_push_user_stories_to_ado.py` (15) and `scripts/test_package_approval.py` |
| Feature reuse | PASS | Feature 2297, description match true |
| Story skip | PASS | 13 skipped, workbook titles kept |
| Creates | PASS | Epic 2388, User Story 2389, User Story 2390 |
| choose_id | none | Preview has no `choose_id` |
| Descriptions patched | no | Existing descriptions were not updated |
| Push exit | 0 | `artifacts/intake/2026-11-01-ado-push-result.json` |

Created:

| Id | Type | Title |
|----|------|-------|
| 2388 | Epic | WS-08 - Fixed Assets acquire to dispose |
| 2389 | User Story | Skip a depreciation-run approval workflow |
| 2390 | User Story | Use one fixed asset process for every entity |

2389 and 2390 are parented to Feature 2297.

## Workflow status

`workflow_status: COMPLETE`

## Manual Effort Summary

Copied from `scripts/manual_effort_summary.py` for `artifacts/intake/2026-10-31-open-dq.json`. Story counts in that summary are 0 because no working CSV was passed. The push result above is the story count for this stage.

```
Stories Generated: 0

Clarification Activity
- Questions Raised: 13
- Questions Answered: 3
- Questions Waived: 10

Review Activity
- Stories Requiring Review: 0
- Stories Reviewed: 0
- Review Status: Not required

Approval Activity
- Requested: Yes
- Decision: Waive
- Status: Waived

Manual Triggers
- Generate User Stories
- ADO Push

Human Touchpoints
- Clarification Responses: 13
- Review Actions: 0
- Approval Actions: 1
- Total: 14

Workflow Status: COMPLETE
```

## Workflow Metrics Summary

Command staged user-story push. Model not reported. Token counts not reported. No metrics file was opened for this run.

## Open items

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-US-APPROVAL-001 | human_package_approval | true | waived | Waive all the questions |
| DQ-US-FA-FITGAP-001 | fit_gap_clarification | false | open | Which Business Process Catalog scenario covers loading existing fixed assets from another system in one migration? |

## Next command

Test-case approval is open. Test Cases were not created.

✅ Stage 1 user-story push complete.
**Next command:** answer `DQ-TC-APPROVAL-001` before any Test Case create.
