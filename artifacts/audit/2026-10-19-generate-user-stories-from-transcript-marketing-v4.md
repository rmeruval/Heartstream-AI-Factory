# Agent Audit — /generate-user-stories-from-transcript — marketing-v4

| Field | Value |
|-------|-------|
| **Date** | 2026-10-19 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | CSV, workshop scope, SOW coverage, and MSD365 entity checks passed. INVEST scorecard all Pass. 43 of 43 stories matched to SOW features. |

## What

Fourth version of the Marketing Day 03 usecase, written only under `artifacts/intake/2026-10-19-marketing-usecase-v4/`.

- Public Excel: `artifacts/intake/2026-10-19-marketing-usecase-v4/2026-10-19-user-stories-from-transcript.xlsx` — Workshop, 6 SOW Features, 43 User Stories, 10 Issues.
- INVEST scorecard: `artifacts/intake/2026-10-19-marketing-usecase-v4/2026-10-19-invest-scorecard.csv`.
- Each User Story is one testable outcome. Azure DevOps push was not run.

## Why

The operator supplied the 30 September 2026 Marketing transcript, minutes, and pre-read; required every User Story to be a testable outcome; asked for a new intake folder as the 4th usecase version; and instructed this run not to push to Azure DevOps.

## How

- Output-path gate on the v4 folder paths was CLEAR (operator **new**).
- Normalized the docx, pptx, and pdf into the v4 folder. `scripts/intake-safety-scan.py` on those three text files exited 0. Binary Office and PDF scans were not the corpus (compressed bytes match card-shaped digit patterns).
- No separate prerequisite file. Scope is the pre-read (DQ-PREREQ-001).
- One story per independently verifiable outcome. Excerpts are spans of the v4 transcript and minutes. `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py` and `artifacts/work-items/SOW.json`.
- `scripts/push-user-stories-to-ado.py` was not run.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | v4 CLEAR | gate before writes |
| Normalized intake safety | CLEAN, exit 0 | transcript, pre-read, and minutes text |
| Workshop scope | PASS, 43 stories | `2026-10-19-user-story-workshop-scope-validation.json` |
| SOW coverage | PASS, 6 topics | `2026-10-19-sow-coverage-validation.json` |
| MSD365 entity scope | PASS | `2026-10-19-user-story-entity-scope-validation.json` |
| CSV rulebook | PASS, 54 rows | `2026-10-19-user-story-csv-validation.json` |
| INVEST | 43 Pass; no dimension below 5; overall at least 7 | `2026-10-19-invest-scorecard.csv` |
| Mapping | 43 matched, 0 unmatched, no Epic rows | `2026-10-19-work-item-mapping-log.json` |
| ADO push | Skipped by operator | DQ-ADO-SKIP |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; pre-read is the scope document.
- DQ-MOM-V4-001 — minutes place social media after email; the transcript treats social media as already in use. No story states a social-media go-live.
- DQ-ADO-SKIP — Azure DevOps push was not run.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-19-marketing-usecase-v4/2026-10-19-user-stories-from-transcript.xlsx`.
