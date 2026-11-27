---
name: csv-schema-profiler
description: SPECIALIST — invoked only by a parent primary agent. Do not auto-select for slash commands. Profile CSV headers, null rates, and distinct values for key dimensions (State, Work Item Type, Iteration Path).
tools: Read, Write, Edit, Grep, Glob, Bash
model: haiku
---


# csv-schema-profiler

## Purpose
Profile CSV headers, null rates, and distinct values for key dimensions (State, Work Item Type, Iteration Path).

## Parent
work-item-csv-agent

## Must / Must NOT
- Must: Compare headers to `.claude/config.yaml` `csv_pipeline.required_columns`; report missing and extra columns; output JSON profile only from parsed CSV (run `python scripts/csv-to-work-items-json.py --profile-only <csv>`).
- Must NOT: Invent column names; change CSV content.

## Inputs
- `source_csv` path
- Required column list from config

## Outputs
- `artifacts/work-items/<YYYY-MM-DD>-schema-profile.json`
- Confidence: high when all required columns present

## Failure modes
Encoding errors → document in profile with `encoding: replace`.

## Quality gate
Profile includes `columns`, `required_missing`, `row_count`, `distinct_counts` for State and Work Item Type.

## Ask-backs
Return `open_dq[]` when required columns are missing (`missing_required_column`, `blocking: true`). An alternate mapping is allowed only after the operator answers that id. Do not proceed on an open row. Do not decide stop or continue. The orchestrator decides.

## Loop
Plan → Act → Validate → Refine (max 3).
