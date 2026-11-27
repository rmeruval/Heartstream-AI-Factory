# Agent Audit — /generate-user-stories-from-transcript — marketing

| Field | Value |
|-------|-------|
| **Date** | 2026-10-23 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | CSV, workshop scope, SOW coverage, and MSD365 entity checks passed. INVEST scorecard all Pass. 47 of 47 stories matched to SOW features. ADO push held. |

## What

Marketing Day 03 user stories from the 30 September 2026 workshop.

- Public Excel: `artifacts/intake/2026-10-23-user-stories-from-transcript.xlsx` — Workshop, 6 SOW Features, 47 User Stories, 10 Issues.
- INVEST scorecard: `artifacts/intake/2026-10-23-invest-scorecard.csv`.
- Azure DevOps was not updated on this run.

## Why

The operator supplied the Marketing transcript, minutes, and pre-read and invoked `/generate-user-stories-from-transcript`.

## How

- Output-path gate for the 2026-10-23 paths was CLEAR.
- Normalized the docx, pptx, and pdf. `scripts/intake-safety-scan.py` on those three text files exited 0.
- No separate prerequisite file. Scope is the pre-read (DQ-PREREQ-001).
- The normalized transcript is identical to the 20 October extract. Minutes and pre-read differ only by blank lines between pages and slides. Every transcript excerpt and corroborated minutes excerpt is a span of the 23 October text.
- `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py` and `artifacts/work-items/SOW.json`.
- ADO push was not run. The same workshop was already created as Heartstream_agile work items 1717–1780. The token was not read and was not written to this audit.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR | gate before writes |
| Normalized intake safety | CLEAN, exit 0 | transcript, pre-read, and minutes text |
| Workshop scope | PASS, 47 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 58 rows | `2026-10-23-user-story-csv-validation.json` |
| INVEST | 47 Pass; lowest dimension 6; overall at least 7.3 | `2026-10-23-invest-scorecard.csv` |
| Mapping | 47 matched, 0 unmatched, no Epic rows in the workbook | `2026-10-23-work-item-mapping-log.json` |
| ADO push | Held | DQ-ADO-001 |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-20261023 | Each User Story cites a transcript span, a pre-read scope id, and minutes support of corroborated or silent. | transcript, pre-read, minutes | explicit |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; the pre-read is the scope document.
- DQ-MOM-001 — minutes place social media with future channels; the transcript says social posts are already in use. No story states a social-media go-live.
- DQ-AREA-001 — the transcript does not name an ADO area path. The Workshop row uses the catalog area path `Day 2 IT Program\HeartStream\Business E2E flow`.
- DQ-ADO-001 — push held so this run does not create a second copy of work items 1717–1780. Confirm if a new Heartstream_agile push is required.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-23-user-stories-from-transcript.xlsx`.
