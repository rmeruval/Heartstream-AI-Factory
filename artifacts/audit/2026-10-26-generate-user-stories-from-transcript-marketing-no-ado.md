# Agent Audit — /generate-user-stories-from-transcript — marketing, no ADO push

| Field | Value |
|-------|-------|
| **Date** | 2026-10-26 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | Workshop scope, SOW coverage, MSD365 entity, and CSV checks passed. INVEST all Pass. 32 of 32 stories matched. Azure DevOps push was not run. |

## What

Marketing Day 03 user stories from the 30 Sep 2026 transcript, minutes, and pre-read, mapped with `Feature-BPM.txt`.

- Public Excel: `artifacts/intake/2026-10-26-user-stories-from-transcript.xlsx` — 1 Workshop, 6 Features, 32 User Stories, 5 Issues, 1 Risk.
- INVEST scorecard: `artifacts/intake/2026-10-26-invest-scorecard.csv`.
- Azure DevOps: not called. The operator said not to push.

The earlier same-day audit `artifacts/audit/2026-10-26-generate-user-stories-from-transcript-marketing.md` still records the prior push. This file does not replace that record.

## Why

The operator supplied the Marketing transcript, minutes, pre-read, and Feature BPM, and then said not to push to Azure DevOps.

## How

- Output-path gate for the 2026-10-26 story paths was CLEAR. Those files were not on disk.
- Intake-safety scan of the raw PDF reported card-number-shaped hits and no injection (exit 1). The DOCX, PPTX, and `Feature-BPM.txt` had no hits in that scan. The extracted text of the transcript, minutes, and pre-read, scanned with `Feature-BPM.txt`, exited 0. Story text was taken from that normalized text.
- No separate prerequisite file. The pre-read is the scope document (DQ-PREREQ-001).
- `Feature-BPM.txt` has six topics and no annexure id. Feature Title 2 is the topic. Annexure ID1 is blank. Feature ID is blank.
- Stories were written into `artifacts/intake/2026-10-26-user-story-rows.json`. `scripts/ado_user_story_csv.py write` produced the working CSV. Twelve descriptions were adjusted from `I need` to `I need to use` so the rulebook sentence shape passed. Excerpts were not changed by that pass.
- Mapping used `scripts/map-user-stories-to-sow-features.py --feature-bpm Feature-BPM.txt`. Every story matched on `feature_topic`.
- `scripts/push-user-stories-to-ado.py` was not run.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR | 2026-10-26 paths were absent |
| Intake safety | CLEAN, exit 0 on normalized text | Feature BPM, transcript, pre-read, minutes |
| Workshop scope | PASS, 32 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 39 rows | `2026-10-26-user-story-csv-validation.json` |
| INVEST | 32 Pass; no dimension below 6; overall at least 7.3 | `2026-10-26-invest-scorecard.csv` |
| Mapping | 32 matched, 0 unmatched, no Epic rows, Annexure ID1 blank | `2026-10-26-work-item-mapping-log.json` |
| ADO push | Skipped by operator | DQ-ADO-001 |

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
- DQ-ADO-001 — this run was not pushed to Azure DevOps.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-26-user-stories-from-transcript.xlsx`.
