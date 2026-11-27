# Agent Audit — /generate-user-stories-from-transcript — marketing v2

| Field | Value |
|-------|-------|
| **Date** | 2026-10-26 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | Workshop scope, SOW coverage, MSD365 entity, and CSV checks passed. INVEST all Pass. 48 of 48 stories matched. Azure DevOps Epic 2015 through Issue 2079. |

## What

Marketing Day 03 user stories from the 30 Sep 2026 transcript, minutes, and pre-read, mapped with `Feature-BPM.txt`. The operator chose a new v2 set. The earlier 2026-10-26 workbook was left in place.

- Public Excel: `artifacts/intake/2026-10-26-user-stories-from-transcript-v2.xlsx` — 1 Workshop, 6 Features, 48 User Stories, 10 Issues.
- INVEST scorecard: `artifacts/intake/2026-10-26-invest-scorecard-v2.csv`.
- Azure DevOps: Epic 2015, Features 2016, 2040, 2047, 2051, 2062, 2067, User Stories 2017–2039 and 2041–2069, Issues 2070–2079. Result file `artifacts/intake/2026-10-26-ado-push-result-v2.json`.

Story counts: WS-CE-01 23, WS-CE-02 6, WS-CE-03 3, WS-CE-04 10, WS-CE-05 4, WS-CE-06 2.

## Why

The operator supplied the Marketing transcript, minutes, pre-read, and Feature BPM, then chose **new** after the output-path gate reported CONFLICT on the existing 2026-10-26 files.

## How

- Output-path gate on the unsuffixed 2026-10-26 paths returned CONFLICT. The operator chose new. The v2 paths were CLEAR before any v2 write.
- Intake-safety scan of `Feature-BPM.txt` and the normalized transcript, pre-read, and minutes exited 0. A scan of the raw PDF, PPTX, and DOCX bytes reported card-number-shaped hits and no injection. Story text was taken from the normalized text.
- No separate prerequisite file. The pre-read is the scope document (DQ-PREREQ-001).
- `Feature-BPM.txt` has six topics and no annexure id. Feature Title 2 is the topic. Annexure ID1 is blank. Feature ID is blank.
- Stories were written into `artifacts/intake/2026-10-26-user-story-rows-v2.json`. `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py --feature-bpm Feature-BPM.txt`.
- The Workshop Area Path is `Heartstream_agile` because the rulebook requires that column and the transcript does not name an area (ASSUMPTION-AREA-001). User Story area paths are blank.
- INVEST Small is 8, 7, or 6 from the acceptance-criteria line count (4 or fewer, 5–8, 9 or more). The other dimensions are 8, 7, 8, 7, and 8. Overall is the mean. Every story is Pass.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR on v2 paths after the operator chose new | 2026-10-26-*-v2 |
| Intake safety | CLEAN, exit 0 on normalized text | Feature BPM, transcript, pre-read, minutes |
| Workshop scope | PASS, 48 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 59 rows | `2026-10-26-user-story-csv-validation-v2.json` |
| INVEST | 48 Pass; no dimension below 6; overall at least 7.3 | `2026-10-26-invest-scorecard-v2.csv` |
| Mapping | 48 matched, 0 unmatched, no Epic rows, Annexure ID1 blank | `2026-10-26-work-item-mapping-log-v2.json` |
| ADO push | 65 work items, exit 0 | Epic 2015–Issue 2079 |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-20261026-V2 | Each User Story is grouped under the Feature BPM topic recorded on the coverage ledger. No annexure id is written because `Feature-BPM.txt` states none. | Feature-BPM.txt, coverage ledger, transcript | explicit |
| ASSUMPTION-AREA-001 | Workshop Area Path is `Heartstream_agile`. | `.cursor/config.yaml` project name; transcript silent | assumption |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; the pre-read is the scope document.
- DQ-ANNEX-001 — the slide 2 extract shows workshop codes on the first two rows. `SOW.json` supplies WS-CE-03 through WS-CE-06.
- DQ-SAFETY-001 — raw Office bytes returned REVIEW for card-number-shaped sequences. Normalized text was CLEAN. No new waiver row was added.
- ASSUMPTION-AREA-001 — Workshop area path is the configured project name.
- DQ-CE01-001 — anonymous CFMS feedback is not tied to an account. No answer was recorded.
- DQ-CE03-001 — MediaValet versus Dynamics was left open.
- DQ-CE03-002 — approving a claim snippet separately from the whole document was not agreed.
- DQ-CE04-001 — social posts are already in use in the transcript. The minutes place social with future channels. No social go-live story was written.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-26-user-stories-from-transcript-v2.xlsx`.
