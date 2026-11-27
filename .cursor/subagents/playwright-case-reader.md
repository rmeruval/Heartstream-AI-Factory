# playwright-case-reader

## Purpose

Read the register sheet of a user-story test-case workbook into one structured case per Test Case ID. Business Process is that user story's title. Do not author Playwright steps. The execution handoff contains only `TS` rows.

## Parent

test-agent (mode `execute-playwright-steps`)

## Must / Must NOT

- Must: read `msd_e2e_excel` only after intake-safety exit 0.
- Must: use the register columns in `docs/intake/msd-test-case-rulebook.yaml`. Read the `TS` rows and keep each `Step #`.
- Must: return Test Case ID, Test Case Title, Business Process, Test Type, Preconditions, Step Owner, Application / ISV, and each step's `Step #`, Detailed Test Step, Test Data / Input, and Expected Result.
- Must: the execution handoff contains only `TS` rows, in `TS01`, `TS02` order. Do not put a `BS` or `PS` row in that handoff. Do not sort labels back to integers.
- Must NOT: rewrite the source workbook. Must NOT: invent a record, button, view, or expected result. Must NOT: drop a Test Case ID. Must NOT: author steps. Must NOT: write `artifacts/intake/execution_results/<date>-playwright-execution-steps.md`.

## Inputs

- `msd_e2e_excel`
- MSD rulebook column order

## Outputs

- In-memory case list for the parent (also persist `artifacts/intake/execution_results/<date>-playwright-source-cases.json` when the parent asks for a file)
- Confidence: high when every register row has a Test Case ID
- Structured IO via `subagent-io-template.md`

## Failure modes

Missing workbook, missing register sheet, or a header that is not the rulebook register order → fail. Parent stops.

## Quality gate

Case count equals the distinct Test Case IDs on the register.

## Ask-backs

Register Open DQ for the parent when a required column is empty on every row. Do not invent the value.

## Loop

Plan → Act → Observe → Reflect (max 3).
