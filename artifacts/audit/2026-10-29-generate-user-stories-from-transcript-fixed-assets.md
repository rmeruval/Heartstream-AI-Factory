# Agent Audit — generate-user-stories-from-transcript — fixed assets

| Field | Value |
|-------|-------|
| **Date** | 2026-10-29 |
| **Command / Agent** | generate-user-stories-from-transcript / business-analyst-agent + work-item-mapping-agent |
| **Iteration** | 1 of 3 |
| **Validation** | Workshop scope, entity, and CSV validators passed. SOW coverage failed on a catalog mismatch and was not remapped. Mapping matched 18 of 18. Azure DevOps created 24 work items. |

## What

Wrote the WS-08 Fixed Assets user-story workbook and a separate INVEST scorecard from the 19 October 2026 acquire-to-dispose workshop. All 18 stories sit under Feature `171 - Asset Transaction Management`.

## Why

The operator supplied the transcript, the WS-08 minutes, and the Asset Transaction Management process document, and named that business process as the Feature BPM. `SOW.json` on disk is the Marketing annexure, so it was not used as the feature catalog.

## How

Output-path gate CLEAR on the 2026-10-29 paths. Intake-safety exit 0 on the transcript, normalized minutes, normalized pre-read, and Feature BPM. No separate prerequisite file: the PMW pre-read is the scope authority (DQ-PREREQ-FA-001). One pass was recorded for each Marketing SOW row as not discussed. Stories were authored from the transcript, with minutes corroboration. `validate-sow-coverage.py` fails because `sow_refs` is `WS-08` (DQ-SOW-FA-001). Those stories were not moved onto Marketing titles.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Output-path gate | CLEAR | 2026-10-29 paths |
| Intake safety | CLEAN | transcript, minutes, pre-read, Feature BPM |
| Workshop scope | PASS | 18 User Stories |
| MSD365 entity | PASS | Finance / Acquire to Retire / Fixed Assets |
| SOW coverage | FAIL | WS-08 is not in Marketing SOW.json. Open DQ. |
| CSV | PASS | 23 rows |
| Mapping | 18 matched, 0 unmatched | Feature `171 - Asset Transaction Management` |
| INVEST | 18 Pass; lowest dimension 6; overall at least 7.0 | separate CSV |
| Azure DevOps | Epic 2296; Feature 2297; User Stories 2298–2315; Issues 2316–2319 | `artifacts/intake/2026-10-29-ado-push-result.json` |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| US-FA-001 | HeartStream will keep the fixed asset register in Finance and Operations and acquire assets through purchase orders. | transcript 2:24 and minutes decision 1 | explicit |
| US-FA-002 | The capitalization threshold is 5,000 across entities. Enforcement is still a design choice. | transcript 2:24 and 8:16; minutes decision 2 | explicit |
| US-FA-003 | Depreciation is monthly straight line, the minimum amount stays zero, and a depreciation-run workflow is not required. | transcript 8:56, 37:08, 32:41; minutes decisions 3 and 6 | explicit |
| US-FA-004 | Assets are scrapped rather than sold. | transcript 9:54; minutes page 1 | explicit |

## Open items

- DQ-PREREQ-FA-001 — no separate prerequisite file.
- DQ-SOW-FA-001 — Marketing `SOW.json` is not the Fixed Assets catalog.
- DQ-AREA-FA-001 — Area Path `HeartStream\Finance\WS-08` is ASSUMPTION-AREA-FA-001.
- DQ-THRESHOLD-FA-001, DQ-GBV-FA-001, DQ-BOOKS-FA-001, DQ-REPORT-FA-001, DQ-CASH-FA-001, DQ-LOC-FA-001, DQ-APPROVAL-FA-001, DQ-INS-FA-001. See the extraction notes.

## Next command

`/generate-test-cases-from-user-stories` using `artifacts/intake/2026-10-29-user-stories-from-transcript.xlsx`.
