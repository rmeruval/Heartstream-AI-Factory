---
description: Catalog-only Epic/Feature mapping for transcript user stories (no hardcoded domains)
alwaysApply: false
paths:
  - "artifacts/intake/.pipeline/**"
  - "artifacts/intake/user_stories/**"
---

# Catalog-Only Work Item Mapping

Applies to `/generate-user-stories-from-transcript`, **work-item-mapping-agent**, **business-analyst-agent** mode `transcript-ado-csv`, `scripts/map-user-stories-to-sow-features.py` (default), and related subagents (`work-item-hierarchy-matcher`, `transcript-story-extractor`).

## Do

- On every `/generate-user-stories-from-transcript` run, extract slide 2 of the supplied pre-read with `scripts/extract-feature-bpm-from-preread.py` into `artifacts/intake/.pipeline/<date>-feature-bpm.json`. That file is the only Feature catalog for extraction, the coverage ledger, `validate-sow-coverage.py --sow`, and `map-user-stories-to-sow-features.py --feature-bpm`.
- A Workshop code that appears once is the coverage key. When the same Workshop code appears on more than one slide 2 row, each of those rows is keyed by its Annexure ID. `sow_refs` uses that key.
- After CSV validation PASS, spawn **work-item-mapping-agent** by explicit name every run; run `map-user-stories-to-sow-features.py --feature-bpm` with thresholds from config (`strong_threshold`, `winner_margin`, `max_related_features`).
- Feature row: Title 2 = `<Annexure ID> - <BPM topic>` when an annexure id is present, otherwise the topic. Description = BPM topic. `ID` blank. `Annexure ID1` = the annexure id, or blank. No Epic rows.
- Match in this order: `sow_refs` coverage keys from row JSON (the per-topic extraction pass), then `prerequisite_refs` → `WS-CE-*`, then generic title/description token overlap. Allow multiple User Story copies (up to `max_related_features`) when token-overlap scores are within `winner_margin`.
- Public Excel row order: Workshop → Features (with stories) in slide 2 order → unmatched User Stories → Issue/Risk. User Story `ID` stays blank.
- When slide 2 has no feature table, return `open_dq[]` with `condition: missing_catalog` and `blocking: true` during Clarification, before Act. Do not write user-story rows, the working CSV, the INVEST scorecard, or the public Excel. Do not choose a Feature. Do not fall back to `artifacts/work-items/SOW.json`. The orchestrator does not start Act until a slide 2 table is supplied or the operator waives that id.
- Legacy ADO catalog mapping (`map-user-stories-to-work-items.py` + epic/feature JSON) applies only when config explicitly sets `feature_source: ado_catalog`.

## Don't

- Hardcode domain phrases, epic ID lists, topic hint tables, or finance/GL/B2B routing in agents, skills, or the mapper script.
- Invent Epic or Feature titles or IDs from the transcript; promote Workshop rows to Feature headers; add `EPIC ID` / `FEATURE ID` columns.
- Load `artifacts/work-items/SOW.json`, `epic.json`, or `feature.json` as the Feature catalog for this command. Do not overwrite `SOW.json` from the pre-read.
- Let business-analyst-agent fill catalog Feature `ID` on the public Excel — mapping is Phase 5 only.
- Skip work-item-mapping-agent because other JSON exists under `artifacts/work-items/` (e.g. validation reports, schema profiles).

## Reference

- Skill: `.claude/skills/work-item-mapping/SKILL.md`
- Command: `.claude/commands/generate-user-stories-from-transcript.md`
