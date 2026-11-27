# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Scan the User Story Excel before use (rule 31). Load `docs/intake/msd-test-case-rulebook.yaml` only — never the bootstrap execution-plan workbook.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `<path>` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | `<YYYY-MM-DD>` |

## Source stories (from user-story-excel-analyzer)

| Locator | Work Item Type | Title | Feature / Area Path | AC bullets | Confidence |
|---------|----------------|-------|---------------------|------------|------------|
| | | | | | |

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | | | |
| Consultant story excel | | | |
| Clarification file(s) | | | |
| Workshop prerequisite KB | | | |
| Transcript | | | |

## Story plan (user-story author)

| Scenario ID | User story locator | Story class | Title | Acceptance criteria covered | Positive case | Gap IDs | Consultant traceability |
|-------------|--------------------|-------------|-------|-----------------------------|---------------|---------|-------------------------|
| 1 | | | | | | | |

## Scenarios

| Scenario ID | User story title | Story locator | Positive Case | Exception Case | Notes |
|-------------|------------------|---------------|---------------|----------------|-------|
| 1 | | | | | |

## Precondition alignment

| Test Case ID | Step 1 summary | Gap (if any) | Fix applied | Source locator |
|--------------|----------------|--------------|-------------|----------------|
| | | | | |

## Provenance table

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| | | | | |

## Open DQ

This table is a view of `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-open-dq.json`. The JSON wins if the table disagrees. A requirement gap stays on the rows JSON `gaps` array with status `BLOCKED` and `blocking: false`. Do not add a row here that is not in the register.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| | | | | |

## Workflow status

Copy `workflow_status` from the validation report. Shape PASS is not `COMPLETE`.

`workflow_status: COMPLETE | BLOCKED | FAIL`

When the value is `BLOCKED`, list `blocking_row_count`, `open_blocking_ids`, `open_blocking_questions`, and `gate_reason`, then:

```
Action Required:
Answer or waive the listed DQs.
```

## Validation

- [ ] `scripts/validate-msd-test-case-xlsx.py` records `workflow_status`
- [ ] `workflow_status` is `COMPLETE` only when the Open DQ gate exit is 0
- [ ] No bootstrap execution-plan content copied into cells
- [ ] A `BLOCKED` report lists the open blocking ids and does not use the completion banner
