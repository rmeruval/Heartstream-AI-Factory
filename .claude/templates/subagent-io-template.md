# Subagent I/O Contract

| Field | Value |
|-------|-------|
| Subagent | |
| Parent | |
| Task | |
| Confidence | high / medium / low |

## Purpose
Single sentence: bounded task.

## Inputs
- (field: type, description)

## Outputs
- Paths:
- `open_dq[]`. Each object:

```json
{
  "condition": "missing_application",
  "blocking": true,
  "question": "One sentence the operator can answer.",
  "scope": "case-or-story-id",
  "source_path": "path",
  "source_locator": "file#locator",
  "raised_by": "subagent-name"
}
```

`blocking` is `true` or `false`. Classification: `.claude/templates/plan-as-input-protocol.md`. Omit the blocked object from the success payload when `blocking` is `true`. Return unaffected objects.

The specialist does not set `status`, `answer`, or `resolved_at`. The parent assigns `id`, `command`, `owner`, `status: open`, `created_at`, and `answer: null`. The parent stops the public write when any row has `"blocking": true`. On `/generate-user-stories-from-transcript`, the parent also does not delegate user-story generation while that row is `open`.

## Failure modes
Incomplete input → return `open_dq[]` with explicit gaps. Do not invent.

## Quality gate
Criteria the parent uses to accept or reject. A returned row with `"blocking": true` is not a pass for the affected scope.

## Ask-backs
Return `open_dq[]`. Do not invent. Do not write "do not stop the parent." The parent stops the public write for `"blocking": true` and continues for `"blocking": false`. On `/generate-user-stories-from-transcript`, `"blocking": true` also stops Act. `"blocking": false` does not.

## Audit
Parent records subagent IO in the parent audit. Optional own note only if the subagent persists files.
