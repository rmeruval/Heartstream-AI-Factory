---
description: Run integer Test Step rows on the public Test Cases sheet. This command does not create steps.
argument-hint: '[--CRM | --FNO] <msd_e2e_excel>'
model: sonnet
---


Arguments: $ARGUMENTS

# /execute-test-steps-playwright

## Claude execution mode

You (the main session) run this command directly. Read `.claude/agents/orchestrator-agent.md` and each primary agent file named below, and follow them as procedure in this session. Do not invoke a primary via the Agent tool — each one says so in its own banner.

- Where the text says "spawn", "route" or "delegate to" a primary agent, follow that primary's procedure yourself, within its write allowlist in `.claude/scope.yaml`.
- Delegate leaf specialists with the Agent tool: `subagent_type` is the specialist name (`.claude/agents/<name>.md`). Specialists cannot spawn others, so you spawn every specialist yourself, in the order the primary specifies.
- Independent specialists may run in parallel in one message; respect the ordering in the Orchestration table.
- Hooks and permissions come from `.claude/settings.json`; do not work around a blocked action.

## Invocation

`/execute-test-steps-playwright --CRM` or `/execute-test-steps-playwright --FNO` — run the integer `Test Step` rows already on the public `Test Cases` sheet for that application. Each case validates one user story. Do not author Playwright steps. Do not search that sheet for a `TS`, `BS`, or `PS` label.

One flag per run. The flag is a key in `playwright_execution.applications` in `.claude/config.yaml`. `--CRM` and `--FNO` are the current keys. A later Dynamics 365 application is another key plus a sitemap skill. The operator does not type the URL.

## Objective

`/generate-test-cases-from-user-stories` already wrote `Step Action` and `Step Expected` on the `Test Cases` sheet. This command does not create steps and does not write `artifacts/intake/execution_results/<date>-playwright-execution-steps.md`.

A case is a row with `Work Item Type` = `Test Case` and a `Title`. `Test Case ID` is the `Test Case ID:` value in `Description`. The browser runs the following rows whose `Test Step` is `1`, `2`, `3`, in that order, and only for the selected application. `Step Action` is the step. `Step Expected` is the expected result. A case with no integer `Test Step` rows stays unrun and is recorded as Open DQ. A case whose `Description` contains `Execution Status: Blocked - Pending Clarification` stays unrun and is recorded as Open DQ.

Do not accept `playwright_steps_md`. Do not emit a `.spec.ts` or selectors. Do not write a story-to-execution workbook.

## Use Agents

- orchestrator-agent
- test-agent (mode `execute-playwright-steps`)

Do not spawn playwright-step-expander. test-agent (`execute-playwright-steps`) dispatches the specialists on `.claude/agents/test-agent.md`. `audit-trail-writer` and `harness-updater` stay on orchestrator-agent.

## Enforce Rules

00, 07, 09, 10, 11, 22, 31.

## Use Templates / Skills

`audit-trail-template.md`

`.claude/skills/playwright-steps-from-msd-cases/SKILL.md`

The sitemap skill named by the resolved registry entry. Current entries load `crm-sitemap-map` or `fno-sitemap-map`.

`.claude/skills/intake-safety/SKILL.md`

## Runtime Inputs

### Required

- One application flag, for example `--CRM` or `--FNO`.
- `msd_e2e_excel` — `.xlsx` from `/generate-test-cases-from-user-stories`. One case is one user story. The public sheet is `Test Cases`. Columns are the `ado_import` order in `docs/intake/msd-test-case-rulebook.yaml`. Step rows are integer `Test Step` values.

### Resolved, not typed

- `application_url` — the `url` on the registry entry. The browser host must be that entry's host.

### Not accepted

- `playwright_steps_md` — Playwright steps are the workbook `Test Step` rows. A separate markdown file is not a step source.
- A User Story Excel in place of the MSD workbook.
- A free-typed URL, a second flag, or a flag that is not in the registry.

