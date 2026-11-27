# Agent Audit — /generate-user-stories-from-transcript — marketing

| Field | Value |
|-------|-------|
| **Date** | 2026-10-20 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | CSV, workshop scope, SOW coverage, and MSD365 entity checks passed. INVEST scorecard all Pass. 47 of 47 stories matched to SOW features. ADO push created work items 1717–1780. |

## What

Marketing Day 03 user stories from the 30 September 2026 workshop.

- Public Excel: `artifacts/intake/2026-10-20-user-stories-from-transcript.xlsx` — Workshop, 6 SOW Features, 47 User Stories, 10 Issues.
- INVEST scorecard: `artifacts/intake/2026-10-20-invest-scorecard.csv`.
- Azure DevOps: Heartstream_agile work items 1717–1780 (1 Epic, 6 Features, 47 User Stories, 10 Issues). Result file `artifacts/intake/2026-10-20-ado-push-result.json` stores ids and edit URLs only.

## Why

The operator supplied the Marketing transcript, minutes, and pre-read and invoked `/generate-user-stories-from-transcript`.

## How

- Output-path gate for the 2026-10-20 paths was CLEAR.
- Normalized the docx, pptx, and pdf. `scripts/intake-safety-scan.py` on those three text files exited 0.
- No separate prerequisite file. Scope is the pre-read (DQ-PREREQ-001).
- One story per independently verifiable outcome. Duplicate statements of the same outcome were kept once. Excerpts are spans of the normalized transcript and minutes.
- `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py` and `artifacts/work-items/SOW.json`.
- `scripts/push-user-stories-to-ado.py` created the work items. The token was not written to this audit.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR | gate before writes |
| Normalized intake safety | CLEAN, exit 0 | transcript, pre-read, and minutes text |
| Workshop scope | PASS, 47 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 58 rows | `2026-10-20-user-story-csv-validation.json` |
| INVEST | 47 Pass; no dimension below 5; overall at least 7.3 | `2026-10-20-invest-scorecard.csv` |
| Mapping | 47 matched, 0 unmatched, no Epic rows in the workbook | `2026-10-20-work-item-mapping-log.json` |
| ADO push | 64 created, ids 1717–1780 | `2026-10-20-ado-push-result.json` |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-20261020 | Each User Story cites a transcript span, a pre-read scope id, and minutes support of corroborated or silent. | transcript, pre-read, minutes | explicit |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; the pre-read is the scope document.
- DQ-MOM-001 — minutes place social media with future channels; the transcript says social posts are already in use. No story states a social-media go-live.
- DQ-AREA-001 — the transcript does not name an ADO area path. The Workshop row uses the catalog area path `Day 2 IT Program\HeartStream\Business E2E flow`.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-20-user-stories-from-transcript.xlsx`.
