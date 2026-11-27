# Agent Audit — /generate-user-stories-from-transcript — marketing-v3

| Field | Value |
|-------|-------|
| **Date** | 2026-10-19 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | CSV, workshop scope, SOW coverage, and MSD365 entity checks passed. INVEST scorecard all Pass. 43 of 43 stories matched to SOW features. |

## What

- Operator usecase folder: `artifacts/audit/2026-10-19-marketing-usecase-v3/` (3rd version of this Marketing workshop extract).
- Public Excel: `artifacts/intake/2026-10-19-user-stories-from-transcript-v3.xlsx` (copy in the usecase folder). Workshop, 6 SOW Features, 43 User Stories, 10 Issues.
- INVEST scorecard: `artifacts/intake/2026-10-19-invest-scorecard-v3.csv` (copy in the usecase folder).
- Knowledge base, extraction notes, coverage ledger, rows JSON, working CSV, and validation reports under `artifacts/intake/` with a `-v3` suffix.
- Azure DevOps push was not run.

## Why

Operator asked for user stories from the 30 September 2026 Marketing workshop transcript, pre-read, and minutes; required every User Story to be a testable outcome; chose a new 3rd-version folder under `artifacts/audit`; and instructed this run not to push the stories to Azure DevOps.

## How

- Normalized the docx, pptx, and pdf, then ran `scripts/intake-safety-scan.py` on those text files (exit 0). Output-path gate on v3 paths was CLEAR.
- Prerequisite knowledge base from the pre-read (DQ-PREREQ-001: no separate prerequisite file).
- One extraction pass per SOW.json row with grain `artifacts/intake/.pipeline/2026-10-19-v3-testable-outcome-grain.md`. Five cross-pass duplicates were dropped. `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py` and `artifacts/work-items/SOW.json`.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | v3 CLEAR | gate JSON before v3 writes |
| Normalized intake safety | CLEAN, exit 0 | transcript, pre-read, and minutes text |
| Workshop scope | PASS, 43 stories | `2026-10-19-user-story-workshop-scope-validation-v3.json` |
| SOW coverage | PASS, 6 topics | `2026-10-19-sow-coverage-validation-v3.json` |
| MSD365 entity scope | PASS | entity-scope validator |
| CSV rulebook | PASS, 54 rows | `2026-10-19-user-story-csv-validation-v3.json` |
| INVEST | 43 Pass, none below 6, overall at least 7.3 | `2026-10-19-invest-scorecard-v3.csv` |
| Mapping | 43 matched, 0 unmatched, no Epic rows | `2026-10-19-work-item-mapping-log-v3.json` |
| ADO push | Skipped by operator | DQ-ADO-SKIP |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-V3 | Each User Story is one independently testable outcome and cites a transcript span, a prerequisite id, a SOW code, and minutes support. | rows JSON plus normalized transcript and minutes | explicit |

## Open items

- DQ-PREREQ-001: pre-read used as the only scope document.
- DQ-AREA-001: area path `Day 2 IT Program\HeartStream\Workshop` comes from the work-item catalog, not from the transcript. The pre-read calls the session Day 03.
- DQ-MOM-V3-001 / DQ-MKT-V3-04-01: social-media channel timing is not agreed between the transcript and the minutes.
- DQ-MKT-V3-03-001 / DQ-MKT-V3-05-001: MediaValet versus Dynamics as the content repository is undecided.
- DQ-ADO-SKIP: no push on this run.

## Next command

`/generate-test-cases-from-user-stories`
