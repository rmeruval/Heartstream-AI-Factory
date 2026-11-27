---
name: playwright-steps-from-msd-cases
description: >-
  Execute Playwright steps that /generate-test-cases-from-user-stories already
  wrote as PS rows. Use for /execute-test-steps-playwright. Do not author
  steps. Do not run BS rows. Ask before the browser. Silence is not yes.
---

# Execute PS rows from a user-story test-case workbook

This skill does not author Playwright steps. `/generate-test-cases-from-user-stories` already wrote them as `PS01`, `PS02`, … in the workbook. Do not write `artifacts/intake/execution_results/<date>-playwright-execution-steps.md`. Do not accept `playwright_steps_md`. Do not write a story-to-execution workbook.

The workbook contains both `BS` and `PS` rows. The browser runs only rows whose `Step #` is `PS01`, `PS02`, and so on, and only for the selected application. It must not run `BS01`, `BS02`, … from the same case. A case with no `PS` rows is skipped and recorded as Open DQ. Do not fall back to `BS` rows.

## Inputs

- One application flag. Resolve it with `python scripts/resolve_playwright_application.py --argument <flag>`. One known flag exits 0. A missing flag, an unknown flag, or two flags exits 2 and stops the run. Current flags are `--CRM` and `--FNO`. A later application is another key in `playwright_execution.applications`.
- `msd_e2e_excel` — register sheet, 17 columns from `docs/intake/msd-test-case-rulebook.yaml`. Business Process is the user story title. A sprint result is that story's `PS` rows.
- `application_url` — the resolved `url`. The browser host must be the resolved `host`. The operator does not type the URL.

## Run set

playwright-case-reader loads both bands. Keep a `PS` row only when `Application / ISV`, split on ` / `, contains a token from `application_isv_tokens`. playwright-step-validator fails the run when any step in that set has a `BS` label, or when a selected-application workbook `PS` row is missing.

A button, view, column, tab, or search box on a `PS` row is allowed only when the resolved sitemap skill lists it or that `PS` cell already names it. Do not add steps.

## Ask before execution

After the validator passes, stop and ask:

**Should these Playwright steps be executed in the signed-in browser at the application link?**

- **No** — stop. Do not write the results workbook. Do not change the register. Actual Result stays empty. Status stays `Not Run`.
- **Yes** — run only the selected application's `PS` rows in the signed-in browser at the resolved URL, including **New**, **Save**, **Post**, and every other recorded control. Skip cases with no `PS` rows. After each `PS` step, `python scripts/playwright_register_results.py` writes that row's Status (`Pass` or `Fail / Blocked`) and Actual Result. `--close-case` then sets Status on the `BS` rows of that Test Case ID and does not write their Actual Result. The browser does not run `BS` rows. Write case-level observations JSON (`test_case_id`, `actual_result`, `pass_fail_status` only) for cases that were run, then `python scripts/playwright_execution_results_xlsx.py` so it writes `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx`. One row per executed Test Case ID. `Pass` on that sheet only when every `PS` step passed. Do not hand-build either workbook. Do not write `playwright-execution-results.md`. A sign-in page stops the run until the operator signs in. Do not invent credentials. Do not write Pass/Fail for a case that was not run.

Each `PS` Actual Result is one short sentence of what that step showed, such as `Navigation pane is expanded.` The case `actual_result` is one pointer per step:

```
- PS01. Navigation pane is expanded.
- PS02. Filter option is not visible.
```

State the outcome only. Do not write a paragraph, a column inventory, a browser-title echo, or a repeated company header unless that step checked it. Do not add a fact that was not observed.
- Silence is not yes. Do not start the browser while the question is unanswered.

## Ask before the Azure DevOps upload

After the register save, `python scripts/test_execution_approval.py` opens `DQ-TC-EXEC-APPROVAL-001`. Ask **Approve**, **Reject**, or **Review First**. Silence is not yes. The agent that opens the row cannot answer or waive it.

Only **Approve** or a waiver runs `python scripts/push-test-execution-to-ado.py`. It updates each existing Test Case from `artifacts/intake/test_cases/<date>-ado-test-case-push-result.json`. The Test Case gets one tag, `Pass` or `Fail`, from that case's Pass/Fail Status. `Fail / Blocked` on the register is the tag `Fail`. Individual `PS` steps are not tagged. The case Actual Result pointer list is posted as a Discussion comment. It does not create Test Cases, does not patch `Microsoft.VSTS.TCM.Steps`, and does not post a Test Plans run. The test-run publisher stays in the script and is not called. A case with no single Test Case id stops the upload.

Do not emit a `.spec.ts` or a selector.
