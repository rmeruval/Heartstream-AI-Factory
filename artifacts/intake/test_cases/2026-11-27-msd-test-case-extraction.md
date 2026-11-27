# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Scan the User Story Excel before use (rule 31). Load `docs/intake/msd-test-case-rulebook.yaml` only — never the bootstrap execution-plan workbook.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `data (19).csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-27 |

## Source stories (from user-story-excel-analyzer)

| Locator | Work Item Type | Title | Feature / Area Path | AC bullets | Confidence |
|---------|----------------|-------|---------------------|------------|------------|
| data (19).csv#row-2 | User Story | Sales users can capture deal-specific contact roles for each opportunity. | | 4 | explicit |
| data (19).csv#row-3 | User Story | Sales users can create opportunities directly for existing customers. | | 4 | explicit |
| data (19).csv#row-4 | User Story | Opportunities follow one global sales-stage process. | | 4 | explicit |
| data (19).csv#row-5 | User Story | Closed opportunities capture complete win-loss details. | | 5 | explicit |
| data (19).csv#row-6 | User Story | Opportunity communication is visible in timeline. | | 4 | explicit |

Story ids: 116767, 116917, 116918, 116920, 116937. `nearest_feature_title` and `nearest_feature_id` are blank. No Feature row is in the CSV.

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | `data (19).csv` | rows 2–6 | No |
| Consultant story excel | | | |
| Clarification file(s) | | | |
| Workshop prerequisite KB | | | |
| Transcript | | | |

## Story plan (user-story author)

The operator message `Waive` waived DQ-TC-GAP-001 through DQ-TC-GAP-004. `generation-gate` then exited 0. Twenty-seven positive cases were written, one for each stated acceptance criterion. `story_class` stays blank. Each story has a workbook gap `Story type not identified`.

| Scenario ID | User story locator | Story class | Title | Acceptance criteria covered | Positive case | Gap IDs | Consultant traceability |
|-------------|--------------------|-------------|-------|-----------------------------|---------------|---------|-------------------------|

## Scenarios

| Scenario ID | User story title | Story locator | Positive Case | Exception Case | Notes |
|-------------|------------------|---------------|---------------|----------------|-------|
| | | | | | Authoring stopped on open requirement gaps. |

## Precondition alignment

| Test Case ID | Step 1 summary | Gap (if any) | Fix applied | Source locator |
|--------------|----------------|--------------|-------------|----------------|
| | | | | Not run. |

## Provenance table

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| GAP-001 | Sales users can capture deal-specific contact roles for each opportunity. | data (19).csv | data (19).csv#row-2 | explicit |
| GAP-002 | As a sales user, I want to identify the decision maker, technical contact, sponsor, contract signer, and other stakeholder roles for an opportunity, so that engagement and decision influence are visible to the deal team. | data (19).csv | data (19).csv#row-2 | explicit |
| GAP-003 | Each contact has a deal-specific role such as: Former Employee, Colleague, Employee, Referral, Referred by, Child, Spouse/Partner, Parent, Friend, Champion, Decision Maker, End User, Economic Buyer, Stakeholder, Influencer, Technical Buyer. | data (19).csv | AC-116767-02 | explicit |
| GAP-004 | The opportunity clearly shows current stakeholders and their roles. | data (19).csv | AC-116767-03 | explicit |

## Open DQ

This table is a view of `artifacts/intake/test_cases/2026-11-27-msd-open-dq.json`. The JSON wins if the table disagrees.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-GAP-001 | requirement_gap | true | open | Which roles or permissions apply to "Sales users can capture deal-specific contact roles for each opportunity."? |
| DQ-TC-GAP-002 | requirement_gap | true | open | Which roles or permissions apply to "As a sales user, I want to identify the decision maker, technical contact, sponsor, contract signer, and other stakeholder roles for an opportunity, so that engagement and decision influence are visible to the deal team."? |
| DQ-TC-GAP-003 | requirement_gap | true | open | Which roles or permissions apply to "Each contact has a deal-specific role such as: Former Employee, Colleague, Employee, Referral, Referred by, Child, Spouse/Partner, Parent, Friend, Champion, Decision Maker, End User, Economic Buyer, Stakeholder, Influencer, Technical Buyer."? |
| DQ-TC-GAP-004 | requirement_gap | true | open | Which roles or permissions apply to "The opportunity clearly shows current stakeholders and their roles."? |

## Workflow status

`workflow_status: BLOCKED`

| Field | Value |
|-------|-------|
| blocking_row_count | 1 |
| open_blocking_ids | DQ-TC-APPROVAL-001 |
| open_blocking_questions | Approve test-case package for ADO push? |
| gate_reason | open_blocking |

DQ-TC-GAP-001 through DQ-TC-GAP-004 are waived. Operator message: `Waive`.

```
Action Required:
Answer or waive the listed DQs.
```

## Validation

- [ ] `scripts/validate-msd-test-case-xlsx.py` records `workflow_status` — not run; no workbook
- [x] `workflow_status` is `COMPLETE` only when the Open DQ gate exit is 0 — gate exit 2
- [x] No bootstrap execution-plan content copied into cells
- [x] A `BLOCKED` report lists the open blocking ids and does not use the completion banner
