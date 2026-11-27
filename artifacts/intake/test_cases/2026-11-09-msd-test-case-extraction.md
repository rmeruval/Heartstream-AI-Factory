# User Story Excel → user-story test case extraction

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `artifacts/intake/2026-10-31-user-stories-from-transcript-v2.xlsx` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-09 |

Intake-safety on the converted workbook CSV exited 0. Output-path gate was CLEAR. Fifteen user stories, one scenario each. Twenty-three test cases.

## Supplemental inputs

| Source type | Path | Used for | Post-workshop clarification? |
|-------------|------|----------|------------------------------|
| Primary User Story Excel | `artifacts/intake/2026-10-31-user-stories-from-transcript-v2.xlsx` | Story text and acceptance criteria | No |
| Feature push result | `artifacts/intake/2026-11-04-ado-push-result.json` | User Story ids 2465–2479 and Feature 2464 | No |

Consultant stories, clarification notes, and a transcript were not attached. `DQ-TC-ENRICH-001` is non-blocking.

## Story plan

| Scenario | Locator | Title | Positive | Exception |
|----------|---------|-------|----------|-----------|
| 1 | row 4 | Maintain the fixed asset register | TC01-P01 | none |
| 2 | row 5 | Acquire fixed assets from purchase orders | TC02-P01 | TC02-N01 inventory cost |
| 3 | row 6 | Apply a USD 5000 capitalization threshold | TC03-P01 | TC03-N01 Australia and Japan |
| 4 | row 7 | Require a fixed asset group for each entity | TC04-P01 | TC04-N01 US default group |
| 5 | row 8 | Set life and residual value on the asset | TC05-P01 | none |
| 6 | row 9 | Default accounts from posting profiles | TC06-P01 | none |
| 7 | row 10 | Calculate monthly straight-line depreciation | TC07-P01 | TC07-N01 minimum amount zero |
| 8 | row 11 | Skip a depreciation-run approval workflow | TC08-P01 | none; the stated absences are the positive path |
| 9 | row 12 | Record the physical location of an asset | TC09-P01 | none |
| 10 | row 13 | Scrap a fixed asset | TC10-P01 | TC10-N01 rather than sold; TC10-N02 local disposal |
| 11 | row 14 | Review the fixed asset roll-forward | TC11-P01 | none |
| 12 | row 15 | Identify assets where depreciation is not running | TC12-P01 | TC12-N01 not depreciated until the date is set |
| 13 | row 16 | Load existing assets in one migration | TC13-P01 | none |
| 14 | row 17 | Create fixed assets from Excel | TC14-P01 | none |
| 15 | row 18 | Use one fixed asset process for every entity | TC15-P01 | TC15-N01 no entity-specific deviation |

## Playwright gaps

Recorded on the last step of the positive case only.

| Case | Gap |
|------|-----|
| TC02-P01 | Sitemap not available for purchase orders. |
| TC03-P01 | Sitemap not available for the company list. |
| TC04-P01 | Sitemap not available for the company list. |
| TC05-P01 | Residual value was left unexplored. Depreciation rate was left unexplored. |
| TC06-P01 | Transaction type was left unexplored. |
| TC10-P01 | Sitemap not available for the scrap posting. |
| TC11-P01 | Sitemap not available for the Fixed asset roll forward report body. Export was left unexplored. |
| TC12-P01 | Sitemap not available for a report of assets where depreciation is not running. |
| TC13-P01 | Sitemap not available for the Data management Import page. |
| TC14-P01 | Open in Excel was left unexplored. Sitemap not available for Excel. |
| TC15-P01 | Sitemap not available for the company list. |

TC01-P01, TC07-P01, TC08-P01, and TC09-P01 have a full Playwright sequence. New, Delete, Post, Transfer, and Lend were not required by these acceptance criteria.

## Open DQ

`workflow_status: BLOCKED`

`blocking_row_count: 1`

`open_blocking_ids: DQ-TC-APPROVAL-001`

`gate_reason: open_blocking`

Non-blocking: `DQ-TC-ENRICH-001`, `DQ-TC-EXC-004`, `DQ-TC-EXC-008`, `DQ-TC-EXC-009`, `DQ-TC-EXC-012`, `DQ-TC-EXC-014`, `DQ-TC-EXC-016`, `DQ-TC-EXC-017`.

## Validation

Shape status PASS. Critical findings 0. Open DQ gate exit 2 because `DQ-TC-APPROVAL-001` is open.

```
Action Required:
Answer or waive DQ-TC-APPROVAL-001.
```
