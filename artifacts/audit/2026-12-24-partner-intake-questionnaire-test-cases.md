# Audit: Partner intake questionnaire for test-case generation (2026-12-24)

## What
Read `Partner_Intake_Questionnaire_Build_Rules_v1.0.xlsx` and wired it into `/generate-test-cases-from-user-stories` as a cited supplement for matching user stories.

Canonical copy: `inputs/design/CRM/QUESTIONNAIRE/Partner_Intake_Questionnaire_Build_Rules_v1.0.xlsx`.
Knowledge base: `docs/intake/questionnaire/partner-intake.json` and `partner-intake.md`.

No user-story workbook was supplied. No test-case workbook was written.

## Why
The operator asked to understand the questionnaire workbook, analyse how it can be used when a user story is provided, and use that document when creating test cases.

## How
- Intake safety on the five sheets: CLEAN, exit 0.
- Extracted 57 questions, 27 rules, 157 picklist rows, and 5 open items.
- Compared Case fields with `UST-SP-HS_D365CE_Data_Dictionary_WithMockups.xlsx` sheet `17.Case (Incident)` and recorded five BLOCKED_CONFLICT rows. Neither side was selected.
- A matching story (for example ADO 122834) attaches supplement `QNR-001`. A Lead Scoring story does not.
- `scripts/test_partner_intake_questionnaire_kb.py`: PASS.
- `scripts/test_cursor_tc_requirement_layer.py`: PASS.

## Validation
- Workbook sheets: Read Me, Questions, Rules, Picklists, Open Items.
- Document status: DRAFT. ADO remains the system of record.
- Smoke corpus: QNR applied only to `stories.json#row-1` (story 122834).

## Workflow status
COMPLETE for the factory alignment. Test-case generation waits for a user-story workbook or a Feature ID.

## Manual Effort Summary
This was not a public slash command. No Open DQ register was opened. Human review is still required for QC-001 to QC-005 and for the five Open Items.

## Workflow Metrics Summary
Model and token counts: not reported. This turn was not a public-command metrics run.

## Open Items
- QC-001 Brief summary 150 vs dictionary description 200
- QC-002 Serial number Long text vs Install Base lookup
- QC-003 Partner reference conditional required vs dictionary non-mandatory
- QC-004 Patient age and sex lists to be confirmed vs dictionary values
- QC-005 Additional Details labelled lines vs dedicated dictionary fields
- Open Items: help text permanence, post-submit service report, submission reference, Veeva occupation list, Veeva age and sex lists
- B2B portal is not a registered Playwright application. Portal click paths stay blocking until confirmed.

## Next command
`/generate-test-cases-from-user-stories` with the user-story workbook or Feature ID for the matching stories.
