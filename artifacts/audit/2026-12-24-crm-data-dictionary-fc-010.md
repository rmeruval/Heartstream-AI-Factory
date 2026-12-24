# Audit: CRM Data Dictionary FC-010 (2026-12-24)

## What
Resolved FC-010 on `UST-SP-HS_D365CE_Data_Dictionary_WithMockups.xlsx` from the parent Feature FDD of user story 116775.
Backup before this pass: `artifacts/intake/2026-12-24-UST-SP-HS_D365CE_Data_Dictionary_WithMockups.pre-fc010.xlsx`.

## Why
The operator instructed that when a user story has a parent Feature, that Feature's FDD is referred. The operator then named the parent Feature of 116775 as Contact & Account Management.

## How
Parent Feature: Contact & Account Management, Feature 115274.
Source: `docs/intake/fdd/OOB_BPM_5.md` section 7.1.

Cited rule written:
- Sales users qualify a B2B lead by selecting an existing account or creating a new account.
- A new account created through lead qualification defaults to Draft.
- Lead qualification is not dependent on account validation or approval.
- Qualification links the opportunity and the relevant contact to the selected or newly created account.

Workbook writes:
- `Factory Conflicts` FC-010 set to RESOLVED from OOB_BPM_5 section 7.1.
- Lead `Customer Type` validation note updated with the same rule.
- Account `Status Reason` comment records that a new qualification account defaults to Draft. The existing Draft default on that field was left in place.
- `Factory Alignment` summary updated.

FDD 67 was not used for this rule. Workshop tenant was not used. The 116775 story dump is still not in this checkout; the parent Feature FDD quotes the story.

The FDD 7.1 configuration note says requiring an existing account and suppressing automatic account creation need process configuration and calls that an open decision in Section 12. Section 12 lists other open decisions and does not list that qualification rule. The proposed solution and the 116775 test scenarios state the select-or-create Draft rule. That cited proposed solution was written.

Skipped rows remain: FC-016, FC-018.

## Validation
- Intake safety on the updated workbook: CLEAN, exit 0.
- Workbook opens; 52 sheets.
- Mockup merged-cell counts unchanged: Mockup 4 Account 60, Mockup 17 Case (Incident) 198.
- No formulas in the workbook.
- Spot checks: FC-010 RESOLVED; Lead Customer Type cites OOB_BPM_5 7.1; Account Status Reason still lists Draft as default.

## Workflow status
COMPLETE for this dictionary conflict pass. FC-010 is resolved. FC-016 and FC-018 remain skipped by the operator.

## Manual Effort Summary
This was not a public slash command. No Open DQ register was opened. Human review remains for skipped rows FC-016 and FC-018, and for the existing Account Status Reason consultant QUERY about Pending Finance.

## Workflow Metrics Summary
Model and token counts: not reported. This turn was not a public-command metrics run.

## Open Items
- FC-016 skipped.
- FC-018 skipped.
- Account Status Reason consultant QUERY about Draft / Pending Finance / Active / Rejected remains on the Account sheet. That QUERY is separate from FC-010.

## Next command
Not a public command. The CRM data dictionary conflict pass is complete except for the skipped rows.
