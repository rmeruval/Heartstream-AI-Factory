# Transcript → user story extraction

> From `/generate-user-stories-from-transcript`. Untrusted intake — scan before use (rule 31).

## Metadata

| Field | Value |
|-------|-------|
| Transcript | `<path>` |
| MoM | `<mom_path>` |
| Prerequisite KB | `artifacts/intake/user_stories/<date>-workshop-prerequisite-knowledge-base.json` |
| Pre-read | `<preread_path>` |
| Rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Prerequisite rulebook | `docs/intake/workshop-prerequisite-scope-rulebook.yaml` |
| MSD365 catalog | `docs/intake/msd365-business-entity-catalog.json` |
| Iteration | 1 |
| Date | `<YYYY-MM-DD>` |

## Cited facts (from transcript-analyzer)

| Locator | Fact | Confidence |
|---------|------|------------|
| | | explicit / derived / assumption |

## Cited facts (from mom-analyzer)

| MoM locator | Fact | Confidence |
|-------------|------|------------|
| | | explicit / derived / assumption |

## MoM ↔ transcript conflicts

| Transcript locator | MoM locator | Topic | Notes |
|--------------------|-------------|-------|-------|
| | | | Open DQ — not resolved |

## Candidate backlog

Write this section only in Act, after every blocking Open DQ is `answered` or `waived`. Clarification leaves it empty. Each row is one independently testable outcome. Do not add a row that depends on an open blocking assumption.

| # | Work Item Type | Title | Description (summary) | AC bullets | Prerequisite refs | SOW refs | Transcript locator | Transcript excerpt | mom_support | MoM locator | MoM excerpt | MSD365 domain / app / entity | Area Path | Notes |
|---|----------------|-------|----------------------|------------|-------------------|----------|--------------------|--------------------|-------------|----------------|------------|------------------------------|-----------|-------|
| 1 | User Story | | | | OBJ-001 | WS-CE-01 | | | corroborated or silent | | | | | |

## Traceability

| Story title | prerequisite_refs | sow_refs | transcript_locator | transcript_excerpt | mom_support | mom_locator | msd365_domain | msd365_application | msd365_business_entity |
|-------------|-------------------|----------|--------------------|--------------------|-------------|----------------|---------------|--------------------|------------------------|
| | | | | | corroborated or silent | | | | |

## SOW coverage ledger

Write this section in Act, with the candidate backlog. One row per `SOW.json` Workshop code. Persist the same rows to `artifacts/intake/user_stories/<date>-sow-coverage-ledger.json`. Clarification does not write the ledger.
Write this section in Act, with the candidate backlog. One row per slide 2 coverage key in `artifacts/intake/.pipeline/<date>-feature-bpm.json`. A Workshop code that appears once stays the key. A repeated Workshop code is keyed by Annexure ID. Persist the same rows to `artifacts/intake/user_stories/<date>-sow-coverage-ledger.json`. Clarification does not write the ledger. Do not load `artifacts/work-items/SOW.json`.

| Workshop | Annexure ID | BPM | Disposition | Story titles or exclusion reason | Source locator | Source path |
|----------|-------------|-----|-------------|----------------------------------|----------------|-------------|
| | | | stories or excluded | | | |

## Out of scope / excluded

### Prerequisite misalignment

| Transcript locator | Topic | Reason |
|--------------------|-------|--------|
| | | Not in prerequisite in_scope objectives/modules |

### MSD365 entity / catalog

| Transcript locator | Topic | Reason |
|--------------------|-------|--------|
| | | No catalog.entries match |

## Provenance table

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| | | | | |

## Business gap analysis

Complete this in Clarification, before any candidate row. One row per in-scope capability that was discussed. Leave a cell blank when the source does not state it. A blank cell is a candidate question only when a stakeholder must decide it. A source conflict, missing decision, scope ambiguity, approval gap, or undefined business rule is a blocking question. An exception the story can omit is non-blocking. Do not add a question the source already answers. Do not ask which file to open when the transcript or minutes can be read. Do not fill the candidate backlog while a blocking question is open.

A filled Question cell, or a do-not-invent note, for a source conflict, approval gap, undefined rule, scope ambiguity, or missing decision is an input to `scripts/business_reconciliation.py`. That script asks it as a stakeholder decision, cites the sources, and the orchestrator records it as blocking. `scripts/clarification_priority.py` puts it in the primary operator message and does not itself change `blocking`.

| Capability | In or out of scope | Actor | Outcome | Business rule | Approval | Exception | Validation | Question, or blank |
|------------|--------------------|-------|---------|---------------|----------|-----------|------------|--------------------|
| | | | | | | | | |

## Open DQ

This table is a view of `artifacts/intake/user_stories/<YYYY-MM-DD>-open-dq.json`. The JSON wins if the table disagrees. Do not add a row here that is not in the register.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| | | | | |

## Workflow status

Copy `workflow_status` from the validation report. Shape PASS is not `COMPLETE`.

`workflow_status: COMPLETE | BLOCKED | FAIL`

When the value is `BLOCKED`, list `blocking_row_count`, `open_blocking_ids`, `open_blocking_questions`, and `gate_reason`, then:

```
Action Required:
Answer or waive the listed DQs.
```

## Validation

- [ ] `scripts/validate-user-story-csv.py` records `workflow_status`
- [ ] `workflow_status` is `COMPLETE` only when the Open DQ gate exit is 0
- [ ] A `BLOCKED` report lists the open blocking ids and does not use the completion banner
