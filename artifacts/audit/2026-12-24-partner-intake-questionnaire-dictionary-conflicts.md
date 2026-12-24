# Audit: Partner intake questionnaire dictionary conflict resolution (2026-12-24)

## What
Recorded the operator choice that the CRM data dictionary governs questionnaire conflicts QC-001 through QC-005. Rebuilt `docs/intake/questionnaire` so generation uses cited dictionary facts for QC-002, QC-003, QC-004, and QC-005. QC-001 remains open because the dictionary Brief summary row disagrees with itself.

No user-story workbook was supplied. No test-case workbook was written.

## Why
The operator answered the five questionnaire-versus-dictionary conflicts with: `Choose data dictionary for these conflicts`.

## How
- Wrote `docs/intake/questionnaire/conflict-resolutions.json`.
- Applied those resolutions in `scripts/partner_intake_questionnaire_kb.py` and `scripts/build_partner_intake_questionnaire_kb.py`.
- Requirement-layer gaps now open only for an open conflict. QC-001 asks which dictionary length governs.
- QC-004 dictionary age and sex lists settle the overlapping Q47a/Q47b Open Item. Q32c occupation list stays open.
- Intake safety on rebuild: CLEAN, exit 0.
- `scripts/test_partner_intake_questionnaire_kb.py`: PASS.
- `scripts/test_cursor_tc_requirement_layer.py`: PASS.

## Validation
- QC-002: Lookup `hscrm_installbaseid`, Targets Install Base.
- QC-003: `hscrm_partnerreferencenumber`, Non Mandatory in Dynamics CRM but editable.
- QC-004: Child(Under 18), Adult, Older Adult (65+), Unknown and Male, Female, Unknown.
- QC-005: dedicated dictionary fields for Q18, Q35, Q36, Q41, Q43, Q44, Q45, Q50.
- QC-001: Description `Maximum 200 characters` versus Additional Data `Max length: 150`. Neither length was selected.

## Workflow status
BLOCKED. QC-001 dictionary length is still open. Test-case generation waits for a user-story workbook or a Feature ID.

## Manual Effort Summary
This was not a public slash command. No Open DQ register was opened. The operator chose the data dictionary. One remaining operator question is the QC-001 length.

## Workflow Metrics Summary
Model and token counts: not reported. This turn was not a public-command metrics run.

## Open Items
- QC-001 Brief summary: dictionary Description `Maximum 200 characters` versus Additional Data `Max length: 150`
- Open Items: help text permanence, post-submit service report, submission reference, Veeva occupation list
- B2B portal is not a registered Playwright application. Portal click paths stay blocking until confirmed.

## Next command
`/generate-test-cases-from-user-stories` with the user-story workbook or Feature ID for the matching stories, after QC-001 length is answered or waived.
