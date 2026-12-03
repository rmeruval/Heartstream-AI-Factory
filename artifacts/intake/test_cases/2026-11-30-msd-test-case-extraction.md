# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Intake-safety scan exit 0. MSD rulebook loaded. Bootstrap execution-plan workbook was not read.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `data (19).csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-30 |

## Source stories (from user-story-excel-analyzer)

| Locator | Work Item Type | Title | Feature / Area Path | AC bullets | Confidence |
|---------|----------------|-------|---------------------|------------|------------|
| data (19).csv#row-2 | User Story | Sales users can capture deal-specific contact roles for each opportunity. | blank | 4 | explicit |
| data (19).csv#row-3 | User Story | Sales users can create opportunities directly for existing customers. | blank | 4 | explicit |
| data (19).csv#row-4 | User Story | Opportunities follow one global sales-stage process. | blank | 4 | explicit |
| data (19).csv#row-5 | User Story | Closed opportunities capture complete win-loss details. | blank | 5 | explicit |
| data (19).csv#row-6 | User Story | Opportunity communication is visible in timeline. | blank | 4 | explicit |

Story ids: 116767, 116917, 116918, 116920, 116937. `extract-stories` wrote 5 stories and 5 groups.

## Dictionary supplied by the operator

The operator supplied `HS D365CE_Business_Data_Dictionary.xlsx` as the dictionary named by user story 116917. Intake-safety on the working CSV was CLEAN. Sheet `9.Opportunity (Opportunity)` states `App: Sales, Customer Insights`. That sheet has 21 fields. The mandatory field is Owner (`ownerid`). The operator answered `DQ-TC-APP-001` with `Sales`.

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | `data (19).csv` | all five stories | no |
| Consultant story excel | not supplied | | |
| Clarification file(s) | not supplied | | |
| Workshop prerequisite KB | not supplied | | |
| Transcript | not supplied | | |
| SDD / FDD / ADO comments | not supplied | | |

## Requirement layer

`cursor_tc_requirement_layer.py prepare` returned `generation_gate: CLEAR` and `open_gaps: []`. Four non-blocking `missing_security` rows remain on the gap register (`GAP-001` through `GAP-004`) for story 116767. They do not withhold the workbook. The acceptance criteria already list the deal-specific contact roles.

## Story plan (user-story author)

The operator answered `DQ-TC-APP-001` with `Sales`. Application / ISV on every case is Sales. Navigation uses the Sales Hub Opportunities sitemap. 37 cases are in `artifacts/intake/test_cases/2026-11-30-msd-test-case-rows.json`. The operator answered `DQ-TC-DATA-001` with `Approve`. Each proposed Test Data block was copied onto that case. Cases with no proposal lines keep `Not stated in the source.` The public workbook is `artifacts/intake/test_cases/2026-11-30_TestCases_data (19).xlsx`. Cases whose Execution Status is `Blocked - Pending Clarification` are filled `FFFFE5B4` on every row, matching `US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2.xlsx`. Shape validation is PASS. The operator answered `DQ-TC-APPROVAL-001` with `Review First`. The register stores Review First and the row stays open. The Azure DevOps push did not run.

| Scenario ID | User story locator | Cases | Notes |
|-------------|--------------------|-------|-------|
| 1 | data (19).csv#row-2 | TC-116767-001 to 004 | Contacts, deal-specific role, stakeholders, regional shell Q-116767-01 |
| 2 | data (19).csv#row-3 | TC-116917-001 to 007 | Create from an existing account, dictionary fields, Owner shell, three fields with no logical name, regional shell |
| 3 | data (19).csv#row-4 | TC-116918-001 to 005 | Story stage order, direct, partner, date stamp, regional shell. Q-116918-01 records the dictionary Sales Stage list |
| 4 | data (19).csv#row-5 | TC-116920-001 to 013 | Won, Lost, status reasons, revenue, close date, competitor shell, description, lost prerequisites, retained facts, regional shell |
| 5 | data (19).csv#row-6 | TC-116937-001 to 008 | Timeline order, email, call, meeting, note, task, Teams, Copilot |

## Open DQ

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-APP-001 | missing_application | true | answered | Sales |
| DQ-TC-DATA-001 | pretest_data_confirmation | true | answered | Approve |
| DQ-TC-APPROVAL-001 | human_package_approval | true | open | Operator message `Review First`. Register answer Review First. Push blocked. |
