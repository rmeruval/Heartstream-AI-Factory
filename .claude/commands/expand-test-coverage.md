---
description: Before any test case is written, read the transcript and list requirements. Match those requirements to `artifacts/work-items/epic.json` and `artifacts/work-items/feature.json`. Write test cases only for strong Feature matches whose parent Epic exists. Public output is one CSV. Columns and the Test Case Description shape come from `docs/intake/user-story-csv-rulebook.yaml`.
argument-hint: <transcript_path>
model: opus
---


Arguments: $ARGUMENTS

# /expand-test-coverage

## Claude execution mode

You (the main session) run this command directly. Read `.claude/agents/orchestrator-agent.md` and each primary agent file named below, and follow them as procedure in this session. Do not invoke a primary via the Agent tool — each one says so in its own banner.

- Where the text says "spawn", "route" or "delegate to" a primary agent, follow that primary's procedure yourself, within its write allowlist in `.claude/scope.yaml`.
- Delegate leaf specialists with the Agent tool: `subagent_type` is the specialist name (`.claude/agents/<name>.md`). Specialists cannot spawn others, so you spawn every specialist yourself, in the order the primary specifies.
- Independent specialists may run in parallel in one message; respect the ordering in the Orchestration table.
- Hooks and permissions come from `.claude/settings.json`; do not work around a blocked action.

## Invocation

`/expand-test-coverage` — transcript requirements matched to catalog Features, then a test-case CSV.

## Objective

Before any test case is written, read the transcript and list requirements. Match those requirements to `artifacts/work-items/epic.json` and `artifacts/work-items/feature.json`. Write test cases only for strong Feature matches whose parent Epic exists. Public output is one CSV. Columns and the Test Case Description shape come from `docs/intake/user-story-csv-rulebook.yaml`.

Traceability on every case: Transcript locator → Epic id → Feature id → Test Case.

## Use Agents

- orchestrator-agent
- quality-agent
- test-agent (mode `from-transcript`)

## Delegate to Subagents

- test-intake-normalizer (intake-safety on the transcript)
- test-case-generator (row JSON + canonical CSV writer)
- audit-trail-writer

## Enforce Rules

00, 07, 09, 10, 22, 31.

## Use Templates / Skills

`audit-trail-template.md`

`.claude/skills/test-cases-from-transcript/SKILL.md`

Rulebook (column contract, not a template): `docs/intake/user-story-csv-rulebook.yaml`

## Runtime Inputs

### Required

- `transcript_path`
- `artifacts/work-items/epic.json`
- `artifacts/work-items/feature.json`

### Optional

- `output_slug` (filename suffix)

## Command-Specific Hardening

**Intake:** Run `python scripts/intake-safety-scan.py` on the transcript before test-agent. Exit 2 → STOP. Exit 1 → STOP until redaction or waiver.

**Order (hard):**
1. Requirements from the transcript, each with a locator. No cases yet.
2. Match to Feature title and `description.plainText`. Keep a match only at `work_item_mapping.strong_threshold` with `winner_margin`, and only when `parent.workItemId` is in epic.json.
3. test-case-generator writes cases only for those Features.
4. CSV via `scripts/ado_user_story_csv.py write`, then `scripts/validate-user-story-csv.py`. FAIL stays in Refine.

**CSV shape:** Rulebook `columns.stories.order` / `csv.column_order` only. Epic title in Title 1; Feature title in Title 2; Test Case title in Title 3. Section order: Epic rows, Feature rows, Test Case rows. Test Case Description follows `test_case.description_format`. Acceptance Criteria uses `- ` bullets. Test Case ID blank. Epic and Feature IDs copied from JSON.

**Out of scope:** Test cases for unmatched requirements or Features that were not matched. New columns. Invented Epic or Feature titles. Executable scripts.

## Execution Policy

Plan → Act → Validate → Refine (max 3). Iteration 1 validator PASS → stop.

## Execution flow

| Phase | Role | Artifact |
|-------|------|----------|
| Intake | test-intake-normalizer | scan result in the audit |
| 1 Requirements | test-agent | requirement list with locators (in the audit) |
| 2 Match | test-agent | matched Feature + parent Epic, or unmatched |
| 3 CSV | test-case-generator | `artifacts/intake/test_cases/<date>-test-cases.csv` |
| 4 Validate | test-case-generator | `artifacts/intake/test_cases/<date>-test-case-validation.json` |

## Decision logic

- Transcript path missing → `missing_required_input`, `blocking: true`. Return it to the orchestrator. Do not write the CSV.
- epic.json or feature.json missing or empty → `missing_catalog`, `blocking: true`. Return it to the orchestrator. Do not write Test Case rows.
- Scan exit 2 → `intake_safety`, `blocking: true`. The orchestrator hard-stops.
- No strong Feature match → write Epic/Feature rows only if any matched; otherwise no Test Case rows. A tie is `ambiguous_parent_feature` with `blocking: true`. Do not invent a Feature.

## Clarification Protocol

Return `open_dq[]` to the orchestrator. Do not invent requirements or catalog IDs. Do not decide stop or continue. A missing transcript or an empty catalog is blocking. The orchestrator withholds the public CSV.

## Artifact persistence

- `artifacts/intake/test_cases/<date>-test-case-rows.json`
- `artifacts/intake/test_cases/<date>-test-cases.csv`
- `artifacts/intake/test_cases/<date>-test-case-validation.json`
- `artifacts/audit/<date>-expand-test-coverage-<task>.md`

## Definition of Done

- [ ] Intake-safety scan exit 0, or exit 1 with recorded waiver
- [ ] Requirements listed from the transcript before cases
- [ ] Every Test Case traces to one transcript locator, one Epic id, and one Feature id
- [ ] Feature id is a strong unique match and its parent Epic is in epic.json
- [ ] No case for an unmatched requirement
- [ ] CSV headers match the rulebook; validator exit 0
- [ ] Audit written

## Next command

```
✅ /expand-test-coverage complete.
**Next command:** Review `artifacts/intake/test_cases/<date>-test-cases.csv`.
```
