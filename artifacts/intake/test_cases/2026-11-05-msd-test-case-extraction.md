# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Scan the User Story Excel before use (rule 31). Load `docs/intake/msd-test-case-rulebook.yaml` only — never the bootstrap execution-plan workbook.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `artifacts/intake/2026-10-30-user-stories-from-transcript-v2.xlsx` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-05 |

## Source stories (from user-story-excel-analyzer)

Extract wrote 18 stories and 18 groups. `grouping_key` is the story locator. Business Process is the story title. Nearest Feature title on every story is `171 - Asset Transaction Management`. Area Path is blank. User Story ID is blank. `open_dq` from extract is empty.

| Locator | Title | Cited application | Confidence |
|---------|-------|-------------------|------------|
| `#row-4` | Maintain the fixed asset register | Finance and Operations | explicit |
| `#row-5` | Acquire fixed assets from purchase orders | none | explicit |
| `#row-6` | Apply the capitalization threshold | none | explicit |
| `#row-7` | Group fixed assets by entity | none | explicit |
| `#row-8` | Set service life on the individual asset | none | explicit |
| `#row-9` | Limit asset type to tangible and intangible | none | explicit |
| `#row-10` | Separate acquisition and placed-in-service dates | none | explicit |
| `#row-11` | Add capital cost to an existing asset | none | explicit |
| `#row-12` | Calculate monthly straight-line depreciation | none | explicit |
| `#row-13` | Track the physical location of an asset | Excel | explicit |
| `#row-14` | Create many assets from Excel | Excel | explicit |
| `#row-15` | Post one entry to primary and secondary books | none | explicit |
| `#row-16` | Keep accounting and reporting currency on the books | none | explicit |
| `#row-17` | Default ledger accounts from the posting profile | none | explicit |
| `#row-18` | Scrap an asset and clear its net book value | none | explicit |
| `#row-19` | Review the fixed asset roll-forward | Excel | explicit |
| `#row-20` | See assets where depreciation is not running | none (Power BI was named and the report vehicle was not chosen) | explicit |
| `#row-21` | Migrate SAP assets with original dates | SAP / Excel | explicit |

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | `artifacts/intake/2026-10-30-user-stories-from-transcript-v2.xlsx` | all 18 stories | no |
| Consultant story excel | not supplied | | |
| Clarification file(s) | not supplied | | |
| Workshop prerequisite KB | not supplied on this run | | |
| Transcript | not supplied | | |

## Story plan (user-story author)

`DQ-TC-APP-001` is answered **Finance and Operations**. That token is the Application / ISV on the thirteen stories that cited none. Stories that already cited an application keep that token: Finance and Operations on row 4, Excel on rows 13, 14, and 19, and SAP / Excel on row 21.

One positive case per story. An exception case is written only where that story states a constraint. Five stories state none: rows 13, 16, 17, 19, and 20 (`DQ-TC-EXC-*`, non-blocking).

## Scenarios

18 scenarios, 35 test cases. Public workbook `artifacts/intake/2026-11-05-msd-user-story-test-cases.xlsx`. Validator shape PASS, critical 0.

## Precondition alignment

Not run.

## Provenance table

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| TC-APP-001 | Thirteen user stories cite no application token in the title, description, acceptance criteria, Area Path, or nearest Feature title. | `artifacts/intake/2026-10-30-user-stories-from-transcript-v2.xlsx` | `#row-5` through `#row-12`, `#row-15` through `#row-18`, `#row-20` | explicit |

## Open DQ

This table is a view of `artifacts/intake/2026-11-05-msd-open-dq.json`. The JSON wins if the table disagrees.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-APP-001 | missing_application | true | answered | Finance and Operations |
| DQ-TC-LINK-001 | unresolved_ado_link | true | open | Which User Story id should each unlinked test case use? |
| DQ-TC-ENRICH-001 | missing_optional_input | false | open | Optional enrich sources were not attached. |

## Workflow status

`workflow_status: BLOCKED`

Shape validation passed before `DQ-TC-LINK-001` was opened. The push stays blocked while that row is open.

| Field | Value |
|-------|-------|
| blocking_row_count | 1 |
| open_blocking_ids | DQ-TC-LINK-001 |
| open_blocking_questions | These test cases have no User Story id: TC03-P01, TC03-N01, TC03-N02, TC04-P01, TC04-N01, TC04-N02, TC05-P01, TC05-N01, TC06-P01, TC06-N01, TC06-N02, TC07-P01, TC07-N01, TC08-P01, TC08-N01, TC10-P01, TC11-P01, TC11-N01, TC12-P01, TC12-N01, TC13-P01, TC14-P01, TC15-P01, TC15-N01, TC15-N02, TC17-P01, TC18-P01, TC18-N01. Which User Story id should each one use? |
| gate_reason | open_blocking |

```
Action Required:
Answer or waive the listed DQs.
```

## Validation

- [x] `scripts/validate-msd-test-case-xlsx.py` records shape PASS
- [x] `workflow_status` is `BLOCKED` while `DQ-TC-LINK-001` is open
- [x] No bootstrap execution-plan content copied into cells
