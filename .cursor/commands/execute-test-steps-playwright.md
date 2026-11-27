# /execute-test-steps-playwright

## Invocation

`/execute-test-steps-playwright --CRM` or `/execute-test-steps-playwright --FNO` — run the `TS` rows already in a user-story test-case workbook for that application. Each case validates one user story. Do not author Playwright steps. Do not run a `BS` or `PS` row.

One flag per run. The flag is a key in `playwright_execution.applications` in `.cursor/config.yaml`. `--CRM` and `--FNO` are the current keys. A later Dynamics 365 application is another key plus a sitemap skill. The operator does not type the URL.

## Objective

`/generate-test-cases-from-user-stories` already wrote both bands into the workbook. This command does not create steps and does not write `artifacts/intake/execution_results/<date>-playwright-execution-steps.md`.

The workbook contains `TS` rows for each Test Case ID. The browser runs `TS01`, `TS02`, … only, and only for the selected application. A case with no `TS` rows stays unrun and is recorded as Open DQ.

Do not accept `playwright_steps_md`. Do not emit a `.spec.ts` or selectors. Do not write a story-to-execution workbook.

## Use Agents

- orchestrator-agent
- test-agent (mode `execute-playwright-steps`)

Do not spawn playwright-step-expander.

## Delegate to Subagents

- playwright-case-reader
- playwright-step-validator
- audit-trail-writer
- harness-updater (phase-changing)

## Enforce Rules

00, 07, 09, 10, 11, 22, 31.

## Use Templates / Skills

`audit-trail-template.md`

`.cursor/skills/playwright-steps-from-msd-cases/SKILL.md`

The sitemap skill named by the resolved registry entry. Current entries load `crm-sitemap-map` or `fno-sitemap-map`.

`.cursor/skills/intake-safety/SKILL.md`

## Runtime Inputs

### Required

- One application flag, for example `--CRM` or `--FNO`.
- `msd_e2e_excel` — `.xlsx` from `/generate-test-cases-from-user-stories`. One case is one user story. Business Process is that story's title. Register sheet uses the columns in `docs/intake/msd-test-case-rulebook.yaml`. Step rows are `TS`.

### Resolved, not typed

- `application_url` — the `url` on the registry entry. The browser host must be that entry's host.

### Not accepted

- `playwright_steps_md` — Playwright steps are the workbook `TS` rows. A separate markdown file is not a step source.
- A User Story Excel in place of the MSD workbook.
- A free-typed URL, a second flag, or a flag that is not in the registry.

## Execution policy

Plan → Act → Observe → Reflect (max 3). Iteration 1 Observe pass on the `TS`-only run set → stop and ask. Do not execute while that question is unanswered. Silence is not yes.

After the register is updated, stop again and ask **Approve**, **Reject**, or **Review First** before any Azure DevOps upload. Silence is not yes.

## Procedure

1. Resolve the flag:
   `python scripts/resolve_playwright_application.py --argument <flag>`
   Exit 2 is a blocking `missing_required_input`. Stop. Do not start the browser and do not write results. The question lists the arguments currently in the registry.
2. Intake safety: convert the workbook to CSV under `artifacts/intake/.pipeline/`, then `python scripts/intake-safety-scan.py` on that CSV. Exit 2 stops. Exit 1 stops until redaction or a dated waiver.
3. Output-path gate before any results write:
   `python scripts/output-path-gate.py --check artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx --json`
   Exit 2 (CONFLICT) → stop and ask **new** vs **overwrite**. Do not gate or write `playwright-execution-steps.md`. Do not write `playwright-execution-results.md`.
4. playwright-case-reader loads the register. Keep a `TS` row only when `Application / ISV`, split on ` / `, contains a token from the resolved entry. The execution handoff is those `TS` rows, in `TS01`, `TS02` order. A `BS` or `PS` row is not in that handoff. Cases for other applications are omitted.
5. playwright-step-validator checks the run set against that entry's sitemap skill, settled capture, and reference table. Fail when any run step has a `BS` or `PS` label, when a selected-application workbook `TS` row is missing, or when a control appears in neither those sources nor that `TS` cell. Parent Reflect on fail. Do not start the browser.
6. If the selected application has no `TS` rows, stop before the browser. Do not write the results workbook.
7. Stop and ask: **Should these Playwright steps be executed in the signed-in browser at the application link?**
   - **No** — command complete. Do not write the results workbook. Do not change the register. Actual Result stays empty. Status stays `Not Run`.
   - **Yes** — run the selected application's `TS` rows only in the signed-in browser at the resolved URL, including **New**, **Save**, **Post**, and every other recorded control. Skip cases with no `TS` rows. If the browser host is not the resolved host, stop. If the browser is on a sign-in page, stop and ask the operator to sign in. Do not invent credentials.
   - After each executed `TS` step, run `python scripts/playwright_register_results.py --workbook <msd_e2e_excel> --test-case-id <id> --step <TSnn> --status <Pass or Fail / Blocked> --actual-result <observed sentence>`. The sentence is what that step showed, such as `Navigation pane is expanded.` `Pass` when that step matched its Expected Result. A missed step is `Fail / Blocked`. A `TS` step that was not reached stays `Not Run`.
   - When that case's `TS` steps are finished, run the same script with `--close-case`. It confirms every `TS` row is Pass or Fail / Blocked and writes nothing. It does not write Status or Actual Result from Test Case Description.
   - Do not change Defect ID, Comments, step text, or any other column. Do not hand-edit the workbook.
   - Then write one case-level observation (`test_case_id`, `actual_result`, `pass_fail_status`) to `artifacts/intake/execution_results/<date>-playwright-execution-results.json`. `pass_fail_status` is `Pass` only when every `TS` step of that case passed, otherwise `Fail`. `actual_result` is one pointer per `TS` step, for example `- TS01. Navigation pane is expanded.` Do not join the steps into a paragraph. Run `python scripts/playwright_execution_results_xlsx.py --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --out artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx`. Do not hand-build that xlsx. Do not write a results markdown file. Cases with no `TS` rows stay Open DQ and are omitted. Do not write Pass/Fail for a case that was not run. If the stop is before any case runs, do not write the workbook and do not change the register.
   - Silence is not yes.