## Execution policy

Plan → Act → Observe → Reflect (max 3). Iteration 1 Observe pass on the integer `Test Step` run set → stop and ask. Do not execute while that question is unanswered. Silence is not yes.

After the results workbook is written, stop again and ask **Approve**, **Reject**, or **Review First** before any Azure DevOps upload. Silence is not yes.

## Procedure

1. Resolve the flag:
   `python scripts/resolve_playwright_application.py --argument <flag>`
   Exit 2 is a blocking `missing_required_input`. Stop. Do not start the browser and do not write results. The question lists the arguments currently in the registry.
2. Intake safety: convert the workbook to CSV under `artifacts/intake/.pipeline/`, then `python scripts/intake-safety-scan.py` on that CSV. Exit 2 stops. Exit 1 stops until redaction or a dated waiver.
3. `python scripts/publish_sprint_content.py pull --application <CRM-or-FNO>`. Exit 2 stops the command before any results file is written. Do not discard uncommitted files in the clone. Sales, Sales Hub, Customer Service Hub, and CRM use `--application CRM` (branch `crm`). Finance and Operations uses `--application FNO` (branch `fno`). If the run cites both or neither, stop and ask which one. Do not pick. Do not use `main`. The commit author is the Git user name and email from Cursor on this machine, including the GitHub account linked there. The factory config does not store that name. If Git has no user name or email, exit 2 and ask the operator to set both in Cursor. Do not write a name into the config.
4. Resolve the feature folder: `python scripts/sprint_output.py resolve --workbook <msd_e2e_excel> --json`. `<feature_dir>` is `feature_dir` from that JSON. It is a folder in the test-suite clone, not in the factory. Exit 2 is blocking `missing_required_input`. Stop and ask **What is the Feature ID?** Do not invent a feature name.
5. Output-path gate before any results write:
   `python scripts/output-path-gate.py --check <feature_dir>/<date>-playwright-execution-results.xlsx --json`
   Exit 2 (CONFLICT) → stop and ask **new** vs **overwrite**. Do not gate or write `playwright-execution-steps.md`. Do not write `playwright-execution-results.md`.
6. playwright-case-reader loads the `Test Cases` sheet. Keep a case only when `Application:` in `PreTest Setup / Test Data / Security Role` matches a token from the resolved entry, or when that cell has no `Application:` label and says `signed in to Sales` for `--CRM` or `signed in to Finance and Operations` for `--FNO`. `Sales` matches `--CRM`. `Finance and Operations` matches `--FNO`. The execution handoff is that case's integer `Test Step` rows, in `1`, `2`, `3` order. Do not search this sheet for a `TS`, `BS`, or `PS` label. Cases for other applications are omitted. A blocked shell is omitted and recorded as Open DQ.
7. playwright-step-validator checks the run set against that entry's sitemap skill, settled capture, and reference table. Fail when any run step has a `BS` or `PS` label, when a selected-application integer `Test Step` row is missing, or when a control appears in neither those sources nor that `Step Action` cell. Parent Reflect on fail. Do not start the browser.
8. If the selected application has no integer `Test Step` rows, stop before the browser. Do not write the results workbook.
9. `python scripts/execution_test_data.py --workbook <msd_e2e_excel> --feature-dir <feature_dir> --application <flag>` lists the selected cases, the prerequisite rows they open, and each case's execution fields. A case with `Use: existing` needs the record named under `Record opened`. A case with `Use: create` has no feature-file row. A blocked shell is omitted and is not a reason to create a record. If the feature file is missing while any selected case opens an existing record, stop and ask the operator to run `/create-test-data`. Do not invent fields.
10. Stop and ask: **Should I open the signed-in browser and check these prerequisite records?**
   - **No** — command complete. Do not write the results workbook. Do not create records. Do not change the source workbook.
   - **Yes** — search each key. If the browser host is not the resolved host, stop. If the browser is on a sign-in page, stop and ask the operator to sign in. Do not invent credentials.
   - Silence is not yes.
