# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Scan the User Story Excel before use (rule 31). Load `docs/intake/msd-test-case-rulebook.yaml` only — never the bootstrap execution-plan workbook.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `AP Setup and Mgt.csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-24 |

## Source stories (from user-story-excel-analyzer)

`python scripts/msd_test_case_xlsx.py extract-stories` wrote 15 User Story groups. Area Path is blank on every row. No Feature or Epic row is in the file, so nearest feature title is blank. Parent id 93851 is not a Feature title in this workbook. Case rows were not written. The public workbook was not written.

| Locator | Work Item Type | Title | Feature / Area Path | AC bullets | Confidence |
|---------|----------------|-------|---------------------|------------|------------|
| AP Setup and Mgt.csv#row-2 | User Story | Define accounts payable policies | blank | 5 stated | explicit |
| AP Setup and Mgt.csv#row-3 | User Story | Process supplier invoices | blank | 6 stated | explicit |
| AP Setup and Mgt.csv#row-4 | User Story | Issue and settle supplier payments | blank | 6 stated; SK Global named on AC5 | explicit |
| AP Setup and Mgt.csv#row-5 | User Story | Analyze account payable | blank | 5 stated; Power BI named on AC5 | explicit |
| AP Setup and Mgt.csv#row-6 | User Story | Capture and automate vendor invoices- OCR Tool | blank | 5 stated; OCR tool named on AC1 | explicit |
| AP Setup and Mgt.csv#row-7 | User Story | Process self-billing | blank | 5 stated | explicit |
| AP Setup and Mgt.csv#row-8 | User Story | Integrate vendor agreements with Adobe sign | blank | 5 stated; Adobe Sign and DocuSign both named | explicit |
| AP Setup and Mgt.csv#row-9 | User Story | Provide controlled supplier access to BOM | blank | 5 stated; State Removed | explicit |
| AP Setup and Mgt.csv#row-10 | User Story | Onboard new suppliers | blank | 5 stated; DocuSign named on AC5 | explicit |
| AP Setup and Mgt.csv#row-11 | User Story | Manage active suppliers | blank | 5 stated | explicit |
| AP Setup and Mgt.csv#row-12 | User Story | Define vendor classifications | blank | 5 stated | explicit |
| AP Setup and Mgt.csv#row-13 | User Story | Track supplier certifications and compliance | blank | 5 stated; Veeva QMS named on AC4 | explicit |
| AP Setup and Mgt.csv#row-14 | User Story | Open PO Report_WD+1 US55 | blank | 7 stated; D365 F&O named | explicit |
| AP Setup and Mgt.csv#row-15 | User Story | YTD AP Aged Report | blank | 7 stated; D365 F&O named | explicit |
| AP Setup and Mgt.csv#row-16 | User Story | Report -Vendor Invoices - Paid | blank | acceptance criteria text is TBD | explicit |

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | `AP Setup and Mgt.csv` | all 15 stories | no |
| Consultant story excel | not supplied | | |
| Clarification file(s) | not supplied | | |
| Workshop prerequisite KB | not supplied | | |
| Transcript | not supplied | | |
| SDD / FDD / ADO discussion | not supplied | | |
| HS Open PO and YTD AP Aged formats | not supplied | 118148, 118150 field lists stay the acceptance-criteria text | |

## Story plan (user-story author)

No case plan was authored. Open blocking rows withhold the workbook. Cited application tokens stay as written: D365 F&O on 118148 and 118150, D365 on 103857, SK Global on 103851 AC5, Power BI on 103852 AC5, OCR tool on 103854 AC1, DocuSign on 111622 AC5, Veeva QMS on 111625 AC4. Fit-gap Option1 Invoice Capture and Option2 another OCR provider on 103854 are not acceptance criteria.

| Scenario ID | User story locator | Title | Acceptance criteria covered | Positive case | Exception case | Consultant traceability |
|-------------|--------------------|-------|-----------------------------|---------------|----------------|-------------------------|
| | | withheld | | | | |

## Scenarios

| Scenario ID | User story title | Story locator | Positive Case | Exception Case | Notes |
|-------------|------------------|---------------|---------------|----------------|-------|
| | | | | | no cases |

## Precondition alignment

