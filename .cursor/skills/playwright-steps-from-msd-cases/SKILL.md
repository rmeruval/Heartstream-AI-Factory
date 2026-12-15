---
name: playwright-steps-from-msd-cases
description: >-
  Execute Playwright steps that /generate-test-cases-from-user-stories already
  wrote as integer Test Step rows on the Test Cases sheet. Use for
  /execute-test-steps-playwright. Do not author steps. Do not search that
  sheet for a TS, BS, or PS label. Ask before the browser. Silence is not yes.
---

# Execute Test Step rows from a user-story test-case workbook

This skill does not author Playwright steps. `/generate-test-cases-from-user-stories` already wrote them as `Test Step` `1`, `2`, `3` with `Step Action` and `Step Expected` on the `Test Cases` sheet. Do not write `artifacts/intake/execution_results/<date>-playwright-execution-steps.md`. Do not accept `playwright_steps_md`. Do not write a story-to-execution workbook.

The browser runs those integer steps, and only for the selected application. A case with no integer `Test Step` rows is skipped and recorded as Open DQ. A case whose `Description` contains `Execution Status: Blocked - Pending Clarification` is skipped and recorded as Open DQ.

## Inputs

- One application flag. Resolve it with `python scripts/resolve_playwright_application.py --argument <flag>`. One known flag exits 0. A missing flag, an unknown flag, or two flags exits 2 and stops the run. Current flags are `--CRM` and `--FNO`. A later application is another key in `playwright_execution.applications`.
- `msd_e2e_excel` — the public `Test Cases` sheet. Columns are the `ado_import` order in `docs/intake/msd-test-case-rulebook.yaml`. `Test Case ID` is read from `Description`. `Application:` in `PreTest Setup / Test Data / Security Role` selects the application. `Sales` matches `--CRM`. When that cell has no `Application:` label, `signed in to Sales` matches `--CRM` and `signed in to Finance and Operations` matches `--FNO`.
- `application_url` — the resolved `url`. The browser host must be the resolved `host`. The operator does not type the URL.

## Run set

playwright-case-reader loads the `Test Cases` sheet. Keep a case only when `Application:` matches a token from `application_isv_tokens`, or when the signed-in sentence names that token and the cell has no `Application:` label. The handoff is that case's integer `Test Step` rows, in `1`, `2`, `3` order. Do not search this sheet for a `TS`, `BS`, or `PS` label. playwright-step-validator fails the run when any step in that set has a `BS` or `PS` label, or when a selected-application integer `Test Step` row is missing.

A button, view, column, tab, or search box on a `Step Action` is allowed only when the resolved sitemap skill lists it or that cell already names it. Do not add steps.

## Prerequisite records

After the validator passes, run `python scripts/execution_test_data.py --workbook <msd_e2e_excel> --feature-dir Sprints/Sprint_1/<feature> --application <flag>`. A case with `Use: existing` needs the record named under `Record opened`. A case with `Use: create` has no feature-file row. A blocked shell is omitted and is not a reason to create a record. If the feature file is missing while any selected case opens an existing record, stop and ask the operator to run `/create-test-data`. Do not invent fields.

Stop and ask: **Should I open the signed-in browser and check these prerequisite records?**

- **No** — stop. Do not write the results workbook. Do not create records.
- **Yes** — search each key. A sign-in page stops the run until the operator signs in. Do not invent credentials.
- Silence is not yes.

If any key is missing, stop and ask: **These records were not found. Should I create them once from prerequisite-test-data.md?** The question names each missing key.

- **No** — do not create them. Drop every selected case that opens a missing key. Cases that only create their own record can still be offered.
- **Yes** — create each missing record once, using only the fields on that feature-file row, then ask whether to execute.
- Silence is not yes.

When every required key is already present, ask whether to execute. A step that says `using Test Data` or `named in Test Data` uses the value from that case's `test-data.md`. Do not type another case's values, and do not retype a field the case file says is defined in the feature file.

## Ask before execution

After the prerequisite keys are present, or after the operator declines to create a missing key and the remaining cases do not open it, stop and ask:

**Should these Playwright steps be executed in the signed-in browser at the application link?**

- **No** — stop. Do not write the results workbook. Do not change the source workbook.
- **Yes** — run only the selected application's integer `Test Step` rows in the signed-in browser at the resolved URL, including **New**, **Save**, **Post**, and every other recorded control. Skip cases with no integer steps and skip blocked shells. A step that says `using Test Data` or `named in Test Data` uses the value from that case's `test-data.md`. Do not type another case's values, and do not retype a field the case file says is defined in the feature file. Do not call `python scripts/playwright_register_results.py` for this sheet. It has no Status or Actual Result column. Write case-level observations JSON (`test_case_id`, `actual_result`, `pass_fail_status` only) for cases that were run, then `python scripts/playwright_execution_results_xlsx.py` so it writes `Sprints/Sprint_1/<feature>/<date>-playwright-execution-results.xlsx`. One row per executed Test Case ID. `Pass` on that sheet only when every integer step passed. Do not hand-build the results workbook. Do not write `playwright-execution-results.md`. After each integer Test Step of a case that was run, save that page as a PNG. A step that fails, and each later step recorded for that case, gets its own PNG. Then `python scripts/sprint_output.py execution-results --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --feature-dir Sprints/Sprint_1/<feature>` and `python scripts/sprint_output.py evidence-docx --manifest <manifest.json> --feature-dir Sprints/Sprint_1/<feature> --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json`. `evidence.docx` embeds one screenshot per integer Test Step, in step order. The script refuses the document when any executed step has no screenshot. Each screenshot is kept at `evidence/<step>.png` in that case folder, and that file is what `evidence.docx` embeds. `execution-result.md` and `evidence.docx` are written at `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/`. A case that was not run gets neither file. A sign-in page stops the run until the operator signs in. Do not invent credentials. Do not write Pass/Fail for a case that was not run.

Each step observation is one short sentence of what that step showed, such as `Navigation pane is expanded.` The case `actual_result` is one pointer per step:

```
- 1. Navigation pane is expanded.
- 2. Filter option is not visible.
```

State the outcome only. Do not write a paragraph, a column inventory, a browser-title echo, or a repeated company header unless that step checked it. Do not add a fact that was not observed.
- Silence is not yes. Do not start the browser while the question is unanswered.

## Ask before the Azure DevOps upload

After the results workbook is written, `python scripts/test_execution_approval.py` opens `DQ-TC-EXEC-APPROVAL-001`. Ask **Approve**, **Reject**, or **Review First**. Silence is not yes. The agent that opens the row cannot answer or waive it.

Only **Approve** or a waiver runs `python scripts/push-test-execution-to-ado.py`. It updates each existing Test Case from `artifacts/intake/test_cases/<input-stem>/<date>-ado-test-case-push-result.json`. The Test Case gets one tag, `Pass` or `Fail`, from that case's observation. Individual steps are not tagged. A Status cell on the `Test Cases` sheet is not required. The case Actual Result pointer list is posted as a Discussion comment. It does not create Test Cases, does not patch `Microsoft.VSTS.TCM.Steps`, and does not post a Test Plans run. The test-run publisher stays in the script and is not called. A case with no single Test Case id stops the upload.

Do not emit a `.spec.ts` or a selector.
