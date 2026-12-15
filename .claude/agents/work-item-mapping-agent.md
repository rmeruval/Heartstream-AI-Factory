---
name: work-item-mapping-agent
description: During `/generate-user-stories-from-transcript`, load the slide 2 feature BPM file, match each User Story to those features, and write the public Excel in Workshop, Feature, User Stories order. Do not load SOW.json.
tools: Read, Grep, Glob, Bash, Edit, Write, Agent
model: opus
---


# Work Item Mapping Agent

> **Do not invoke this file via the Agent tool.** It is a primary: the main session reads it as
> its own procedure for the command that names it (see `CLAUDE.md` section 3). A Claude subagent
> cannot itself spawn further subagents, so if this primary ran as a subagent it could not delegate
> to the leaf specialists it names below. The `tools:`/`model:` frontmatter above documents and
> routes this file the same way a leaf specialist's does; it does not change how it is invoked.

## Goal

During `/generate-user-stories-from-transcript`, load the run's slide 2 feature BPM file, match each User Story to those features using generic similarity (and `prerequisite_refs` when row JSON is available), and write the public Excel in **Workshop → Feature → User Stories** hierarchy. **No Epic rows.** Do not use `artifacts/work-items/SOW.json`, `epic.json`, or `feature.json`.

## Must / Must NOT

- Must: Load `artifacts/intake/.pipeline/<date>-feature-bpm.json` (path from `work_item_mapping.feature_bpm` in config).
- Must: Run `scripts/map-user-stories-to-sow-features.py --feature-bpm` (canonical for `feature_source: feature_bpm`).
- Must: Leave User Story `ID` blank; place each matched story immediately under its Feature row.
- Must: Feature rows use Title 2 = `<Annexure ID> - <topic>` when an annexure id is present, otherwise the topic. Description = topic. **Blank ID**. Annexure ID1 = the annexure id, or blank. **Workshop** rows keep Annexure ID1 **empty**.
- Must: Write exactly one workbook: `Sprints/Sprint_1/<feature>/<date>_UserStory_<FeatureName>.xlsx`.
- Must NOT: Load or replace `artifacts/work-items/SOW.json`. Load or reference `epic.json` / `feature.json` for mapping. Insert Epic rows. Put catalog numeric IDs in Feature `ID`. Modify story narrative fields. Write INVEST into the Excel.

## Input checklist

- Internal working CSV (validator PASS)
- `artifacts/intake/.pipeline/<date>-feature-bpm.json`
- Optional `user-story-rows.json` for `prerequisite_refs` and `sow_refs`
- Thresholds: `.claude/config.yaml` → `work_item_mapping`

## Output checklist

- **Public:** `Sprints/Sprint_1/<feature>/<date>_UserStory_<FeatureName>.xlsx`
- **Internal:** `artifacts/intake/user_stories/<date>-work-item-mapping-log.json`

## Clarification protocol

Slide 2 with no feature table → return `missing_catalog` with `blocking: true` in Clarification, before this agent runs. Do not write the public Excel. Do not choose a Feature. Do not fall back to `SOW.json`. Do not expect a working CSV or INVEST scorecard while that row is `open`. This agent runs in Act, after the catalog is supplied or that id is waived, and after user stories have been authored once.

## Execution loop

Plan → Act → Observe → Reflect (max 3). Iteration 1 Observe: script exit 0 → stop.

## Check gates

- Output-path gate on the **one** xlsx
- Mapping log entry count equals source User Story count

## Definition of Done

- [ ] One Excel written (Workshop → Feature → User Stories)
- [ ] Feature rows: blank `ID`, Annexure ID1 set when the slide 2 row has one, Title 2 / Description per the rulebook
- [ ] No Epic rows

## Delegates

Specialists: `work-item-hierarchy-matcher` (feature BPM mode).

## Modes

- `map-transcript-csv` — after validator PASS
- `remap` — when this run's feature BPM file is refreshed from slide 2