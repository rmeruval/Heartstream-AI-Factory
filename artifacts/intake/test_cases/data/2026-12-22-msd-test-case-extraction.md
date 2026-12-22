# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Scan the User Story Excel before use (rule 31). Load `docs/intake/msd-test-case-rulebook.yaml` only — never the bootstrap execution-plan workbook.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `data.xlsx` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-12-22 |
| Run mode | DualWrite |

## Source stories (from user-story-excel-analyzer)

| Locator | Work Item Type | Title | Feature / Area Path | AC bullets | Confidence |
|---------|----------------|-------|---------------------|------------|------------|
| data.xlsx#row-2 | User Story | F&O - Currencies (transactioncurrencies) | Day 2\SCM\Design to Release (PLM)\Product and Catalog Management | Four HTML list items collapsed to AC-119291-01 | explicit |
| data.xlsx#row-3 | User Story | F&O - Storage dimension groups (msdyn_productstoragedimensiongroups) | Day 2\SCM\Design to Release (PLM)\Product and Catalog Management | Four HTML list items collapsed to AC-119292-01 | explicit |
| data.xlsx#row-4 | User Story | F&O - Tracking dimension groups (msdyn_producttrackingdimensiongroups) | Day 2\SCM\Design to Release (PLM)\Product and Catalog Management | Four HTML list items collapsed to AC-119293-01 | explicit |
| data.xlsx#row-5 | User Story | F&O - Units (uoms) | Day 2\SCM\Design to Release (PLM)\Product and Catalog Management | Four HTML list items collapsed to AC-119294-01 | explicit |

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | data.xlsx | row-2 through row-5 | No |
| CRM SDD (redacted extract) | artifacts/intake/.pipeline/crm-sdd.redacted.txt | SDD-001 currencies, products, Unit Group | Operator skipped flagged lines |
| FNO SDD (redacted extract) | artifacts/intake/.pipeline/fno-sdd.redacted.txt | SDD-002 Dual-write, Currencies, dimension groups, Units | Operator skipped flagged lines |
| FDD | none matched | GAP-006 non-blocking | No |

## Story plan (user-story author)

| Scenario ID | User story locator | Story class | Title | Acceptance criteria covered | Positive case | Gap IDs | Consultant traceability |
|-------------|--------------------|-------------|-------|-----------------------------|---------------|---------|-------------------------|
| 1 | data.xlsx#row-2 | Integration | 119291-AC1 through AC4 | Four stated list items | One case per list item | GAP-001, GAP-002 | none |
| 2 | data.xlsx#row-3 | Integration | 119292-AC1 through AC4 | Four stated list items | One case per list item | GAP-003 | none |
| 3 | data.xlsx#row-4 | Integration | 119293-AC1 through AC4 | Four stated list items | One case per list item | GAP-004 | none |
| 4 | data.xlsx#row-5 | Integration | 119294-AC1 through AC4 | Four stated list items | Blocked shells: Dual-write direction unstated | GAP-005 | none |

## Scenarios

| Scenario ID | User story title | Story locator | Positive Case | Exception Case | Notes |
|-------------|------------------|---------------|---------------|----------------|-------|
| 1 | F&O - Currencies (transactioncurrencies) | data.xlsx#row-2 | 119291 AC1.1–AC4.1 | none stated | Direction F&O to CRM is in AC1. Table logical name transactioncurrencies is in the title. |
| 2 | F&O - Storage dimension groups (msdyn_productstoragedimensiongroups) | data.xlsx#row-3 | 119292 AC1.1–AC4.1 | none stated | Direction F&O to CRM is in AC1. |
| 3 | F&O - Tracking dimension groups (msdyn_producttrackingdimensiongroups) | data.xlsx#row-4 | 119293 AC1.1–AC4.1 | none stated | AC1 names Dual-write and F&O to CRM. |
| 4 | F&O - Units (uoms) | data.xlsx#row-5 | 119294 AC1.1–AC4.1 | none stated | AC1 says between D365 F&O and CRM. Direction is unstated. |

## Precondition alignment

| Test Case ID | Step 1 summary | Gap (if any) | Fix applied | Source locator |
|--------------|----------------|--------------|-------------|----------------|
| 119291 AC1.1 | Expand the navigation pane | CRM currency list unrecorded | Blocked last step | data.xlsx#row-2#AC1 |
| 119291 AC3.1 | From the left navigation menu, select Accounts | Order Currency field unrecorded | Blocked last step | data.xlsx#row-2#AC3 |
| 119294 AC1.1 | Story sentence kept | Direction unstated | Blocked shell | data.xlsx#row-5#AC1 |

## Provenance table

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| TC-119291-001 | Currencies enabled for integration in D365 F&O should synchronize to the corresponding CRM currency records. | data.xlsx | data.xlsx#row-2#AC1 | explicit |
| TC-119292-001 | Storage dimension groups configured in D365 F&O should synchronize to the corresponding CRM records. | data.xlsx | data.xlsx#row-3#AC1 | explicit |
| TC-119293-001 | Tracking dimension groups configured in D365 F&O should be available in CRM through Dual-write. | data.xlsx | data.xlsx#row-4#AC1 | explicit |
| TC-119294-001 | Units of measure configured for integration should synchronize between D365 F&O and CRM. | data.xlsx | data.xlsx#row-5#AC1 | explicit |
| SDD-FNO-CUR | General ledger > Currencies > Currencies | fno-sdd.redacted.txt | line 618 | explicit |
| SDD-FNO-STOR | Product information management > Setup > Dimension and variant groups > Storage dimension groups | fno-sdd.redacted.txt | line 4710 | explicit |
| SDD-FNO-TRK | Product information management > Setup > Dimension groups > Tracking dimension groups | fno-sdd.redacted.txt | line 5761 | explicit |
| SDD-FNO-UOM | Distribute authoritative unit and conversion data to Dataverse; define the authoritative system remains a design decision | fno-sdd.redacted.txt | lines 4535 and 4542 | explicit |

## Open DQ

This table is a view of `artifacts/intake/test_cases/data/2026-12-22-msd-open-dq.json`. The JSON wins if the table disagrees.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-FEATURE-001 | missing_required_input | true | answered | PR-032 & 033 - Products / PIM Core Module Operations |
| DQ-TC-CONTENT-001 | scope_boundary | true | answered | Local can be changed but the remote should not be altered. Also change to dualwrite branch before |
| DQ-TC-SAFETY-001 | intake_safety | true | answered | Skip those lines in the SDD |
