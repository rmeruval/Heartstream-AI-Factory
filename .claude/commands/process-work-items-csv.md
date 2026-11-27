---
description: Analyze a work item CSV export and produce structured, user-friendly JSON (Title, Work Item ID, Work Item Type, State, hierarchy, paths, readable description). Does **not** modify the source CSV or push to external systems.
argument-hint: <source_csv> [<source_csv>...]
model: sonnet
---


Arguments: $ARGUMENTS

# /process-work-items-csv

## Claude execution mode

You (the main session) run this command directly. Read `.claude/agents/orchestrator-agent.md` and each primary agent file named below, and follow them as procedure in this session. Do not invoke a primary via the Agent tool — each one says so in its own banner.

- Where the text says "spawn", "route" or "delegate to" a primary agent, follow that primary's procedure yourself, within its write allowlist in `.claude/scope.yaml`.
- Delegate leaf specialists with the Agent tool: `subagent_type` is the specialist name (`.claude/agents/<name>.md`). Specialists cannot spawn others, so you spawn every specialist yourself, in the order the primary specifies.
- Independent specialists may run in parallel in one message; respect the ordering in the Orchestration table.
- Hooks and permissions come from `.claude/settings.json`; do not work around a blocked action.

## Objective
Analyze a work item CSV export and produce structured, user-friendly JSON (Title, Work Item ID, Work Item Type, State, hierarchy, paths, readable description). Does **not** modify the source CSV or push to external systems.

## When to use
- Azure DevOps / similar CSV exports with columns like `ID`, `Title`, `Work Item Type`
- HeartStream workshop backlog (`Workshop items.csv` at kit root)
- Separate business exports (e.g. `EPIC.csv`, `Feature.csv`)

Distinct from: ad-hoc chat parsing — always prefer the transform script for canonical output.

## Runtime Inputs

### Required
- `source_csv` — path to one `.csv`, **or multiple CSV paths** in one invocation

### Optional
- `output_json` — for a **single** CSV, default `artifacts/work-items/work-items.json`
- **Multiple CSVs:** one JSON per file — default output stem from basename: `EPIC.csv` → `artifacts/work-items/epic.json`, `Feature.csv` → `artifacts/work-items/feature.json`. Override with explicit `-o` per file when user supplies mapping.
- `mode` — `transform-only` | `full` (default `full`)
- `summary_md` — per output: `<stem>-summary.md` next to each JSON when `full` (e.g. `epic-summary.md`)

### Multi-file policy
- Run intake safety scan on **all** CSV paths in one scan command when possible.
- Run `scripts/csv-to-work-items-json.py` **once per CSV** with its own `-o` path.
- **Do not merge** work items into one JSON unless the user explicitly requests merge (register as Open DQ / one-off).

## Use Agents
`orchestrator-agent` → `work-item-csv-agent`

## Delegate to Subagents
1. `csv-intake-normalizer` (safety + manifest)
2. `csv-schema-profiler`
3. Run `scripts/csv-to-work-items-json.py` (per CSV)
4. `json-output-validator` (per output JSON)
5. `work-item-enricher` (if `full`, per summary file)

## Enforce Rules
- `.claude/rules/heartstream-csv-governance.md`

## Use Templates / Skills
- `.claude/templates/work-items-output.schema.json`
- `.claude/templates/work-items-summary-template.md`
- `.claude/templates/audit-trail-template.md`
- `.claude/skills/csv-intake-safety/SKILL.md`
- `.claude/skills/work-item-json-authoring/SKILL.md`

## Execution Policy
Plan → Act → Validate → Refine. Max 3. Iteration 1 Validate PASS → stop.

## Intake safety gate
Load `.claude/skills/csv-intake-safety/SKILL.md`. Run `python scripts/intake-safety-scan.py <source_csv>` **before** transform. Exit 2 → **STOP**. Exit 1 → STOP until human acknowledges in audit or redacts CSV.

## Clarification Protocol
Return `open_dq[]` to the orchestrator. Do not invent work items. Do not decide stop or continue.

Blocking (`blocking: true`): missing `source_csv` (`missing_required_input`); a missing `csv_pipeline.required_columns` name (`missing_required_column`).

Non-blocking (`blocking: false`): extra columns beyond the required set (`missing_optional_input`).

Intake-safety exit 2 remains a hard stop for the orchestrator. This command does not answer or waive a blocking row.

## Definition of Done
- [ ] Intake safety scan recorded in manifest (exit 0 or documented exit 1)
- [ ] Schema profile written **per source CSV**
- [ ] One `work-items.json` or `<stem>.json` per CSV from script (no silent merge)
- [ ] Validator PASS for **each** output
- [ ] Summary markdown per output when `full`
- [ ] `artifacts/audit/<date>-process-work-items-csv.md` written

## Required Output
- One JSON per processed CSV under `artifacts/work-items/` (e.g. `work-items.json`, `epic.json`, `feature.json`)
- `artifacts/work-items/<date>-manifest.json` (lists all `outputs[]`)
- `artifacts/work-items/<date>-schema-profile.json` (index) and/or `<date>-schema-profile-<stem>.json` per file
- `artifacts/work-items/<date>-validation-report.json` (index) and/or per-file validation reports
- `artifacts/audit/<date>-process-work-items-csv.md`

## Next command
Re-run with a different CSV path, or filter/summarize from a specific JSON (e.g. `feature.json` by `parent.workItemId`).
