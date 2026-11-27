# Transcript story extraction — WS-08 Fixed Assets

Date: 2026-10-31

The Feature catalog question `DQ-US-FA-CATALOG-001` is waived. Stories are not filed under the Customer Service topics in `SOW.json`. Waived business facts are omitted: approval hierarchy, capitalization enforcement method, Day 1 book list, named asset groups, construction-in-progress method, insurance, location-change history, scrap residual value, and scrap cash flow.

## Traceability

| Title | Prerequisite | Transcript locator | MoM | sow_refs |
|-------|----------------|--------------------|-----|----------|
| Maintain the fixed asset register | OBJ-001, MOD-006 | 2:24 Sandeep | corroborated | none |
| Acquire fixed assets from purchase orders | OBJ-002, MOD-002, MOD-007 | 2:24 Sandeep | corroborated | none |
| Apply a USD 5000 capitalization threshold | MOD-004 | 8:16 Stephen | corroborated | none |
| Require a fixed asset group for each entity | OBJ-001, MOD-004, MOD-006 | 6:16 Balasubramaniam | corroborated | none |
| Set life and residual value on the asset | MOD-003, MOD-006 | individual-asset discussion | corroborated | none |
| Default accounts from posting profiles | OBJ-001, MOD-003 | posting profile demonstration | corroborated | none |
| Calculate monthly straight-line depreciation | MOD-003, MOD-008 | 8:56 Sandeep | corroborated | none |
| Skip a depreciation-run approval workflow | MOD-008 | 32:41 Stephen | corroborated | none |
| Record the physical location of an asset | MOD-006 | 35:05 Swapna | corroborated | none |
| Scrap a fixed asset | OBJ-002, MOD-005, MOD-008 | 2:24 Sandeep | corroborated | none |
| Review the fixed asset roll-forward | MOD-008 | 2:05:26 Swapna | corroborated | none |
| Identify assets where depreciation is not running | MOD-008 | 1:10:17 Sandeep | corroborated | none |
| Load existing assets in one migration | MOD-006 | 2:16:37 Anilkumar | corroborated | none |
| Create fixed assets from Excel | MOD-006 | Open in Excel demonstration | corroborated | none |
| Use one fixed asset process for every entity | OBJ-001, OBJ-002 | 2:12:12 Rajasekhar | corroborated | none |

## Out of scope / excluded

Sale, partial sale, intercompany transfer, leased assets, write-up, write-down, and replacement cost are not current requirements (minutes decision 7). Insurance, the approval hierarchy, the group catalog, Day 1 books, the construction-in-progress method, location-change history, scrap residual value, scrap cash flow, and the capitalization enforcement method were waived and are omitted.

## Viewpoint

Role: Finance Analyst. Domain: Finance. Title 3, Description, and acceptance criteria are written from that viewpoint. The As a actor stays the HeartStream finance owner named in the workshop. Operator choice for the output path: new. This set is the v2 path. The earlier 2026-10-31 files were not overwritten.
