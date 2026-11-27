# Agent Audit — factory change — ADO human approval and feature reuse

> No secrets, credentials, or tokens. No Azure DevOps work items were created or deleted.

| Field | Value |
|-------|-------|
| **Date** | 2026-10-29 |
| **Command / Agent** | `/generate-user-stories-from-transcript` contract |
| **Iteration** | 1 of 3 |
| **Validation** | Push unit tests passed. No live Azure DevOps call. |

## What

- `scripts/push-user-stories-to-ado.py` now has a read-only `--reconcile` preview and refuses to create work items unless `--approval` matches that preview.
- A Feature with the same normalized title is reused. The preview shows whether the description matches. A description difference does not create a second Feature.
- Several matches with the same title stay `choose_id` until the approval names one of the candidate ids.
- A User Story already under that Feature is skipped. New stories link to the reused Feature. A reused Feature is not moved to another Epic.
- The transcript command, skill, orchestrator, human-gate rules, pipeline, and config stop after the preview until the operator says **approve** or **yes**.
- `scripts/push-test-cases-to-ado.py` reads Feature ids from `reused` and then `created`.

## Why

The push created a new Epic and a new Feature on every run. Parent links existed only among items created in that run, so a title that already existed in Heartstream_agile was duplicated. The operator required a human approval checkpoint before any User Story is pushed, and reuse of an existing Feature by title.

## How

Match and approval checks are pure functions over an injected catalog. The network read (`WIQL`, then work-item batch) stays in `fetch_catalog`. `--reconcile` never posts. `--approval` is required before `create_work_item`. The token is not written to this audit.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Reuse when the description differs | Pass | `scripts/test_push_user_stories_to_ado.py` (14 tests) |
| Create only when the title is new | Pass | same run |
| `choose_id` and a stale or missing approval create nothing | Pass | same run |
| Story already under the reused Feature is skipped | Pass | same run |
| Epic with the workshop title is reused | Pass | same run |
| Test-case link uses a reused Feature id | Pass | `test_reused_feature_is_linked` in `scripts/test_push_test_cases_feature_links.py` |
| Live Azure DevOps create | Not run | This change does not push and does not delete existing work items |

## Behavior provenance

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| ADO-PUSH-001 | Stop after the reconcile preview. Push only after the operator says approve or yes. Reuse one Feature with the same normalized title, and show a description difference without creating a second Feature. | Operator request, 2026-10-29 | High |

## Open items

- Work items already in Azure DevOps, including earlier duplicate Features, were left in place.
- `scripts/test_push_test_cases_feature_links.py` `test_recorded_feature_titles` still reads `artifacts/intake/2026-10-20-msd-source-stories.json`. That file is not in this checkout. The new reused-feature assertion ran before that missing-file failure.

## Next command

The next `/generate-user-stories-from-transcript` run writes the Excel, writes the reconcile preview, and stops. It does not create Azure DevOps work items until the operator says approve or yes.

**Output path:** `artifacts/audit/2026-10-29-ado-human-approval-and-feature-reuse.md`