| Test Case ID | Step 1 summary | Gap (if any) | Fix applied | Source locator |
|--------------|----------------|--------------|-------------|----------------|
| | | | | not run |

## Provenance table

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| RB-MSDTC-002 | One stated acceptance-criterion branch is one test case. Domain content comes from that story. | docs/intake/msd-test-case-rulebook.yaml | generation.case_model | explicit |
| US-103857 | Title and description name Adobe Sign. Acceptance criterion 1 names DocuSign. | AP Setup and Mgt.csv | AP Setup and Mgt.csv#row-8 | explicit |
| US-118336 | Acceptance criteria cell is TBD. | AP Setup and Mgt.csv | AP Setup and Mgt.csv#row-16 | explicit |
| US-103858 | State is Removed. Acceptance criterion 5 says Finance vs R&D/PLM ownership is confirmed before build. | AP Setup and Mgt.csv | AP Setup and Mgt.csv#row-9 | explicit |
| US-111625 | Acceptance criterion 4 says interface or manual update as agreed. Fit-gap note says the vendor onboarding decision is pending. | AP Setup and Mgt.csv | AP Setup and Mgt.csv#row-13 | explicit |

## Open DQ

This table is a view of `artifacts/intake/test_cases/2026-11-24-msd-open-dq.json`. The JSON wins if the table disagrees.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-MSDTC-APP-001 | missing_application | true | open | Which application should the tester open for each accounts payable step that does not name one? |
| DQ-MSDTC-SIGN-103857 | uncited_term | true | open | Adobe Sign or DocuSign for story 103857? |
| DQ-MSDTC-AC-118336 | uncited_term | true | open | What observable results replace TBD on story 118336? |
| DQ-MSDTC-SCOPE-103858 | scope_boundary | true | open | Include Removed story 103858, and is the owner Finance or R&D/PLM? |
| DQ-MSDTC-VEEVA-111625 | uncited_term | true | open | Write story 111625 now, and is the Veeva update an interface or a manual update? |
| DQ-MSDTC-OPT-001 | missing_optional_input | false | open | Which optional sources should be attached? |
| DQ-MSDTC-EX-103849 | missing_exception_evidence | false | open | What should the business do when that step fails? |
| DQ-MSDTC-EX-103852 | missing_exception_evidence | false | open | What should the business do when that step fails? |
| DQ-MSDTC-EX-103855 | missing_exception_evidence | false | open | What should the business do when that step fails? |
| DQ-MSDTC-EX-111622 | missing_exception_evidence | false | open | What should the business do when a duplicate vendor match is found? |
| DQ-MSDTC-EX-111624 | missing_exception_evidence | false | open | What should the business do when that step fails? |
| DQ-MSDTC-EX-118148 | missing_exception_evidence | false | open | What should the business do when that step fails? |
| DQ-MSDTC-EX-118150 | missing_exception_evidence | false | open | What should the business do when that step fails? |

## Cases written after waiver

The operator waived DQ-MSDTC-APP-001, DQ-MSDTC-SIGN-103857, DQ-MSDTC-AC-118336, DQ-MSDTC-VEEVA-111625, and DQ-MSDTC-SCOPE-103858. 79 cases were written for 14 stories. Story 118336 has no case because its acceptance criteria text is TBD. Application tokens appear only where the story names them. Story 103857 AC1 uses the DocuSign wording in that criterion. Story 111625 AC4 does not choose interface or manual. Story 103858 does not name Finance or R&D/PLM as the owner.

## Workflow status

`workflow_status: BLOCKED`

| Field | Value |
|-------|-------|
| blocking_row_count | 1 |
| open_blocking_ids | DQ-TC-APPROVAL-001 |
| gate_reason | open_blocking |
| shape status | PASS |

```
Action Required:
Answer or waive DQ-TC-APPROVAL-001. Choose Approve, Reject, or Review First.
```

## Validation

- [x] `scripts/validate-msd-test-case-xlsx.py` records `workflow_status` BLOCKED and shape PASS
- [x] `workflow_status` is `COMPLETE` only when the Open DQ gate exit is 0
- [x] No bootstrap execution-plan content copied into cells
- [x] A `BLOCKED` report lists the open blocking ids and does not use the completion banner