8. After the register save, run `python scripts/test_execution_approval.py --register artifacts/intake/execution_results/<date>-playwright-execution-open-dq.json --xlsx <user-story workbook> --case-id <each executed id>`. It opens blocking `DQ-TC-EXEC-APPROVAL-001`. The question names each Test Case id and the User Story title from that case's Business Process column. Ask **Approve**, **Reject**, or **Review First**. The agent that opens the row cannot answer or waive it. Reject or Review First leaves the run `BLOCKED` and does not upload. The Excel values stay as written.
9. Only **Approve** or a waiver runs `python scripts/push-test-execution-to-ado.py --xlsx <msd_e2e_excel> --push-result artifacts/intake/test_cases/<date>-ado-test-case-push-result.json --register artifacts/intake/execution_results/<date>-playwright-execution-open-dq.json --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --case-id <each executed id> --out artifacts/intake/execution_results/<date>-ado-test-execution-push-result.json`. The script reads `ADO_Token` and must not print it. It does not create Test Cases and does not patch `Microsoft.VSTS.TCM.Steps`. It does not post a Test Plans run. The test-run publisher stays in the script and is not called. For each executed Test Case it adds one tag, `Pass` or `Fail`, from that case's Pass/Fail Status. `Fail / Blocked` is the tag `Fail`. It does not tag individual `TS` steps. It posts the case Actual Result pointer list as a Discussion comment. A case with no single Test Case id is a blocking `missing_required_input`. Do not invent an id.
10. Audit records the browser answer and the upload answer. A stop at either question records that answer as pending.
11. harness-updater updates the harness. Orchestrator does not write `docs/harness/**`.

## Run rule

The browser uses the Detailed Test Step and Expected Result of each selected `TS` row. After a yes, the register writer sets Status and Actual Result on those `TS` rows. `--close-case` writes nothing else.

## Definition of Done

- [ ] Intake-safety exit 0, or exit 1 with a recorded waiver
- [ ] Output-path gate CLEAR for the results file, or CONFLICT resolved by **new** or **overwrite**
- [ ] One registry flag resolved; the browser host is that entry's host
- [ ] No Playwright steps were authored by this command
- [ ] Run set is `TS` rows for the selected application only
- [ ] Step validator passed against that entry's sitemap, settled capture, and reference table
- [ ] Execution question asked before the browser starts
- [ ] Browser started only after an explicit yes
- [ ] No `BS` or `PS` row was executed
- [ ] After yes, each executed `TS` row has Status and Actual Result
- [ ] Register Status is `Pass` or `Fail / Blocked`
- [ ] Results workbook written by `scripts/playwright_execution_results_xlsx.py` only after an explicit yes, and omitted on **No**
- [ ] Columns are Test Case ID, Test Description, Test Steps, Expected Result, Actual Result, Pass/Fail Status
- [ ] One row per executed Test Case ID; Test Steps are `TS` lines
- [ ] No `playwright-execution-results.md` was written
- [ ] No story-to-execution workbook was written
- [ ] `DQ-TC-EXEC-APPROVAL-001` answered Approve or waived before `push-test-execution-to-ado.py` adds the `Pass` or `Fail` tag and the Discussion comment
- [ ] Audit written, including the browser answer and the upload answer (yes, no, pending, Approve, Reject, or Review First)
- [ ] Harness updated

## Next command

After **No**, or after the upload script exits 0:

> ✅ `/execute-test-steps-playwright` complete.
> **Next command:** Review `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx`.

`COMPLETE` requires the upload approval answered Approve or waived and the upload script exit 0. An open approval row, Reject, or Review First blocks the banner. While either question is unanswered, do not print the complete line.
