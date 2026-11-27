# Agent Audit — {{COMMAND}} — {{TASK}}

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.
> `workflow_status` is copied from the validation report. Do not infer it from shape PASS or FAIL.

| Field | Value |
|-------|-------|
| **Date** | {{YYYY-MM-DD}} |
| **Command / Agent** | {{/command or agent}} |
| **Iteration** | {{n}} of 3 |
| **Validation** | {{shape summary}} |
| **Workflow status** | {{COMPLETE or BLOCKED or FAIL}} |
| **Open DQ register** | {{artifacts/intake/user_stories/<date>-open-dq.json}} |
| **Blocking open count** | {{blocking_row_count}} |
| **Non-blocking open count** | {{count of open non-blocking rows}} |
| **Gate reason** | {{gate_reason}} |

## What
- Files created/modified

## Why
- User request / BR# / story / plan reference

## How
- Rules, templates, skills, subagents, commands run

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | | |
| DoD checklist | | |
| Tests / evals | | |
| Shape status | {{PASS, PASS_WITH_WARNINGS, or FAIL}} | |
| Open DQ gate | {{PASS, FAIL, or SKIP}} | exit {{0, 1, or 2}} |
| Scope allowlist | | |

## Workflow status

`workflow_status: {{COMPLETE or BLOCKED or FAIL}}`

### BLOCKED

Use this block only when `workflow_status` is `BLOCKED`. Leave it out otherwise. List Open Questions in `scripts/clarification_priority.py` order, business findings first. Promoted note questions are included. An open `gxp_impact_decision` question is listed from the register: the story title, the description, and the Yes or No ask. It is not folded into the Clarification list. `blocking_row_count` and `open_blocking_ids` stay the register rows.

```
BLOCKED

Open Questions:
- {{id}} {{question}}

Action Required:
Answer or waive the listed DQs.
```

| Field | Value |
|-------|-------|
| blocking_row_count | {{n}} |
| open_blocking_ids | {{id, id}} |
| open_blocking_questions | {{question text}} |
| gate_reason | {{reason}} |

Do not write the completion banner. Do not write Next command as a success line.

### FAIL

Use this block only when `workflow_status` is `FAIL`.

Shape findings stay in Validation. Do not write the completion banner.

### COMPLETE

Use this block only when `workflow_status` is `COMPLETE`.

Open non-blocking rows are listed under Open items. Resolved blocking rows quote the operator answer beside the id.

## Behavior provenance
| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|

## Open items

Copy every register row. The JSON register wins if this table disagrees. Do not invent a row to fill an empty narrative.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| {{id}} | {{condition}} | {{true or false}} | {{open, answered, or waived}} | {{question, or the operator answer when resolved}} |

## Next command

Only when `workflow_status` is `COMPLETE`:

```
✅ /{{command}} complete.
**Next command:** /{{next}}
```

**Output path:** `artifacts/audit/{{date}}-{{command}}-{{task}}.md`
