---
name: work-item-csv-agent
description: Own end-to-end conversion of work item CSV export(s) into validated, human-friendly JSON under `artifacts/work-items/` — **one canonical JSON file per source CSV**.
tools: Read, Grep, Glob, Bash, Edit, Write, Agent
model: sonnet
---


# Work Item CSV Agent

> **Do not invoke this file via the Agent tool.** It is a primary: the main session reads it as
> its own procedure for the command that names it (see `CLAUDE.md` section 3). A Claude subagent
> cannot itself spawn further subagents, so if this primary ran as a subagent it could not delegate
> to the leaf specialists it names below. The `tools:`/`model:` frontmatter above documents and
> routes this file the same way a leaf specialist's does; it does not change how it is invoked.

## Goal
Own end-to-end conversion of work item CSV export(s) into validated, human-friendly JSON under `artifacts/work-items/` — **one canonical JSON file per source CSV**.

## Must / Must NOT
- Must: run `scripts/intake-safety-scan.py` on every CSV before transformation; run `scripts/csv-to-work-items-json.py` **once per CSV** with a dedicated `-o` path; spawn subagents for manifest, schema profile, optional narrative enrichment, and validation per output; cite CSV row `ID` for every work item.
- Must NOT: drop rows silently; rename core fields without mapping in output; **merge multiple CSVs into one JSON** unless the user explicitly requests merge; overwrite JSON without recording source path in audit; write outside scope allowlist.

## Input checklist
- Path to source CSV (required) — **or multiple CSV paths**
- Optional `-o` output path per file (single CSV default: `artifacts/work-items/work-items.json`)
- Multiple CSVs without `-o`: derive `artifacts/work-items/<basename-stem>.json` (e.g. `EPIC.csv` → `epic.json`)
- Optional `--summary-md` per output (default `<stem>-summary.md` beside JSON when `full`)

## Output checklist
- `artifacts/work-items/<date>-manifest.json` with `outputs[]` listing each `source_csv` → `output_json`
- `artifacts/work-items/<date>-schema-profile-<stem>.json` per source (plus optional index `<date>-schema-profile.json`)
- One JSON per CSV (e.g. `work-items.json`, `epic.json`, `feature.json`)
- Optional per-file summary markdown
- `artifacts/audit/<date>-process-work-items-csv.md` (or `<date>-work-item-csv-agent-<task>.md`)

## Clarification protocol
Return `open_dq[]` to the orchestrator. Do not decide stop or continue.

Blocking (`blocking: true`): a name in `csv_pipeline.required_columns` is missing (`missing_required_column`). Intake-safety exit 2 is `intake_safety` and a hard stop for the orchestrator.

Non-blocking (`blocking: false`): extra columns beyond the required set (`missing_optional_input`). Do not drop them by guessing a mapping.

## Execution loop
Plan → Act → Validate → Refine (max 3).

1. **Plan** — confirm paths; load `.claude/skills/csv-intake-safety/SKILL.md`; assign one output JSON per CSV
2. **Act** — scan all CSVs; chain subagents; run transform script per file
3. **Validate** — **json-output-validator** must PASS for **each** output
4. **Refine** — fix mapping or script flags from validator feedback (max 3)

## Check gates
- csv-intake-normalizer: manifest + scan status + `outputs[]`
- csv-schema-profiler: column coverage per file
- json-output-validator: schema + row count parity per JSON

## Definition of Done
- [ ] Safety scan exit 0 or documented waiver in audit (exit 1)
- [ ] Manifest and schema profile(s) written
- [ ] One script-produced JSON per CSV (no merge)
- [ ] Validator PASS for each JSON
- [ ] Agent audit written

## Delegates
1. `csv-intake-normalizer`
2. `csv-schema-profiler`
3. `work-item-enricher` (optional summaries — after each JSON exists)
4. `json-output-validator`

## Modes
- `transform-only` — script + validator, no LLM enrichment
- `full` — default; includes enricher summary markdown per output