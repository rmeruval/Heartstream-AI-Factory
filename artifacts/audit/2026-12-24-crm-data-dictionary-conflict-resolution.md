# Audit: CRM Data Dictionary conflict resolution (2026-12-24)

## What
Applied the operator's conflict answers to `UST-SP-HS_D365CE_Data_Dictionary_WithMockups.xlsx`.
Backup before this pass: `artifacts/intake/2026-12-24-UST-SP-HS_D365CE_Data_Dictionary_WithMockups.pre-resolution.xlsx`.
Original pre-factory backup remains `artifacts/intake/2026-12-24-UST-SP-HS_D365CE_Data_Dictionary_WithMockups.original.xlsx`.

## Why
The operator answered FC-001 to FC-018, then instructed:
- do not use the workshop tenant for comparison
- user stories are the first source of truth
- use the source the operator pointed to for each question

## How
Sources used:
- `Lead_Scoring.xlsx` stories 110465, 110466, 121020
- recorded story 116918 and 116920 acceptance text in `artifacts/intake/test_cases/data (19)/2026-12-08-msd-test-cases-working.csv`
- pointed FDDs: `docs/intake/fdd/OOB_BPM_5.md`, `67.md`, `OOB_BPM_14.md`, `140.md`
- original dictionary values where the operator pointed to the data dictionary

Workshop tenant / sitemap observations were not used to choose a side.

Resolved writes:
- FC-001 Account Category = B2B / B2C (FDD)
- FC-002 Account Type = End Customer, Partner, Both (FDD-119104)
- FC-003 Account Segment uses Home & Public Schools (FDD)
- FC-004 Contact parent label Account, optional including B2C (FDD)
- FC-005 Lead Source list from user story 110465 acceptance criteria
- FC-006 Lead Budget Amount, Purchase Timeframe, Purchase Process kept
- FC-007 B2C qualification does not require Company Name (story 121020)
- FC-008 Industry and Mobile Phone mandatory on the Lead (story 110466)
- FC-009 Product of Interest mandatory on the Lead (story 110466)
- FC-011 stages Develop, Propose, Decision, Commit, Negotiate & Close (FDD OOB BPM 14 section 5)
- FC-012 Opportunity Selling Partner, Market Segment / Vertical, ZINFI Opportunity / Deal ID kept
- FC-013 Status Reason Won, Cancelled, Outsold; Lost Revenue mandatory for Lost (story 116920)
- FC-014 Case Title restored from the data dictionary
- FC-015 Case Origin dictionary list kept
- FC-017 External Communication names from FDD 140

Skipped: FC-016, FC-018. Original dictionary App labels restored because FC-018 was skipped.

Tenant-only rows added in the earlier factory pass were removed where they had no FDD or story citation: Account Company, Relationship Type, Customer Group Id, Is One Time Customer, Ticker Symbol; Lead Company, Description, Source Campaign; Opportunity Budget Amount, Purchase Timeframe, Purchase Process, Forecast Category, Company.

## Validation
- Intake safety on the updated workbook: CLEAN, exit 0.
- Workbook opens; 52 sheets.
- Mockup merged-cell counts unchanged: Mockup 4 Account 60, Mockup 17 Case (Incident) 198.
- Spot checks: Account Category B2B/B2C; Account Type includes Both; Lead Source story list; Product of Interest; Case Title; External Communication FDD 140 names.

## Workflow status
BLOCKED. FC-010 remains open. Story 116775 is not in this checkout. FDD 67 and OOB_BPM_5 quote different 116775 texts. No qualification rule was written.

## Manual Effort Summary
This was not a public slash command. No Open DQ register was opened. Human review is still required for FC-010 and for the skipped rows FC-016 and FC-018.

## Workflow Metrics Summary
Model and token counts: not reported. This turn was not a public-command metrics run.

## Open Items
- FC-010: supply the 116775 user story dump (title, description, acceptance criteria).
- FC-016 skipped.
- FC-018 skipped.

## Next command
Not a public command. After the 116775 story dump is supplied, record the approved B2B qualification rule.
