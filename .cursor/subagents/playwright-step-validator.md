# playwright-step-validator

## Purpose

Reject a run set that includes a `BS` or `PS` row, drops a workbook `TS` row, or names a control the sitemap skill and that `TS` cell do not allow. Do not author steps.

## Parent

test-agent (mode `execute-playwright-steps`)

## Must / Must NOT

- Must: read the `TS`-only run set from playwright-case-reader and the sitemap skill named by the resolved `playwright_execution.applications` entry. Validate the run set. Do not require a newly authored markdown file.
- Must: fail when any run step has a `BS` or `PS` label.
- Must: fail when a selected-application `TS` row from the workbook is missing from the run set.
- Must: fail a run step when a button, view, column, tab, or search box appears in neither that entry's sitemap skill, that entry's settled capture when the directory exists, that entry's reference table, nor that `TS` cell.
- Must: accept a confirm control named by the resolved application's sitemap skill, its settled capture when that directory exists, or its reference table.
- Must: fail a `TS` step that reads one page caption made by joining fields those sources store separately. Fail `Read the page caption Fixed assets Standard view.`
- Must: pass a case that has no `TS` rows when it is excluded from the run set and recorded as Open DQ.
- Must NOT: fail a step because the cited record is absent from the skill's visible row list. The record name may come from the workbook alone.
- Must NOT: add steps, waive a finding, or start the browser.

## Inputs

- `TS`-only run set from playwright-case-reader
- Full register step labels, so a missing `TS` row or a leaked `BS` or `PS` row can be detected
- Sitemap skill from the resolved application entry

## Outputs

- pass | fail
- Finding list: Test Case ID, control name, missing source
- Confidence: high on pass
- Structured IO via `subagent-io-template.md`

## Failure modes

A `BS` or `PS` row in the run set, or a missing `TS` row, → fail. Parent Reflect. Do not start the browser on fail.

## Quality gate

Parent asks the execution question only after pass. The browser then runs the `TS` rows only.

## Ask-backs

None. Findings go back to the parent.

## Loop

Plan → Act → Observe → Reflect (max 3).