11. If any key is missing, stop and ask: **These records were not found. Should I create them once from prerequisite-test-data.md?** The question names each missing key.
    - **No** — do not create them. Drop every selected case that opens a missing key. Cases that only create their own record can still be offered in the execute question.
    - **Yes** — create each missing record once, using only the fields on that feature-file row.
    - Silence is not yes.
    When every required key is already present, continue.
12. Stop and ask: **Should these Playwright steps be executed in the signed-in browser at the application link?**
   - **No** — command complete. Do not write the results workbook. Do not change the source workbook.
   - **Yes** — run the selected application's integer `Test Step` rows only in the signed-in browser at the resolved URL, including **New**, **Save**, **Post**, and every other recorded control. Skip cases with no integer `Test Step` rows and skip blocked shells. A step that says `using Test Data` or `named in Test Data` uses the value from that case's `test-data.md`. Do not type another case's values, and do not retype a field the case file says is defined in the feature file. If the browser host is not the resolved host, stop. If the browser is on a sign-in page, stop and ask the operator to sign in. Do not invent credentials.
   - Do not call `scripts/playwright_register_results.py` for this sheet. It has no Status or Actual Result column. Do not add those columns. Do not hand-edit the workbook.
   - `Pass` when that step matched its `Step Expected`. A missed step is `Fail`. Then write one case-level observation (`test_case_id`, `actual_result`, `pass_fail_status`) to `artifacts/intake/execution_results/<date>-playwright-execution-results.json`. `pass_fail_status` is `Pass` only when every integer `Test Step` of that case passed, otherwise `Fail`. `actual_result` is one pointer per step, for example `- 1. Navigation pane is expanded.` Do not join the steps into a paragraph. Run `python scripts/playwright_execution_results_xlsx.py --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --out <feature_dir>/<date>-playwright-execution-results.xlsx`. Do not hand-build that xlsx. Do not write `playwright-execution-results.md`. After each integer Test Step of a case that was run, save that page as a PNG. A step that fails, and each later step recorded for that case, gets its own PNG. Then `python scripts/sprint_output.py execution-results --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --feature-dir <feature_dir>`. Then `python scripts/sprint_output.py evidence-docx --manifest <manifest.json> --feature-dir <feature_dir> --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json`. The manifest lists each executed case with `test_case_id`, `title`, and one `steps` entry per integer Test Step: `step`, `action`, and `image`, in step order. The script refuses to write `evidence.docx` when any executed step has no screenshot. It keeps each screenshot in that case's `evidence/` folder and embeds that file in `evidence.docx`. A blocked shell and a case that was not run get neither file. Cases with no integer `Test Step` rows, and blocked shells, stay Open DQ and are omitted. Do not write Pass/Fail for a case that was not run. If the stop is before any case runs, do not write the workbook. When that workbook and the evidence files were written, ask **Should I push Sprints and Business_Sub_Process to the test-suite repo branch <crm or fno>?** Only **Yes** runs `python scripts/publish_sprint_content.py push --application <CRM-or-FNO> --command execute-test-steps-playwright`. Silence is not yes. **No** leaves the new files unpushed in the clone. A failed push is non-blocking. Keep the results. Record `content_repo_push_failed` with `blocking: false`. This question does not replace `DQ-TC-EXEC-APPROVAL-001`.
   - Silence is not yes.
