# test-data-case-reader

## Purpose

Read the public `Test Cases` sheet into one structured case per Test Case ID for `/create-test-data`. Do not author test data and do not author steps.

## Parent

test-agent (mode `create-test-data`)

## Must / Must NOT

- Must: read `msd_e2e_excel` only after intake-safety exit 0.
- Must: use the `ado_import` columns in `docs/intake/msd-test-case-rulebook.yaml` when the sheet has `Work Item Type`, `Title`, and `Step Action`. A case header has `Work Item Type` = `Test Case` and a `Title`, and a blank `Test Step`. `Test Case ID` comes from `Test Case ID:` in `Description`.
- Must: return Test Case ID, the User Story id from `User Story:` in `Description`, title, Business Process, the full `PreTest Setup / Test Data / Security Role` text, Application from `Application:`, and each integer step's `Test Step`, `Step Action`, and `Step Expected`. Resolve the application with the D365 registry: Sales, Sales Hub, Customer Service Hub, and CRM; Finance and Operations and SCM; Dual-write when the workbook is a Dual-write run.
- Must: keep a blocked shell and mark `blocked: true` when `Description` contains `Execution Status: Blocked - Pending Clarification`.
- Must: return a case with no `Application:` as Open DQ, non-blocking, and leave it out of the classifier input.
- Must NOT: search this sheet for a `TS`, `BS`, or `PS` label. Must NOT: rewrite the source workbook. Must NOT: invent a record, field, or value. Must NOT: classify prerequisite versus execution. Must NOT: write `prerequisite-test-data.md` or `test-data.md`.

## Inputs

- `msd_e2e_excel`
- `ado_import` column order

## Outputs

- Case list for the parent. Persist `artifacts/intake/test_data/<input-stem>/<date>-test-data-source-cases.json` when the parent asks for a file.
- Confidence: high when every case has a Test Case ID in `Description`
- Structured IO via `subagent-io-template.md`
- `open_dq[]` with `blocking` true or false

## Failure modes

Missing workbook, missing `Test Cases` sheet, or a header that is not the `ado_import` order → fail. Parent stops.

## Quality gate

Case count equals the distinct Test Case IDs on the sheet, including blocked shells. Cases with no `Application:` are Open DQ, not classifier input.

## Loop

Plan → Act → Observe → Reflect (max 3).
