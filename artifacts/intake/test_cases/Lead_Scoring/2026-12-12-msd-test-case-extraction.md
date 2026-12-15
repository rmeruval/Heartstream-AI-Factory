# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. `Lead_Scoring.csv` passed intake safety before extract. Layout comes from `docs/intake/msd-test-case-rulebook.yaml`.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `Lead_Scoring.csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-12-12 |
| Parent feature on the CSV | 115273 — 67 - Lead Scoring & Qualification |

## Operator sprint split

The operator assigned the 15 User Story rows to two sprints. Each sprint has its own workbook.

| Sprint | User Story ids | Cases |
|--------|----------------|-------|
| Sprint 1 | 110464, 110465, 110466, 110467, 110468, 110469, 110470, 110471 | 26 |
| Sprint 2 | 110473, 110475, 110476, 110477, 110478, 110479, 121020 | 37 |

## Source stories

| Locator | Id | Title |
|---------|----|-------|
| Lead_Scoring.csv | 110464 | Capture Complete Lead Inquiry Details for Consistent Qualification |
| Lead_Scoring.csv | 110465 | Configure Standardized Lead Sources for Tracking and Reporting |
| Lead_Scoring.csv | 110466 | Qualify Leads Using Mandatory Budget, Timeline, Buyer, Quantity, and Purchase-Intent Criteria |
| Lead_Scoring.csv | 110467 | Assign Leads to the Correct District Manager by Geography and Coverage |
| Lead_Scoring.csv | 110468 | Select and Assign the Best-Fit Distributor Partner to Each Lead |
| Lead_Scoring.csv | 110469 | [Zinfi] - Send Assigned Partner Leads and Handoff Details from Dynamics 365 to ZINFI |
| Lead_Scoring.csv | 110470 | [Zinfi] - Sync Partner Lead Status, Conversion, Loss, and Win/Loss Updates from ZINFI to Dynamics 365 |
| Lead_Scoring.csv | 110471 | Score and Prioritize Leads Using Configurable Business Criteria |
| Lead_Scoring.csv | 110473 | Restrict Lead Access and Editing by Region, Role, and Authorization |
| Lead_Scoring.csv | 110475 | Manage, Assign, and Collaborate on Enterprise Leads |
| Lead_Scoring.csv | 110476 | Configure Standardized Lead Disqualification Reasons for Consistent Reporting |
| Lead_Scoring.csv | 110477 | Reactivate Disqualified Leads and Return Them to Nurture |
| Lead_Scoring.csv | 110478 | Detect and Review Duplicate Leads Using email, phone number Information |
| Lead_Scoring.csv | 110479 | Enable Team Collaboration on Opportunities While Retaining One Owner |
| Lead_Scoring.csv | 121020 | Qualify B2C Lead Without Account Creation |

## Supplemental inputs

No SDD, FDD, ADO comment file, attachment, consultant workbook, or transcript was supplied. The named data dictionary and security matrix are not in this checkout. Cases that need those files are blocked shells.

## Plan

One scenario per user story. One case per stated branch, including blocked shells where the source does not state the outcome, the control, the list, or the file. Generation gate was clear. Derived rules BR-001 and BR-002 cover a generic authorized user and a generic unauthorized user for stories 110464 and 110477.
