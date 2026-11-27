# Agent Audit — /generate-user-stories-from-transcript — marketing

| Field | Value |
|-------|-------|
| **Date** | 2026-10-27 |
| **Command / Agent** | /generate-user-stories-from-transcript |
| **Iteration** | 1 of 3 |
| **Validation** | Workshop scope, SOW coverage, MSD365 entity, and CSV checks passed. INVEST all Pass. 36 of 36 stories matched. Azure DevOps Epic 2127 through Issue 2171. |

## What

Marketing Day 03 user stories from the 30 September 2026 transcript, minutes, and pre-read, mapped with `Feature-BPM.txt`. The operator chose a new marketing set so the Customer Service workbook stayed in place.

- Public Excel: `artifacts/intake/2026-10-27-user-stories-from-transcript-marketing.xlsx` — 1 Workshop, 6 Features, 36 User Stories, 2 Issues.
- INVEST scorecard: `artifacts/intake/2026-10-27-invest-scorecard-marketing.csv`.
- Azure DevOps: Epic 2127, Features 2128, 2147, 2154, 2157, 2163, 2167, User Stories 2129–2146, 2148–2153, 2155–2156, 2158–2162, 2164–2166, 2168–2169, Issues 2170–2171. Result file `artifacts/intake/2026-10-27-ado-push-result-marketing.json`.

Story counts: WS-CE-01 18, WS-CE-02 6, WS-CE-03 2, WS-CE-04 5, WS-CE-05 3, WS-CE-06 2.

## Why

The operator supplied the Marketing transcript, minutes, pre-read, and Feature BPM, then chose **new** after the output-path gate reported CONFLICT on the existing 2026-10-27 Customer Service files.

## How

- Output-path gate on the unsuffixed 2026-10-27 paths returned CONFLICT. The operator chose new. The `-marketing` paths were CLEAR before any marketing write.
- Intake-safety on the raw minutes PDF returned REVIEW (1407 card-number-shaped hits, 0 injection). The operator waived that file. Normalized transcript, pre-read, minutes, and `Feature-BPM.txt` then scanned CLEAN.
- No separate prerequisite file. The pre-read is the scope document (DQ-PREREQ-001).
- `Feature-BPM.txt` has six topics and no annexure id. Feature Title 2 is the topic. Annexure ID1 is blank. Feature ID is blank.
- Stories were written into `artifacts/intake/2026-10-27-user-story-rows-marketing.json`. `scripts/ado_user_story_csv.py write` produced the working CSV.
- The first mapping pass ignored lowercase `bpm` on the coverage ledger and left 20 stories unmatched. `load_ledger_topics` now reads `BPM` or `bpm`. The remap matched all 36 by ledger topic. `scripts/test_map_user_stories_to_sow.py` passed (9 tests).
- The Workshop Area Path is `Heartstream_agile` because the rulebook requires that column and the transcript does not name an area (ASSUMPTION-AREA-001). User Story area paths are blank.
- INVEST Small is 8, 7, or 6 from the acceptance-criteria line count (4 or fewer, 5–8, 9 or more). The other dimensions are 8, 7, 8, 7, and 8. Overall is the mean. Every story is Pass.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR on `-marketing` paths | gate JSON, exit 0 |
| Intake safety | CLEAN on normalized text after the PDF waiver | exit 0 |
| Workshop scope | PASS, 36 stories | `validate-user-story-workshop-scope.py` |
| SOW coverage | PASS, 6 topics | `validate-sow-coverage.py` |
| MSD365 entity scope | PASS | `validate-user-story-business-entity-scope.py` |
| CSV rulebook | PASS, 39 rows | `2026-10-27-user-story-csv-validation-marketing.json` |
| INVEST | 36 Pass; no dimension below 6; overall at least 7 | `2026-10-27-invest-scorecard-marketing.csv` |
| Mapping | 36 matched, 0 unmatched, no Epic rows, Annexure ID1 blank | `2026-10-27-work-item-mapping-log-marketing.json` |
| ADO push | 45 work items, exit 0 | Epic 2127–Issue 2171 |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-MKT-20261027 | Each User Story is grouped under the Feature BPM topic recorded on the coverage ledger. No annexure id is written because `Feature-BPM.txt` states none. | Feature-BPM.txt, coverage ledger, transcript | explicit |
| ASSUMPTION-AREA-001 | Workshop Area Path is `Heartstream_agile`. | `.cursor/config.yaml` ADO project; transcript silent | assumption |

## Open Items

- DQ-PREREQ-001 — no separate prerequisite file; the pre-read is the scope document.
- DQ-ANNEX-001 — the slide 2 extract shows workshop codes on the first two rows. `SOW.json` supplies WS-CE-03 through WS-CE-06.
- DQ-SAFETY-002 — waived. Raw PDF bytes returned REVIEW for card-number-shaped sequences. Normalized minutes text was CLEAN.
- ASSUMPTION-AREA-001 — Workshop area path is the configured project name.
- DQ-MKT-001 — field marketer and account-manager access was not agreed.
- DQ-MKT-002 — anonymous CFMS feedback is not tied to an account.
- DQ-MKT-003 — MediaValet versus Dynamics, and Zinfi, were left open. No replacement story.
- DQ-MKT-004 — static image versus URL was not chosen.
- DQ-MKT-005 — social is a current channel in the transcript. The minutes place social with future channels. No social go-live story.
- DQ-MKT-006 — approving a claim snippet separately from the whole document was not agreed.
- DQ-MKT-007 — the exact opt-in control conflicts. The story covers permission, opt-out, and GDPR.
- DQ-MKT-008 — the campaign approver was not named.
- DQ-MKT-009 — whether every device is registered was not answered.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-27-user-stories-from-transcript-marketing.xlsx`.
