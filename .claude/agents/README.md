# Agents

<!-- claude-only -->
Flat catalog: one `*.md` per agent. This folder holds the orchestrator plus 4 primaries (`*-agent.md`) and the leaf specialists. Do not spawn a primary that has no file here. Public commands use only the primaries in the table.

Primaries are read by the main session as procedure for a slash command. They are never invoked via the Agent tool (see `CLAUDE.md` section 3). Leaf specialists are invoked only through the Agent tool, by explicit name, and are never a slash command's own primary.
<!-- /claude-only -->

| Agent | Commands |
|-------|----------|
| orchestrator-agent | Routes every slash command. Does not write stories. |
| business-analyst-agent | `/generate-user-stories-from-transcript` Phases 0–4 |
| work-item-mapping-agent | Phase 5 of that command, after CSV PASS. Not its own public command. |
| test-agent | `/generate-test-cases-from-user-stories` (`from-user-story-excel`); `/execute-test-steps-playwright` (`execute-playwright-steps`); `/create-test-data` (`create-test-data`) |
| user-story-evaluation-agent | `/evaluate-user-stories` (`compare-csv`) |

`msd-test-case-user-story-author` plans one scenario per user story. `msd-test-case-business-process-author` is retired and must not be spawned.

# Subagents

Flat catalog: one `*.md` per specialist (plus this README). Bounded tasks. Return subagent-io-template.md with confidence. Parent rejects below-gate output.

Parents are the primaries in `.claude/agents/`. A specialist is not a slash-command primary.

## Transcript → ADO CSV (`/generate-user-stories-from-transcript`)

- `user-story-csv-rulebook-author` — one-time rulebook from setup CSV
- `workshop-prerequisite-analyzer` — prerequisite docs → knowledge-base MD/JSON (scope authority)
- `transcript-analyzer` — cited transcript facts (uses prerequisite KB when provided)
- `mom-analyzer` — cited MoM facts, decisions, agenda topics (conflicts vs transcript listed, not resolved)
- `transcript-story-extractor` — one pass per SOW topic; transcript excerpt + minutes corroborated or silent + prerequisite scope + MSD365 catalog → story candidates and coverage ledger. Does not set Fit Gap Status.
- `fit-gap-classifier` — after the rows JSON exists and before GxP Impact; sets Fit Gap Status to Fit or Gap on every User Story from `.claude/skills/heartstream-fit-gap/SKILL.md` and `docs/intake/business-process-catalog.json`. A process match with no single Scenario is Gap. The agent writes the classification. Does not change story text.
- `gxp-impact-classifier` — after Fit Gap Status is set; sets GxP Impact to Yes or No with a reason that says why, or leaves it blank with a `Pending question:` reason, from `.claude/skills/heartstream-gxp-impact/SKILL.md`. Before Yes or No, reuse a connected story's cited use only when the cited text establishes record identity. Does not write Need Clarification. Does not change story text.
- `user-story-type-classifier` — after the GxP classifier has finished, including when some GxP cells are still pending; sets User Story Type to Workflow, Report, Interface, Conversion, Customization/OOB, or Configuration on every User Story from `.claude/skills/heartstream-user-story-type/SKILL.md`. Does not change story text. `scripts/gxp_impact_gate.py` then asks each pending story before the CSV.
- `ado-user-story-csv-writer` — candidates → CSV
- `workshop-scope-compliance-validator` — `validate-user-story-workshop-scope.py` + `validate-user-story-business-entity-scope.py`
- `user-story-csv-compliance-validator` — `scripts/validate-user-story-csv.py`
- `invest-scorecard-evaluator` — Phase 4 INVEST scorecard (`artifacts/intake/user_stories/<date>-invest-scorecard.csv`)
- `invest-validator` — INVEST gate during authoring
- `work-item-hierarchy-matcher` — parent **work-item-mapping-agent** (Phase 5); scores against the Feature BPM file via `scripts/map-user-stories-to-sow-features.py --feature-bpm`

## MSD E2E from User Story Excel (`/generate-test-cases-from-user-stories`)

Parent: `test-agent` mode `from-user-story-excel`. Layout comes only from `docs/intake/msd-test-case-rulebook.yaml`.

- `msd-test-case-rulebook-author` — one-time rulebook from setup xlsx
- `user-story-excel-analyzer` — User Story Excel → source stories JSON
- `requirement-gap-analyzer` — read-only gap confirmation after `scripts/cursor_tc_requirement_layer.py prepare`. Does not edit source stories.
- `msd-test-case-user-story-author` — acceptance-criteria plan per user story
- `msd-test-case-extractor` — stories → case/step objects (rulebook case model + E2E depth)
- `msd-test-case-precondition-aligner` — Preconditions vs Step 1 coherence
- `msd-test-case-xlsx-writer` — `scripts/msd_test_case_xlsx.py write`
- `msd-test-case-compliance-validator` — `scripts/validate-msd-test-case-xlsx.py` (+ `msd_test_case_coherence.py`)

## Playwright steps from an MSD workbook (`/execute-test-steps-playwright`)

Parent: `test-agent` mode `execute-playwright-steps`. One flag in `playwright_execution.applications` selects the link and the sitemap skill. The browser runs existing `PS` rows for that application only, after an explicit yes. Silence is not yes. A supplied steps markdown is not a step source. This command does not spawn `playwright-step-expander`.

- `playwright-case-reader` — public Test Cases sheet. The handoff keeps integer Test Step rows for the selected application. It does not write a steps file.
- `playwright-step-validator` — reject a `BS` label, a missing `PS` row, or a control named by neither the workbook nor the selected sitemap

`playwright-step-expander` belongs to `/generate-test-cases-from-user-stories`. It matches `Application / ISV` to the same registry and appends `PS` rows there. It must not be spawned by this command.

## Test data for an MSD workbook (`/create-test-data`)

Parent: `test-agent` mode `create-test-data`. Shared records that must already exist are written once in the feature folder. Each case folder holds only the values that case uses during execution.

- `test-data-case-reader` — public Test Cases sheet into one case per Test Case ID. Does not classify or write markdown.
- `test-data-classifier` — prerequisite rows versus execution values. Shares one row when one record can serve the cases. Does not write markdown.
- `test-data-md-writer` — `scripts/write_test_data_md.py`, then `scripts/validate_test_data_md.py`. Does not open the browser.
