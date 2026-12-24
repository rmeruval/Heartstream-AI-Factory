# Audit: CRM FDD knowledge base (2026-12-24)

## What
Converted the seven confirmed CRM functional design documents into a feature knowledge base and a lookup skill so `/generate-test-cases-from-user-stories` can answer a user-story clarification from the matching FDD.

Word sources, copied into `inputs/design/CRM/FDD/`:
- `67-Lead_Scoring_Qualification_FDD_V 01.docx`
- `140-Unified Customer Service Operations FDD_v1.1.docx`
- `142 - Customer 360 & Interaction Timeline_FDD.docx`
- `OOB_BPM_5-Contact_Account_Management_FDD_v1.1.docx`
- `OOB BPM 6 - Case Handling Operating Model_FDD 1.docx`
- `FDD - OOB BPM 7 Case Work Management_V1.2.docx`
- `OOB_BPM_14-Opportunity_to_Close_Orchestration_FDD_v1.1.docx`

Knowledge base: `docs/intake/fdd/catalog.json` plus `{67,140,142,OOB_BPM_5,OOB_BPM_6,OOB_BPM_7,OOB_BPM_14}.{json,md}`.

Skill: `.cursor/skills/crm-fdd-knowledge-base/SKILL.md` and `.claude/skills/crm-fdd-knowledge-base/SKILL.md`.

## Why
The operator supplied updated CRM Feature FDDs and asked that a Feature's user story, when given as test-case input, refer to that Feature's FDD. Clarifications should be answerable from those documents. The 2026-12-24 Lead Scoring test-case run had quoted cover-page lines and left story gaps open.

## How
- The Word files stay the source of truth. `scripts/build_fdd_knowledge_base.py` extracts headings, paragraphs, tables, business rules, and user-story traceability into JSON and a human markdown copy.
- `scripts/lookup_fdd_knowledge.py` matches one Feature to one FDD. A story lookup returns that story's heading, the FDD sections named on its traceability row, feature-wide rules that share the story vocabulary, and table rows that name the story. A sibling story heading is not attached.
- Numbered subsection lines that Word stored as body text, such as `5.1 116761`, are promoted to sections so Contact & Account Management keeps each story's design apart.
- `/generate-test-cases-from-user-stories` loads the skill after the design-document resolver. The requirement layer reads the matching knowledge base, uses cited passages as context that can settle a story gap, and does not turn FDD sentences into operator questions. `prepare` rebuilds the knowledge base when a Word-file hash no longer matches.
- A gap stays open when the FDD is silent, points at the data dictionary without listing the fields, or says the fact is awaiting confirmation. A story/FDD contradiction stays blocking. Another Feature's FDD is not borrowed.
- Intake-safety scans each extracted FDD text. Exit 2 or exit 1 stops the knowledge-base write. The prompt-probe pattern now matches the phrase `system prompt` and does not match the FDD sentence `When the system prompts that a potential duplicate exists`.

## Validation
- `python scripts/build_fdd_knowledge_base.py`: 7 documents. Intake-safety on each extract: CLEAN, exit 0.
- `python scripts/test_fdd_knowledge_base.py`: PASS. Catalog covers the seven Features. An unknown Feature does not borrow an FDD. Story 110464 returns section 4.1. Story 116533 does not receive 116534 or 116827. Story 116761 keeps the unique account ID sentence and does not receive the 116764 duplicate rule. The Case Work merge-prompt sentence stays in the knowledge base.
- `python scripts/test_resolve_design_documents.py`: ok. The seven CRM Feature titles each match one FDD.
- `python scripts/test_cursor_tc_requirement_layer.py`: PASS, including `test_fdd_knowledge_base_answers_a_story_gap`.

## Workflow status
COMPLETE for this factory knowledge-base update. This was not a public slash command.

## Manual Effort Summary
This was not a public slash command. No Open DQ register was opened. Human review is still required when an FDD says a fact is awaiting confirmation, or when it points at `HS D365CE_Business_Data_Dictionary.xlsx` without listing the fields.

## Workflow Metrics Summary
Model and token counts: not reported. This turn was not a public-command metrics run.

## Open Items
- Lead Scoring 110464: mandatory qualification fields are the dictionary fields marked mandatory. The FDD does not list them.
- Lead Scoring 110466: exact mandatory qualification conditions are pending business confirmation in the FDD.
- Opportunity 116767: the FDD lists deal-specific contact roles and also records that the final role list is open.
- Customer Service 116533: regional variations and several integration decisions stay Open in the FDD.
- FNO Feature FDDs are not in this update. `inputs/design/FNO/FDD` stays empty until those documents are confirmed.

## Next command
`/generate-test-cases-from-user-stories` on a CRM Feature workbook. The run loads the matching FDD knowledge base and answers a clarification from a cited passage when that passage states the missing fact.
