# MSD test-case extraction — 2026-12-04

Source: `data (19).csv`. Intake-safety exit 0. Output-path gate CLEAR. Five user stories extracted to `artifacts/intake/test_cases/2026-12-04-msd-source-stories.json`. Requirement layer `generation_gate` CLEAR. Non-blocking gap rows GAP-001 through GAP-004 do not withhold the workbook.

`DQ-TC-APP-001` is waived. Operator message: "waive". Application / ISV is blank. No application token is confirmed.

`DQ-TC-DATA-001` is answered Approve. The approved pretest block is on each case. The public workbook is `artifacts/intake/test_cases/2026-12-04_TestCases_data (19).xlsx` (5 scenarios, 32 cases, validator PASS). Traceability is `artifacts/intake/test_cases/2026-12-04-cursor-requirement-traceability.xlsx`. `DQ-TC-APPROVAL-001` is open. No Azure DevOps push.

Non-blocking `DQ-TC-OOB-FIELDS-001` asks which fields to enter on the email, phone call, appointment, note, and task forms. Those cases use `Enter the required fields using Test Data.`

| Story ID | Locator | Title | Cases |
|----------|---------|-------|-------|
| 116767 | data (19).csv#row-2 | Sales users can capture deal-specific contact roles for each opportunity. | TC-116767-001 through TC-116767-004 |
| 116917 | data (19).csv#row-3 | Sales users can create opportunities directly for existing customers. | TC-116917-001 through TC-116917-005 |
| 116918 | data (19).csv#row-4 | Opportunities follow one global sales-stage process. | TC-116918-001 through TC-116918-005 |
| 116920 | data (19).csv#row-5 | Closed opportunities capture complete win-loss details. | TC-116920-001 through TC-116920-010 |
| 116937 | data (19).csv#row-6 | Opportunity communication is visible in timeline. | TC-116937-001 through TC-116937-008 |
