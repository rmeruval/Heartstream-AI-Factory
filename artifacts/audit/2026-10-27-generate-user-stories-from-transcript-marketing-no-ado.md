# Agent Audit — /generate-user-stories-from-transcript — marketing-no-ado

| Field | Value |
|-------|-------|
| **Date** | 2026-10-27 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | Workshop scope, SOW coverage, MSD365 entity, and CSV checks passed. INVEST all Pass. 40 of 40 stories matched. Azure DevOps push skipped by the operator. |

## What

Marketing Day 03 user stories from the 30 September 2026 transcript, minutes, and pre-read, mapped with `Feature-BPM.txt`. The operator chose a new Marketing set and said not to push to Azure DevOps. The Customer Service workbook was left in place.

- Public Excel: `artifacts/intake/2026-10-27-user-stories-from-transcript-marketing.xlsx` — 1 Workshop, 6 Features, 40 User Stories, 6 Issues, 2 Risks.
- INVEST scorecard: `artifacts/intake/2026-10-27-invest-scorecard-marketing.csv`.

Story counts: WS-CE-01 20, WS-CE-02 5, WS-CE-03 2, WS-CE-04 9, WS-CE-05 2, WS-CE-06 2.

## Why

The operator supplied the Marketing transcript, pre-read, minutes, and Feature BPM, chose **new** after the output-path gate reported the Customer Service files, and said not to push to Azure DevOps.

## How

- Output-path gate on the unsuffixed 2026-10-27 paths returned CONFLICT. The operator chose new. The `-marketing` paths were CLEAR before any Marketing write.
- Intake safety: transcript, pre-read, and Feature BPM were CLEAN. The raw minutes PDF returned REVIEW (1407 card-number-shaped hits, 0 injection). That file is already waived in `docs/harness/decisions.md`. Normalized transcript, pre-read, and minutes then scanned CLEAN.
- No separate prerequisite file. The pre-read is the scope document (DQ-PREREQ-001).
- `Feature-BPM.txt` has six topics and no annexure id. Feature Title 2 is the topic. Annexure ID1 is blank. Feature ID is blank. No Epic rows.
- Stories were written into `artifacts/intake/2026-10-27-user-story-rows-marketing.json`. `scripts/ado_user_story_csv.py write` produced the working CSV.
- Mapping used the coverage-ledger topic because the Feature BPM file has no workshop code. All 40 stories matched.
- The Workshop Area Path is `Heartstream_agile` because the rulebook requires that column and the transcript does not name an area (ASSUMPTION-AREA-001). User Story area paths are blank.
- INVEST Small is 8, 7, or 6 from the acceptance-criteria line count (4 or fewer, 5–8, 9 or more). The other dimensions are 8, 7, 8, 7, and 8. Overall is the mean. Every story is Pass.
- `scripts/push-user-stories-to-ado.py` was not run.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR on `-marketing` paths | gate JSON, exit 0 |
| Intake safety | CLEAN on normalized text; PDF REVIEW waived | exit 0 after normalization |
| Workshop scope | PASS, 40 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 49 rows | `2026-10-27-user-story-csv-validation-marketing.json` |
| INVEST | 40 Pass; no dimension below 6; overall at least 7 | `2026-10-27-invest-scorecard-marketing.csv` |
| Mapping | 40 matched, 0 unmatched, no Epic rows, Annexure ID1 blank | `2026-10-27-work-item-mapping-log-marketing.json` |
| ADO push | Skipped | operator instruction |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-20261027-NOADO | Each User Story is grouped under the Feature BPM topic recorded on the coverage ledger. No annexure id is written because `Feature-BPM.txt` states none. | Feature-BPM.txt, coverage ledger, transcript | explicit |
| ASSUMPTION-AREA-001 | Workshop Area Path is `Heartstream_agile`. | `.cursor/config.yaml` ADO project; transcript silent | assumption |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; the pre-read is the scope document.
- DQ-ANNEX-001 — slide 2 shows workshop codes on the first topics. `SOW.json` supplies WS-CE-03 through WS-CE-06.
- DQ-SAFETY-002 — waived. Raw PDF bytes returned REVIEW. Normalized minutes text was CLEAN.
- ASSUMPTION-AREA-001 — Workshop area path is the configured project name.
- DQ-MKT-001 through DQ-MKT-009 — listed in the extraction notes. Conflicts were not turned into stories.
- DQ-ADO-001 — Azure DevOps push skipped by the operator.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-27-user-stories-from-transcript-marketing.xlsx`.
