---
description: Mandatory audit trail and harness
alwaysApply: true
---

# Audit Trail

Every **public command** completing or escalating must persist:

`artifacts/audit/<YYYY-MM-DD>-<command>-<task>.md`

The orchestrator writes `artifacts/audit/<YYYY-MM-DD>-orchestrator-agent-<command>.md`. Primary agents write their own audit when they run outside a parent command. **Subagents** return structured IO + confidence to the parent; they do not write a second audit unless the parent command names them as the audit owner (`audit-trail-writer`).

Required sections: What, Why, How, Validation, Workflow status, Manual Effort Summary, Workflow Metrics Summary, Open Items, Next command.

**Workflow Metrics Summary** is written automatically to `artifacts/metrics/<run>.md` and the JSON twin when a public command prompt is submitted. `scripts/workflow_metrics.py finish` closes that run, or refreshes the same files when the hook already closed them, including after Approve or waive moves the run from BLOCKED to COMPLETE. That refresh keeps the model and token fields already stored on the file. The agent stop hook can close the clock earlier. The markdown file is plain text. An ADO push script writes its own run. The summary records the command, model, start, end, duration, token counts when the session reports them, blocking clarification counts, review actions, approval actions, total human interventions, and workflow status. `model` is stored when the hook sends it. `model_id` is stored as the model only when `model` is missing. `input_tokens` is stored as prompt tokens and `output_tokens` as completion tokens. Total tokens are their sum. Missing model or token figures stay `not reported` when Cursor hooks are disabled, the app version does not emit those fields, or the agent turn never triggered `stop`/`afterAgentResponse`.

**Manual Effort Summary** is produced by `scripts/manual_effort_summary.py` from the Open DQ register, the working CSV when the command wrote one, and an optional activity log. Copy that text into the audit. It reports clarification, review, approval, manual triggers, and human touchpoints. It does not change blocking, clarification, reconciliation, fit-gap, reviewer guidance, or the approval gate. `Workflow Status` in the summary is the same `workflow_status` as the audit.

Workflow status is copied from the validation report field `workflow_status`. It is `COMPLETE`, `BLOCKED`, or `FAIL`. Shape PASS is not `COMPLETE`. Shape FAIL is not, by itself, the workflow status when the Open DQ gate blocked the run.

**Open Question Resolution Log** (`/generate-user-stories-from-transcript`): the audit carries one table with every open-question row: Question ID, Story ID, Story Title, Category, Question Text, User Response, Final Stored Value, Timestamp, Resolution Type (Answered, Waived, or Open), plus the append-only event history. Render it with `python scripts/open_questions.py audit --register <open-dq.json> --audit-md <audit.md>`; it replaces the marked block in an existing audit and never creates the audit file.

The completion banner is legal only when `workflow_status` is `COMPLETE` (gate exit 0). On `/generate-user-stories-from-transcript`, `COMPLETE` also requires `DQ-US-APPROVAL-001` to be answered Approve or waived. An open package-approval row, or an answer of Reject or Review First, keeps the run `BLOCKED` and blocks the Azure DevOps push. When a Feature title already exists, `COMPLETE` also requires `DQ-US-PUSH-SCOPE-001` answered **Push new** and a successful create of the New rows only, or answered **Cancel** with no create. **Review** or an open scope row keeps the run `BLOCKED` and creates nothing. A run with no existing Feature title does not open that row. On `/generate-test-cases-from-user-stories`, `COMPLETE` also requires `DQ-TC-APPROVAL-001` to be answered Approve or waived. An open `DQ-TC-LINK-001`, an open `DQ-TC-APPROVAL-001`, or an answer of Reject or Review First keeps the run `BLOCKED` and blocks the Azure DevOps push. The approval row is not opened while `DQ-TC-LINK-001` is open. On `/execute-test-steps-playwright`, `COMPLETE` also requires `DQ-TC-EXEC-APPROVAL-001` to be answered Approve or waived and `scripts/push-test-execution-to-ado.py` exit 0. An open `DQ-TC-EXEC-APPROVAL-001`, or an answer of Reject or Review First, keeps the run `BLOCKED` and blocks the execution upload. A **No** to the browser question completes with no register writes and no upload.

```
✅ /<command> complete.
**Next command:** /<next>
```

When `workflow_status` is `BLOCKED`, the user-facing text is the questions and the action. List Open Questions in the order from `scripts/clarification_priority.py`: business findings first, then catalog, safety, overwrite, and file questions. Promoted note questions are included in that list. When an open blocking row has condition `gxp_impact_decision`, list that question from the register in this block. The question is the story title, the description, and the Yes or No ask. Do not fold it into the Clarification list. `blocking_row_count` and `open_blocking_ids` stay the register rows. Do not print the completion banner and do not announce Next command as success:

```
BLOCKED

Open Questions:
- <id> <question>

Action Required:
Answer or waive the listed DQs.
```

The same audit records `blocking_row_count`, `open_blocking_ids`, `open_blocking_questions`, and `gate_reason`.

When `workflow_status` is `FAIL`, name the shape findings. Do not print the completion banner.

No secrets/PHI in audits.

Only `harness-updater` writes `docs/harness/progress.md` and `docs/harness/decisions.md`. Decisions are **append-only** — never overwrite a prior row; supersede with a new row.

## Phase-changing commands (must call harness-updater)

- `/generate-user-stories-from-transcript`
- `/generate-test-cases-from-user-stories`
- `/expand-test-coverage`
- `/execute-test-steps-playwright`

`/process-work-items-csv`, `/evaluate-user-stories`, and `/generate-html-for-user-stories` still require an audit. They call harness-updater only when they move a row on `progress.md`.
