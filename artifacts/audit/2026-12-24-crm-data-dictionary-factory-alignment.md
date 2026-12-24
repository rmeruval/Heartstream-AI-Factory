# Audit: CRM Data Dictionary factory alignment (2026-12-24)

## What
Updated `UST-SP-HS_D365CE_Data_Dictionary_WithMockups.xlsx` from the current HeartStream AI Factory checkout.
Backup of the pre-update workbook: `artifacts/intake/2026-12-24-UST-SP-HS_D365CE_Data_Dictionary_WithMockups.original.xlsx`.

## Why
The operator asked to update the CRM Data Dictionary by analysing the current factory repo.

## How
Read-only sources:
- `.cursor/skills/crm-sitemap-map/SKILL.md` (tenant tours 2026-10-27 through 2026-12-03)
- `docs/intake/fdd/OOB_BPM_5.md`, `67.md`, `OOB_BPM_14.md`, `140.md`, `142.md`, `OOB_BPM_7.md`, `OOB_BPM_6.md`
- `inputs/design/CRM/SDD/HeartStream_D365_CRM_SDD.docx` (version 0.9, Draft for Review)
- `docs/intake/d365-application-registry.yaml`

Changes written into the workbook:
- Added `Factory Alignment` and `Factory Conflicts` sheets.
- Completed `List of Tables` and recorded sitemap-only / SDD-only tables without inventing field sheets.
- Corrected Account Category typo; set Account Name and Account Number mandatory from tenant and FDD evidence.
- Added tenant-observed Account, Lead, Opportunity, Case, and Installed Base fields that the dictionary lacked.
- Added FDD-cited Lead Customer Type, Evaluation, Full Name, and Opportunity Lost Revenue / closure fields.
- Recorded Customer Insights as unpublished on the cited tours.
- Left conflicting option lists unchanged and marked `BLOCKED_CONFLICT`.

Logical names were written only when a factory file already cited them.

## Validation
- Intake safety on the updated workbook: CLEAN, exit 0.
- Workbook opens; 52 sheets; mockup merged-cell counts unchanged on Mockup 4 Account (60) and Mockup 17 Case (Incident) (198).
- Spot checks: Account Category typo, Lead factory rows, Opportunity Topic/Currency mandatory, Case Brief Summary, Installed Base Service Partner.

## Workflow status
COMPLETE for the dictionary update. Open source conflicts remain on `Factory Conflicts` (FC-001 to FC-018) and need a business decision. They were not resolved by this update.

## Manual Effort Summary
This was not a public slash command. No Open DQ register was opened. Human review is still required for the 18 recorded conflicts and for proposed consultant fields that no FDD, SDD, or tenant tour confirms.

## Workflow Metrics Summary
Model and token counts: not reported. This turn was not a public-command metrics run.

## Open Items
- FC-001 Account Category option lists
- FC-002 Account Type vs Relationship Type
- FC-004 Contact Account vs Company
- FC-005 Lead Source values
- FC-006 Lead purchase fields vs tenant form
- FC-010 B2B qualification account rule (FDD 67 vs OOB_BPM_5)
- FC-011 Opportunity stage lists
- FC-012 Opportunity partner / segment / ZINFI fields vs tenant form
- FC-013 Lost close reasons and Lost Revenue
- FC-015 Case Origin options
- Remaining QUERY rows on Factory Conflicts

## Next command
Review `Factory Conflicts` and confirm which source wins for each BLOCKED_CONFLICT row. Then `/generate-test-cases-from-user-stories` can use the updated dictionary as the field inventory.