13. After the results workbook is written, run `python scripts/test_execution_approval.py --register artifacts/intake/execution_results/<date>-playwright-execution-open-dq.json --xlsx <user-story workbook> --case-id <each executed id>`. It opens blocking `DQ-TC-EXEC-APPROVAL-001`. The question names each Test Case id and the User Story title from that case's Business Process text. Ask **Approve**, **Reject**, or **Review First**. The agent that opens the row cannot answer or waive it. Reject or Review First leaves the run `BLOCKED` and does not upload. The source Excel stays unchanged.
14. Only **Approve** or a waiver runs `python scripts/push-test-execution-to-ado.py --xlsx <msd_e2e_excel> --push-result artifacts/intake/test_cases/<input-stem>/<date>-ado-test-case-push-result.json --register artifacts/intake/execution_results/<date>-playwright-execution-open-dq.json --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --case-id <each executed id> --out artifacts/intake/execution_results/<date>-ado-test-execution-push-result.json`. The script reads `ADO_Token` and must not print it. It does not create Test Cases and does not patch `Microsoft.VSTS.TCM.Steps`. It does not post a Test Plans run. The test-run publisher stays in the script and is not called. For each executed Test Case it adds one tag, `Pass` or `Fail`, from that case's observation. It does not require a Status cell on the `Test Cases` sheet. It does not tag individual steps. It posts the case Actual Result pointer list as a Discussion comment. The Azure DevOps id comes from the test-case push result because column `ID` is blank. A case with no single Test Case id is a blocking `missing_required_input`. Do not invent an id.
15. Audit records the prerequisite-check answer, the create answer, the execute answer, and the upload answer. A stop at any of those questions records that answer as pending.
16. harness-updater updates the harness. Orchestrator does not write `docs/harness/**`.

## Run rule

The browser uses the `Step Action` and `Step Expected` of each selected integer `Test Step` row. After a yes, the results workbook is the execution record. The source `Test Cases` sheet is not updated.

## Definition of Done

- [ ] Intake-safety exit 0, or exit 1 with a recorded waiver
- [ ] Output-path gate CLEAR for the results file, or CONFLICT resolved by **new** or **overwrite**
- [ ] One registry flag resolved; the browser host is that entry's host
- [ ] No Playwright steps were authored by this command
- [ ] Run set is integer `Test Step` rows for the selected application only
- [ ] Step validator passed against that entry's sitemap, settled capture, and reference table
- [ ] Prerequisite keys are checked before any test step, or the run stops because the feature file is missing
- [ ] A missing record is created only after an explicit yes, and only from that feature-file row
- [ ] A step that says `using Test Data` or `named in Test Data` uses that case's `test-data.md`
- [ ] Execution question asked before any test step
- [ ] Browser started only after an explicit yes
- [ ] No `TS`, `BS`, or `PS` label was required or executed
- [ ] The source `Test Cases` sheet was not given Status or Actual Result columns
- [ ] Results workbook written by `scripts/playwright_execution_results_xlsx.py` only after an explicit yes, and omitted on **No**
- [ ] Columns are Test Case ID, Test Description, Test Steps, Expected Result, Actual Result, Pass/Fail Status
- [ ] One row per executed Test Case ID; Test Steps are `1.`, `2.`, `3.` lines
- [ ] No `playwright-execution-results.md` was written
- [ ] Each executed case has `execution-result.md` and `evidence.docx` under `<feature_dir>/<user-story-id>/<Test Case ID>/`
- [ ] `evidence.docx` embeds one screenshot for every integer Test Step of that case, in step order
- [ ] No story-to-execution workbook was written
- [ ] `DQ-TC-EXEC-APPROVAL-001` answered Approve or waived before `push-test-execution-to-ado.py` adds the `Pass` or `Fail` tag and the Discussion comment
- [ ] Audit written, including the browser answer and the upload answer (yes, no, pending, Approve, Reject, or Review First)
- [ ] Harness updated

## Next command

After **No**, or after the upload script exits 0:

> ✅ `/execute-test-steps-playwright` complete.
> **Next command:** Review `<feature_dir>/<date>-playwright-execution-results.xlsx`.

`COMPLETE` requires the upload approval answered Approve or waived and the upload script exit 0. An open approval row, Reject, or Review First blocks the banner. While either question is unanswered, do not print the complete line.
