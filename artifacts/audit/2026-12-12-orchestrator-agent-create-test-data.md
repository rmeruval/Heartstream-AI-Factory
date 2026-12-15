# Agent Audit — orchestrator-agent — /create-test-data

> No secrets, credentials, or PHI/PII.
> `workflow_status` is COMPLETE. Validator exit 0. Open rows are non-blocking.

| Field | Value |
|-------|-------|
| **Date** | 2026-12-12 |
| **Command / Agent** | orchestrator-agent /create-test-data |
| **Iteration** | 1 of 3 |
| **Validation** | `scripts/validate_test_data_md.py` PASS on both feature folders |
| **Workflow status** | COMPLETE |
| **Open DQ register** | `artifacts/intake/test_data/Lead_Scoring/2026-12-12-open-dq.json` and `artifacts/intake/test_data/Lead_Scoring_Sprint_2/2026-12-12-open-dq.json` |
| **Blocking open count** | 0 |
| **Non-blocking open count** | 3 |
| **Gate reason** | clear |

## What

Test data for the two Lead Scoring workbooks. No browser was opened and no application record was created. `test-case-details.md` and `manual-checks.md` were left in place.

- `Sprints/Sprint_1/Lead_Scoring/prerequisite-test-data.md` — 3 leads. 26 case files.
- `Sprints/Sprint_2/Lead_Scoring/prerequisite-test-data.md` — 7 leads and 1 opportunity. 37 case files.

Sprint 1 shared lead `HS-LEAD-S1-OPEN` is used by the read and assign cases. The two qualify cases each have their own lead. Sprint 2 shared lead `HS-LEAD-S2-OPEN` is used by the read, assign, and share cases. Owned, shared-for-edit, disqualify, and disqualified leads are separate rows. The duplicate-email lead `HS-LEAD-110478-EXISTING` is the record that must already exist. The new lead is only on `TC-110478-001`.

`scripts/sprint_output.py resolve` keeps the Sprint 1 workbook in `Sprints/Sprint_1/Lead_Scoring`. For the Sprint 2 workbook it named `Sprints/Sprint_1/2026-12-12_TestCases_Lead_Scoring` because the current sprint is Sprint_1. The case folders already live under `Sprints/Sprint_2/Lead_Scoring`, so the Sprint 2 files were written there.

## Why

The operator asked for `/create-test-data` on both Lead Scoring test-case workbooks.

## How

Intake safety on the converted workbooks was CLEAN. Output-path gate was CLEAR. Sales required fields come from the 2026-11-17 CRM sitemap: a lead needs Topic, Last Name, Company, and Owner. An opportunity needs Topic, Currency, Company, and Owner. A task needs Subject. The sheet does not carry an `Application:` label. Sales was read from "signed in to Sales." ZINFI blocked cases use "Dynamics 365 / ZINFI" from the signed-in sentence. Values the story does not state are labeled tester data. `Status reason = Lost` stays the stated value. `TC-121020-001` leaves Company empty because that case says to leave Company empty. Blocked shells add nothing to the feature file.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | PASS | Both workbooks |
| Intake safety | PASS | exit 0, CLEAN |
| Output-path gate | CLEAR | neither prerequisite file existed |
| Shape status | PASS | validator exit 0, both folders |
| Open DQ gate | PASS | no blocking row |
| Browser | not started | no application records created |

## Workflow status

`workflow_status: COMPLETE`

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| TD-LEAD-REQUIRED | A lead record lists Topic, Last Name, Company, and Owner | CRM sitemap 2026-11-17 lead form | explicit |
| TD-OPP-REQUIRED | An opportunity lists Topic, Currency, Company, and Owner | CRM sitemap 2026-11-17 opportunity form | explicit |
| TD-TASK-SUBJECT | A task lists Subject | CRM sitemap task form | explicit |
| TD-LOST | Disqualify uses Status reason Lost | Test case `TC-110476-001` Test Data | explicit |
| TD-B2C-COMPANY | The B2C qualify case leaves Company empty | Test case `TC-121020-001` step | explicit |

## Open items

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TD-USER-Sprint_1 | required_field_uncited | false | open | The Sales sitemap does not mark required fields for a system user. Those names stay on the case file. |
| DQ-TD-USER-Sprint_2 | required_field_uncited | false | open | Same for Sprint 2. |
| DQ-TD-NOTE-110479 | required_field_uncited | false | open | A Timeline note has no sitemap required-field set. Note title and Note text stay on `TC-110479-001`. |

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
- Requested: No
- Decision: (none)
- Status: Not requested

Manual Triggers
- (none recorded)

Human Touchpoints
- Clarification Responses: 0
- Review Actions: 0
- Approval Actions: 0
- Total: 0

Workflow Status: COMPLETE
```

## Workflow Metrics Summary

This invocation did not open its own metrics run. A finish call refreshed `artifacts/metrics/2026-12-09-create-test-data.md`. That file was put back to its previous end `2026-12-09T18:42:39+00:00`, duration 9m 1s, and one human intervention. Duration for this Lead Scoring run is not reported.

## Next command

```
✅ /create-test-data complete.
**Next command:** /execute-test-steps-playwright
```

**Output path:** `artifacts/audit/2026-12-12-orchestrator-agent-create-test-data.md`
