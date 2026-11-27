# User-story extraction calibration — 16 Oct 2026

Changes made so `/generate-user-stories-from-transcript` searches every SOW topic and keeps a transcript need when the minutes are silent. The 13 Oct workbook `artifacts/intake/2026-10-13-marketing-ws03-user-stories-from-transcript.xlsx` was not regenerated.

## Why

Workshop 3 comparison (`workshop3-manual-vs-agent-gap.md`): the manual workbook has 44 user stories under 6 topics. The 13 Oct agent workbook has 14 user stories under 4 topics. `SOW.json` already lists all six topics, including **54 - Global Marketing Content Activation** and **58 - Marketing Asset Governance & Campaign Readiness**. Those two topics were absent from the agent workbook with no exclusion note.

The previous contract caused that miss:

- A story was emitted only when the transcript, the minutes, and the prerequisite scope all positively supported the same need. Silence in the minutes dropped the story.
- The scope check only verified that locators were non-empty. It did not prove the quoted text was in the source.
- Extraction was one pass over the whole transcript. Nothing failed the run when a SOW topic had zero stories and zero exclusion.

## What changed

### 1. One extraction pass per SOW topic

`transcript-story-extractor` walks each `artifacts/work-items/SOW.json` row in file order. It writes `artifacts/intake/<date>-sow-coverage-ledger.json` with one entry per Workshop code.

| Disposition | Required fields |
|-------------|-----------------|
| `stories` | `story_titles` (User Story Title 3 values from that pass) |
| `excluded` | `exclusion_reason` (`not discussed`, `out of scope`, `conflict`, or `no implementable requirement`), `source_locator`, `source_path` |

`scripts/validate-sow-coverage.py` fails the run if any SOW topic is missing from the ledger. Skip that script only when `SOW.json` is missing or has no rows, and register that as an Open DQ.

Each User Story carries `sow_refs` (Workshop codes such as `WS-CE-03`). Phase 5 mapping uses `sow_refs` first, then `prerequisite_refs` (`OBJ-001` → `WS-CE-01`), then title overlap.

### 2. Quoted spans

Each User Story must include `transcript_excerpt`: a contiguous quotation from the normalized transcript, at least 24 characters after whitespace is collapsed.

When `mom_support` is `corroborated`, the row also includes `mom_locator` and `mom_excerpt`.

`scripts/validate-user-story-workshop-scope.py --require-mom --require-excerpts --transcript <file> --mom <file>` rejects a row unless each required excerpt is a real span of the normalized source. Repeat `--mom` once per minutes file.

### 3. Silence is not a conflict

| Evidence | Result |
|----------|--------|
| Transcript states the need, prerequisite scope allows it, minutes agree | User Story. `mom_support: corroborated` with a minutes excerpt. |
| Transcript states the need, prerequisite scope allows it, minutes do not mention it | User Story. `mom_support: silent`. `mom_locator` and `mom_excerpt` stay empty. `mom_source_path` still names the minutes that were searched. |
| Minutes and transcript disagree | Open DQ. No User Story. |
| Need appears only in the minutes, a prerequisite, or a SOW topic title | No User Story. Ledger row explains why when the topic is a SOW row. |

## Row JSON fields added

These stay on `artifacts/intake/<date>-user-story-rows.json`. They are not new Excel columns.

- `transcript_excerpt`
- `mom_support` (`corroborated` or `silent`)
- `mom_excerpt` (empty when silent)
- `sow_refs`

Existing fields still required: `prerequisite_refs`, `transcript_locator`, `transcript_source_path`, `mom_source_path`, and the MSD365 triple.

## Files

| File | Change |
|------|--------|
| `docs/intake/workshop-prerequisite-scope-rulebook.yaml` | Scope rule, row fields, SOW coverage policy (`RB-PREREQ-006`) |
| `.cursor/skills/user-story-from-transcript/SKILL.md` | Per-topic pass, ledger, excerpt and `mom_support` contract |
| `.cursor/skills/workshop-prerequisite-analysis/SKILL.md` | Excerpt and `mom_support` on each candidate |
| `.cursor/skills/work-item-mapping/SKILL.md` | Match `sow_refs` before `prerequisite_refs` |
| `.cursor/commands/generate-user-stories-from-transcript.md` | Scope rule, validators, ledger artifact, definition of done |
| `.cursor/agents/business-analyst-agent.md` | `transcript-ado-csv` mode |
| `.cursor/subagents/transcript-story-extractor.md` | Per-topic pass and ledger |
| `.cursor/subagents/mom-analyzer.md` | Silence is not a conflict |
| `.cursor/subagents/ado-user-story-csv-writer.md` | Preserve the new metadata keys |
| `.cursor/subagents/workshop-scope-compliance-validator.md` | Excerpt check and SOW coverage script |
| `.cursor/subagents/README.md` | Extractor summary |
| `.cursor/templates/transcript-story-extraction-template.md` | Excerpt, `mom_support`, `sow_refs`, coverage table |
| `.cursor/rules/32-catalog-only-work-item-mapping.mdc` | Match order |
| `scripts/workshop_prerequisite_scope.py` | Excerpt and `mom_support` checks |
| `scripts/validate-user-story-workshop-scope.py` | `--require-excerpts`, `--transcript`, `--mom` |
| `scripts/sow_coverage.py` | Ledger checks |
| `scripts/validate-sow-coverage.py` | CLI for the ledger |
| `scripts/map-user-stories-to-sow-features.py` | Prefer `sow_refs` when filing the public Excel |
| `scripts/test_workshop_prerequisite_scope.py` | Silent, fake excerpt, and conflict cases |
| `scripts/test_sow_coverage.py` | Ledger coverage cases |
| `scripts/test_map_user_stories_to_sow.py` | `sow_refs` overrides `prerequisite_refs` |
| `README.md` | Process step 3 |
| `understanding.md` | Extractor step and validator table |

## Checks run

```bash
python3 scripts/test_workshop_prerequisite_scope.py
python3 scripts/test_sow_coverage.py
python3 scripts/test_map_user_stories_to_sow.py
```

All three exited 0. A temporary CLI check also passed: one silent story with a real transcript span, plus a two-topic ledger (one `stories`, one `excluded`).

## Next run

Re-run `/generate-user-stories-from-transcript`. The existing Excel is already on disk, so the output-path gate will stop and ask **new** versus **overwrite**.

A topic the transcript never states becomes an exclusion in the ledger. It does not become a story copied from the manual workbook or from the SOW title.
