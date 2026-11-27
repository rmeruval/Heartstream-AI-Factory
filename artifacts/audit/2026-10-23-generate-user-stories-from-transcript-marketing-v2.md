# Agent Audit — /generate-user-stories-from-transcript — marketing v2

| Field | Value |
|-------|-------|
| **Date** | 2026-10-23 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | CSV, workshop scope, SOW coverage, and MSD365 entity checks passed. INVEST scorecard all Pass. 47 of 47 stories matched to Feature BPM topics. ADO push not run. |

## What

Marketing Day 03 user stories, mapped from `Feature-BPM.txt` into a new workbook. The morning workbook was kept.

- Public Excel: `artifacts/intake/2026-10-23-user-stories-from-transcript-v2.xlsx` — Workshop, 6 Features, 47 User Stories, 10 Issues.
- INVEST scorecard: `artifacts/intake/2026-10-23-invest-scorecard-v2.csv`.
- Azure DevOps was not updated.

## Why

The operator supplied the Marketing transcript, `Feature-BPM.txt`, minutes, and pre-read, chose a new `-v2` output set, and said not to push to Azure DevOps.

## How

- Output-path gate for the unsuffixed 2026-10-23 paths was CONFLICT. The operator chose **new**. The `-v2` gate was CLEAR.
- Intake-safety scan of `Feature-BPM.txt` and the normalized transcript, pre-read, and minutes exited 0.
- No separate prerequisite file. Scope is the pre-read (DQ-PREREQ-001).
- `Feature-BPM.txt` lists six topics and no annexure id. Feature Title 2 is the topic. Annexure ID1 is blank.
- Stories match a Feature BPM row when the coverage-ledger BPM equals that topic.
- `scripts/ado_user_story_csv.py write` produced the working CSV. Mapping used `scripts/map-user-stories-to-sow-features.py --feature-bpm Feature-BPM.txt`.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR for `-v2` | after operator chose new |
| Intake safety | CLEAN, exit 0 | Feature BPM, transcript, pre-read, minutes |
| Workshop scope | PASS, 47 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 58 rows | `2026-10-23-user-story-csv-validation-v2.json` |
| INVEST | 47 Pass; lowest dimension 6; overall at least 7.3 | `2026-10-23-invest-scorecard-v2.csv` |
| Mapping | 47 matched, 0 unmatched, no Epic rows, Annexure ID1 blank | `2026-10-23-work-item-mapping-log-v2.json` |
| ADO push | Not run | operator instruction |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-20261023-V2 | Each User Story is grouped under the Feature BPM topic whose name equals the extraction BPM. No annexure id is written because `Feature-BPM.txt` states none. | Feature-BPM.txt, coverage ledger, transcript | explicit |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; the pre-read is the scope document.
- DQ-MOM-001 — minutes place social media with future channels; the transcript says social posts are already in use. No story states a social-media go-live.
- DQ-AREA-001 — the transcript does not name an ADO area path. The Workshop row uses the catalog area path `Day 2 IT Program\HeartStream\Business E2E flow`.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-23-user-stories-from-transcript-v2.xlsx`.
