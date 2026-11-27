---
name: work-item-mapping
description: >-
  Map generated user stories to a Feature BPM file (no epic.json / feature.json / SOW.json).
  Use during /generate-user-stories-from-transcript after CSV validation.
  Public output is one Excel; INVEST stays a separate CSV.
---

# Work item mapping (Feature BPM)

## When to use
- After `/generate-user-stories-from-transcript` working CSV validates PASS
- Primary: **work-item-mapping-agent**

## Feature source (required)
- **Features:** the runtime `feature_bpm_path` (`.txt`, `.md`, `.docx`, or `.json`). This file is the only Feature catalog. Do not load `artifacts/work-items/SOW.json`, `epic.json`, `feature.json`, or `work-items.json`. The mapper requires `--feature-bpm` and has no other source.
- Scan the Feature BPM file with `scripts/intake-safety-scan.py` before reading it. For `.docx`, the mapper reads paragraph text itself.
- Each row needs a topic (`BPM`, `Feature`, or `Topic`). `Workshop` and `Annexure ID` are optional.
- Accepted text shapes:
  - Labeled blocks: `BPM: <topic>`, optional `Workshop: <code>`, optional `Annexure ID: <id>`
  - A table whose header row names `BPM` or `Feature`, with optional `Workshop` and `Annexure ID` columns
  - One topic per line. A trailing ` - <digits>` is an annexure id. `topic | code` or `topic | code | annexure` is also accepted.
- JSON uses the same fields as a SOW row (`BPM`, optional `Workshop`, optional `Annexure ID`).

## Workshop row
- **Annexure ID1** must stay **empty** (no annexure on Workshop).

## Feature row shape (public Excel)
| Column | Value |
|--------|--------|
| Work Item Type | Feature |
| Title 2 | `{Annexure ID} - {topic}` when an annexure id is present; otherwise the topic alone |
| Description | topic |
| ID | blank |
| Annexure ID1 | the annexure id, or blank when the Feature BPM row has none |

## Phases
1. Confirm working CSV exists and validator PASS.
2. Load `feature_bpm_path` before mapping. Do not substitute `SOW.json`.
3. Output-path gate on the **single** xlsx only.
4. Run:
   ```bash
   python scripts/map-user-stories-to-sow-features.py \
     --feature-bpm <feature_bpm_path> \
     --ledger artifacts/intake/user_stories/<date>-sow-coverage-ledger.json \
     --csv artifacts/intake/user_stories/<date>-user-stories-working.csv \
     --rows-json artifacts/intake/user_stories/<date>-user-story-rows.json \
     --out-xlsx artifacts/intake/user_stories/<date>_UserStory_<FeatureName>.xlsx \
     --log-json artifacts/intake/user_stories/<date>-work-item-mapping-log.json
   ```
5. Do **not** write mapped CSV or a second workbook.
6. Do **not** write INVEST into the Excel (`invest-scorecard.csv` is separate).

## Match policy
- Prefer `sow_refs` on row JSON when the Feature BPM row has that workshop code.
- Otherwise prefer `prerequisite_refs` (`OBJ-001` → `WS-CE-01`) when that code is on a Feature BPM row.
- Otherwise, when the coverage ledger BPM equals a Feature BPM topic, file the story on that topic.
- Otherwise generic title/description similarity against the feature topic.
- **Never** insert Epic rows.
- User Story `ID` stays blank; group under matched Feature blocks in Feature BPM file order.

## Unmatched
Stories below threshold appear after all Feature blocks with blank ID. Log in mapping JSON.

## Reference
- Config: `.cursor/config.yaml` → `work_item_mapping`
- Rulebook: `docs/intake/user-story-csv-rulebook.yaml` → `generation.sow_feature_mapping`
