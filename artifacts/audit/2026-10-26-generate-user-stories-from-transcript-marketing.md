# Agent Audit — /generate-user-stories-from-transcript — marketing

| Field | Value |
|-------|-------|
| **Date** | 2026-10-26 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | Workshop scope, SOW coverage, MSD365 entity, and CSV checks passed. INVEST all Pass. 32 of 32 stories matched. Azure DevOps Epic 1970 through Issue 2014. |

## What

Marketing Day 03 user stories from the 30 Sep 2026 transcript, minutes, and pre-read, mapped with `Feature-BPM.txt`.

- Public Excel: `artifacts/intake/2026-10-26-user-stories-from-transcript.xlsx` — 1 Workshop, 6 Features, 32 User Stories, 5 Issues, 1 Risk.
- INVEST scorecard: `artifacts/intake/2026-10-26-invest-scorecard.csv`.
- Azure DevOps: Epic 1970, Features 1971, 1983, 1990, 1993, 1999, 2005, User Stories 1972–1982, 1984–1989, 1991–1992, 1994–1998, 2000–2004, 2006–2008, Issues 2009–2014. Result file `artifacts/intake/2026-10-26-ado-push-result.json`.

## Why

The operator supplied the Marketing transcript, minutes, pre-read, and Feature BPM for `/generate-user-stories-from-transcript`.

## How

- Output-path gate for the 2026-10-26 paths was CLEAR.
- Intake-safety scan of `Feature-BPM.txt` and the normalized transcript, pre-read, and minutes exited 0. A scan of the raw PDF, PPTX, and DOCX bytes reported card-number-shaped hits and no injection. The extracted text of those same files had no hits. Story text was taken from the normalized text.
- No separate prerequisite file. The pre-read is the scope document (DQ-PREREQ-001).
- `Feature-BPM.txt` has six topics and no annexure id. Feature Title 2 is the topic. Annexure ID1 is blank. Feature ID is blank.
- Stories were written into `artifacts/intake/2026-10-26-user-story-rows.json`. `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py --feature-bpm Feature-BPM.txt`.
- One description pass changed “I need” to “I need to have” so the rulebook sentence shape passed. Excerpts were not changed by that pass.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR | 2026-10-26 paths |
| Intake safety | CLEAN, exit 0 on normalized text | Feature BPM, transcript, pre-read, minutes |
| Workshop scope | PASS, 32 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 39 rows | `2026-10-26-user-story-csv-validation.json` |
| INVEST | 32 Pass; no dimension below 6; overall at least 7.2 | `2026-10-26-invest-scorecard.csv` |
| Mapping | 32 matched, 0 unmatched, no Epic rows, Annexure ID1 blank | `2026-10-26-work-item-mapping-log.json` |
| ADO push | 45 work items, exit 0 | Epic 1970–Issue 2014 |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-20261026 | Each User Story is grouped under the Feature BPM topic whose name equals the coverage-ledger BPM. No annexure id is written because `Feature-BPM.txt` states none. | Feature-BPM.txt, coverage ledger, transcript | explicit |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; the pre-read is the scope document.
- DQ-AREA-001 — the transcript does not name an ADO area path. The Workshop row uses `Heartstream_agile` (`ASSUMPTION-AREA-001`). User Story area paths are blank.
- DQ-MOM-001 — minutes place social media with future channels; the transcript says social posts are already in use. No story states a social-media go-live.
- DQ-CFMS-001 — anonymous website feedback is not tied to an account.
- DQ-MEDIA-001 — MediaValet versus Dynamics, including static image versus URL, is not decided.
- DQ-APPROVER-001 — a marketing leader approves campaigns; the person was not named.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-26-user-stories-from-transcript.xlsx`.
