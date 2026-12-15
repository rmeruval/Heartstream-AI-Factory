# MSD test-case extraction — data (19).csv

| Field | Value |
|-------|-------|
| Date | 2026-12-08 |
| Source | `data (19).csv` |
| Stories | 5 |
| Groups | 5 |
| Workflow | BLOCKED before case authoring |

## Stories

| Story ID | Locator | Title |
|----------|---------|-------|
| 116767 | data (19).csv#row-2 | Sales users can capture deal-specific contact roles for each opportunity. |
| 116917 | data (19).csv#row-3 | Sales users can create opportunities directly for existing customers. |
| 116918 | data (19).csv#row-4 | Opportunities follow one global sales-stage process. |
| 116920 | data (19).csv#row-5 | Closed opportunities capture complete win-loss details. |
| 116937 | data (19).csv#row-6 | Opportunity communication is visible in timeline. |

`grouping_key` is each story locator. `business_process` is each story title. Parent work item 115276 is on the source rows. No Feature title is on those rows.

## Application citation

Titles, descriptions, and acceptance criteria do not name Microsoft Dynamics, Dynamics 365, D365, or Dynamics as the application a tester opens. Story 116917 names `HS D365CE_Business_Data_Dictionary.xlsx`. That file name is not the application. Blocking `DQ-TC-APP-001` (`missing_application`) is open. No case JSON and no workbook were written.

## Requirement layer

`scripts/cursor_tc_requirement_layer.py prepare` returned `generation_gate: CLEAR`. No source contradiction withholds the workbook. The gap register records non-blocking `missing_security` rows GAP-001 through GAP-004 on story 116767. Those rows do not stop Act.
