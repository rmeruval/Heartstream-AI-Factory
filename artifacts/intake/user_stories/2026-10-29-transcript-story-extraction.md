# Transcript story extraction — Service to Resolution — 2026-10-29

Facilitator notes were supplied in place of a spoken transcript. Scope is the pre-read deck (DQ-PREREQ-001). Slide 2 is the Feature BPM and the SOW.

## Sources

| Role | Path |
|------|------|
| Transcript | `Customer Service - Service to Resolution 10-29-2026 Facilitator Notes.pdf` |
| Normalized transcript | `artifacts/intake/.pipeline/2026-10-29-service-to-resolution-transcript.txt` |
| Minutes | `HeartStream_Service_to_resolution_workshop_10-29-2026_MOM.docx` |
| Pre-read / scope | `D365_Customer Service_ServiceToResolution-10-29-2026 Deck.pptx` |
| Feature BPM | `artifacts/intake/.pipeline/2026-10-29-service-to-resolution-feature-bpm.json` |

## Result

26 User Stories, 5 Issues, 5 Tasks. All 26 stories matched a slide 2 feature. Validators: workshop scope PASS, SOW coverage PASS, business entity PASS, CSV PASS.

INVEST scorecard: 2 Pass, 24 Needs Refinement. The scorer marks Testable below 5 unless the criteria say must, should, given, when, or then, and Estimable below 5 unless the text has a digit or the words field, rule, api, screen, or validation. Those words were not added where the notes do not use them.

## Open DQ (not resolved into a story)

| ID | Conflict | What was left out |
|----|----------|-------------------|
| DQ-PREREQ-001 | No separate prerequisite file | Scope is the pre-read deck |
| DQ-SOW-001 | Slide 2 Workshop cell is blank for annexure 454 | Coverage key is 454. No WS-CE code was invented |
| DQ-MOM-003 | Notes say NTC receives North America BLS complaints. Minutes say MTC | The BLS story does not name the center |
| DQ-MOM-004 | Notes say escalation to PSC. Minutes say PSE | The classification story does not name the destination |
| DQ-MOM-005 | Notes say DEFOA. Minutes say DOA | The warranty story does not name that claim type |
| DQ-MOM-006 | Notes say ALS devices are purchased by FHIR. Minutes say fire departments | The buyer name is not in a story |
| DQ-MOM-007 | Notes say Amazon Web Services. Minutes say Amazon | The as-shipped story does not pick the seller name |
| DQ-MOM-008 | One note says MCP for all products. The December 1 note and the minutes say MTC | Both excerpts are kept. The story states the December 1 MTC facts and that the call center handles all products |
| DQ-MOM-009 | Follow-up says confirm the as-shipped approach with Connor. Minutes say Konner | That task was not created |
| ASSUMPTION-AREA-001 | The notes do not name an ADO area path | Workshop Area Path is the configured project `Heartstream_agile` |

## Out of scope / not a user story

- Entitlement and SLA differences (pre-read only).
- Named lifecycle stages, delivery milestones, and KPI dashboards (pre-read questions; the notes say users filter standard data).
- E-commerce chatbot and direct CRM connection (discussed, not confirmed). Recorded as an Issue.
- Case subtype list (discussed, final mapping not confirmed). Recorded as an Issue.
- Call-center integration itself is not decided. The one-API rule is a story. The undecided integration is an Issue.
- China, Japan, and the EU e-commerce responsible party. Recorded as an Issue.
- PSDR scenarios are not established and were sent offline. The request after a case is opened is a story. The undefined scenarios are an Issue.

## Traceability

Each User Story in `artifacts/intake/2026-10-29-user-story-rows.json` has `prerequisite_refs`, a facilitator-notes excerpt, `mom_support` corroborated, `sow_refs`, and MSD365 `CRM / Customer Service / Service to Resolution`.
