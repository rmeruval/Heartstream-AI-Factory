# Agent Audit — /generate-user-stories-from-transcript — marketing-v2

| Field | Value |
|-------|-------|
| **Date** | 2026-10-19 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | CSV, workshop scope, SOW coverage, and MSD365 entity checks passed. INVEST scorecard all Pass. 42 of 42 stories matched to SOW features. |

## What

- Public Excel: `artifacts/intake/2026-10-19-user-stories-from-transcript-v2.xlsx` (Workshop, 6 SOW Features, 42 User Stories, 10 Issues).
- INVEST scorecard: `artifacts/intake/2026-10-19-invest-scorecard-v2.csv`.
- Knowledge base, extraction notes, coverage ledger, rows JSON, working CSV, and validation reports under `artifacts/intake/` with a `-v2` suffix.
- Azure DevOps push was not run.

## Why

Operator asked for user stories from the 30 September 2026 Marketing workshop transcript, pre-read, and minutes, chose a new output set, and instructed this run not to push the stories to Azure DevOps.

## How

- Normalized the docx, pptx, and pdf, then ran `scripts/intake-safety-scan.py` on those text files (exit 0).
- Stories were written from transcript statements, with minutes marked corroborated or silent. Seven cross-pass duplicates were dropped and recorded on the coverage ledger. `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py` and `artifacts/work-items/SOW.json`.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | v2 CLEAR | gate JSON before v2 writes |
| Normalized intake safety | CLEAN, exit 0 | transcript, pre-read, and minutes text |
| Workshop scope | PASS, 42 stories | workshop-scope validator |
| SOW coverage | PASS, 6 topics | sow-coverage validator |
| MSD365 entity scope | PASS | entity-scope validator |
| CSV rulebook | PASS, 53 rows | `2026-10-19-user-story-csv-validation-v2.json` |
| INVEST | 42 Pass, none below 5, overall at least 7.3 | `2026-10-19-invest-scorecard-v2.csv` |
| Mapping | 42 matched, 0 unmatched, no Epic rows | `2026-10-19-work-item-mapping-log-v2.json` |
| ADO push | Skipped by operator | DQ-ADO-SKIP |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-V2 | Each User Story cites a transcript span, a prerequisite id, a SOW code, and minutes support. | rows JSON plus normalized transcript and minutes | explicit |

## Open items

- DQ-PREREQ-001: pre-read used as the only scope document.
- DQ-AREA-001: area path `Day 2 IT Program\HeartStream\Workshop` comes from the work-item catalog, not from the transcript. The pre-read calls the session Day 03.
- DQ-MKT-V2-04-01: social-media channel timing is not agreed between the transcript and the minutes.
- DQ-ADO-SKIP: no push on this run.

## Next command

`/generate-test-cases-from-user-stories`
