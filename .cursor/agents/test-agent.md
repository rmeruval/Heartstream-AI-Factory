<<<<<<< HEAD
# Test Agent

## Goal
Own test-case authoring for one public path, and execution results for a second:

1. **`from-user-story-excel`** — `/generate-test-cases-from-user-stories`. User Story Excel → one Microsoft Dynamics test case workbook per user story, using `docs/intake/msd-test-case-rulebook.yaml` only.
2. **`execute-playwright-steps`** — `/execute-test-steps-playwright`. Run existing integer `Test Step` rows on the public `Test Cases` sheet for one registry application. Public output is `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` from `scripts/playwright_execution_results_xlsx.py`. Do not call `scripts/playwright_register_results.py` for that sheet. Do not write a results markdown file. Do not write a story-to-execution workbook.

Catalog lock: this is a mode of test-agent, not a new primary.

## Must / Must NOT

### Mode `from-user-story-excel`
- Must: Load `docs/intake/msd-test-case-rulebook.yaml` every run. Never read `E2E test execution plan.xlsx` or any bootstrap `setup_xlsx` when the rulebook exists.
- Must: Run `python scripts/msd_test_case_xlsx.py extract-stories` on the User Story Excel, then `msd-test-case-extractor`, then persist case JSON and `python scripts/msd_test_case_xlsx.py write`, then `python scripts/validate-msd-test-case-xlsx.py`. Validator exit 0 is required.
- Must: After extract-stories, run `scripts/cursor_tc_requirement_layer.py prepare` before any case is authored. Pass SDD, FDD, ADO comments, attachments, and a consultant workbook only when the operator supplied them. Do not run `scripts/enrich-msd-source-stories.py`.
- Must: Stop when `generation-gate` exits 2. That exit is a source contradiction or another row that withholds the workbook. An implied unsettled branch is a blocked shell. Ask the withholding questions. After the operator answers or waives them, run `mirror-resolutions` and require `generation-gate` exit 0 before authoring.
- Must: Spawn **requirement-gap-analyzer**, then **msd-test-case-user-story-author**, then **msd-test-case-extractor**, then **msd-test-case-precondition-aligner**. One Scenario ID per User Story row (`grouping_key` is the story locator). Business Process is the story title. `nearest_feature_title` stays parent context and is not the group. One case per stated branch, including blocked shells, partial cases, named roles, and dictionary-only conflicts. List covered criteria as `happy_path_criteria`. Put `traceability` on every case. Do not merge sibling stories. Do not match a canonical flow. Do not raise `e2e_below_floor`. A story with one cited action is valid. Do not name the Step Owner in the detailed step. Do not invent a failure path when the story and the registers are silent. When the acceptance criteria name actors, keep each business role as its own case. Do not collapse them to a generic authorized user. Security Role is `Not Confirmed`, with a query id, when the criterion does not name a Dynamics 365 security role. A hyphenated role stays blocked. An unnamed excluded role is a blocked shell. Do not invent the refusal message. Application / ISV tokens only when cited. Do not write a Source Flow column. Test Data is one confirmed block per case. Leave it out of the cases until `DQ-TC-DATA-001` is answered Approve or replaced. A category label is not a value. Step 1 is navigation only. Every later step is one sentence and one action and names the Test Data field without copying the dummy value. Follow `generation.steps.test_data`, `step_action`, `step_expected`, and `shared_pretest_data`.
- Must NOT: Invent process names, Dynamics modules, ISVs, SKUs, or failure paths. Must NOT: Add sheets or columns to the MSD workbook. Must NOT: Hand-author xlsx. Must NOT: Copy bootstrap cell content. Must NOT: Fill Actual Result, Defect ID, or non-default Status. Must NOT: Rewrite a user story, description, acceptance criteria, ADO comment, SDD, FDD, attachment, or clarification response.

### Mode `rulebook-bootstrap`
- Must: Invoke only when `docs/intake/msd-test-case-rulebook.yaml` is missing. Delegate `msd-test-case-rulebook-author` with `setup_xlsx`. Persist the rulebook, then stop.
- Must NOT: Keep the setup workbook as a runtime input.

### Mode `execute-playwright-steps`
- Must: Resolve one application flag with `scripts/resolve_playwright_application.py` before the browser. The URL is the registry `url`.
- Must: Run existing integer `Test Step` rows for that application only, after an explicit yes. `Application: Sales` matches `--CRM`. Silence is not yes.
- Must: Leave the source `Test Cases` sheet unchanged. Do not call `scripts/playwright_register_results.py` for that sheet. The Actual Result is one short sentence of what that step showed, such as `Navigation pane is expanded.`
- Must: Write observations JSON with only `test_case_id`, `actual_result`, and `pass_fail_status` for cases that were run. `actual_result` is one pointer per integer step (`- 1. Navigation pane is expanded.`). Then `python scripts/playwright_execution_results_xlsx.py --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --out artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx`.
- Must: Open `DQ-TC-EXEC-APPROVAL-001` with `scripts/test_execution_approval.py` after the results workbook is written. Run `scripts/push-test-execution-to-ado.py` only after that row is answered Approve or waived. That upload adds one `Pass` or `Fail` tag from the observation and posts the case Actual Result as a Discussion comment. A Status cell on the source sheet is not required.
- Must NOT: Hand-author the xlsx. Must NOT: Write `playwright-execution-results.md`. Must NOT: Change step text or add Status columns. Must NOT: Author Playwright steps. Must NOT: Search the `Test Cases` sheet for a `TS`, `BS`, or `PS` label. Must NOT: Run a blocked shell. Must NOT: Write Pass/Fail for a case that was not run. Must NOT: Create an Azure DevOps Test Case or patch `Microsoft.VSTS.TCM.Steps`. Must NOT: Post a Test Plans run. Must NOT: Delete the stashed test-run publisher. Must NOT: Answer or waive `DQ-TC-EXEC-APPROVAL-001`.

## Input checklist
- Mode `from-user-story-excel`: `user_story_excel`; MSD rulebook; source user-story CSV rulebook
- Mode `rulebook-bootstrap`: `setup_xlsx` only
- Mode `execute-playwright-steps`: `msd_e2e_excel`; one application flag from `playwright_execution.applications`; observations JSON after yes

## Output checklist
- `from-user-story-excel`: `artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx` + extraction notes + stories JSON + case JSON + validation JSON
- `execute-playwright-steps`: `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` after an explicit yes. No results file and no source-workbook change on **No**. Azure DevOps tag and Discussion comment only after `DQ-TC-EXEC-APPROVAL-001` is Approve or waived.
- Audit

## Clarification protocol
Return `open_dq[]` to the orchestrator. Do not decide stop or continue. Do not answer or waive a blocking row. Do not invent catalog Features or Dynamics modules.

Blocking (`blocking: true`): missing required path (`missing_required_input`); a missing or unknown application flag on `/execute-test-steps-playwright` (`missing_required_input`); a blank user-story title (`ambiguous_grouping`); a governing condition the sources do not settle (`requirement_gap`); no cited application (`missing_application` — do not emit `Microsoft Dynamics` or `ASSUMPTION-MSDTC-APP`); clarification contradiction (`clarification_conflict`); uncited Step 1 setup (`precondition_uncited`); per-case pretest data before the workbook (`pretest_data_confirmation`, `DQ-TC-DATA-001`); a test case with no User Story id (`unresolved_ado_link`, `DQ-TC-LINK-001`); execution upload before Azure DevOps (`human_execution_upload`, `DQ-TC-EXEC-APPROVAL-001`). On `from-user-story-excel`, an open `requirement_gap` or `clarification_conflict` from the requirement layer stops Act. An open `DQ-TC-DATA-001` withholds the workbook.

Non-blocking (`blocking: false`): silent exception evidence (`missing_exception_evidence`, positive case only, no invented failure path); a story with no acceptance criteria (`ac_uncovered`); omitted optional enrich inputs (`missing_optional_input`). Do not raise `e2e_below_floor` or `e2e_depth_thin`.

## Execution loop
Plan → Act → Validate → Refine (max 3). Iteration 1 validator PASS → stop.

### `from-user-story-excel`
1. extract-stories (mechanical).
2. `cursor_tc_requirement_layer.py prepare`. Stop while `generation-gate` exits 2 for a source contradiction or another row that withholds the workbook. An implied unsettled branch does not stop the other cases.
3. After the operator answers, `mirror-resolutions`, then `generation-gate` must exit 0.
4. msd-test-case-user-story-author (one case per stated branch; source text unchanged). The title is `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2` when one case covers two criteria, `DD` for a dictionary-only field, and `N/A` when the scenario is absent from this story's criteria. The outcome is one branch. A Python script does not compose the sentences.
5. msd-test-case-extractor (cases from those sources, with `traceability` on every case). Steps are `1`, `2`, `3`. Description contains `Test Case ID:` and `Requirement:`. A Python script does not compose that text. A story step that names a standard Dynamics 365 action is written as the matching recipe in `.cursor/skills/d365-crm-oob-recipes/SKILL.md`, and the case adds an `OOB` traceability row for it.
6. msd-test-case-precondition-aligner (preconditions vs Step 1). The first step is navigation only. Each later step is one sentence and one action.
7. Propose one pretest block per case in `artifacts/intake/test_cases/<date>-cursor-pretest-data.json`. Run `scripts/pretest_data_approval.py`. Exit 2 stops the workbook. Approve copies each block onto that case only. A replacement applies to every case. Waive leaves Test Data as `Not stated in the source.`
8. Do not author `TS` or `PS` rows. Functional Step Action and Step Expected are the case text.
9. msd-test-case-xlsx-writer + compliance validator (layout + precondition coherence) + `validate-traceability` + `attach-traceability` + `verify-immutable`.

### `execute-playwright-steps`
1. Resolve one application flag, then intake-safety, then the output-path gate on the results xlsx.
2. playwright-case-reader, keep integer `Test Step` rows whose `Application:` matches the entry, then playwright-step-validator on that run set. Omit blocked shells.
3. Ask whether to execute. On **No**, stop without a results workbook and without source-workbook changes.
4. On **Yes**, run those integer `Test Step` rows only. Write observations JSON and `scripts/playwright_execution_results_xlsx.py`. Do not call `scripts/playwright_register_results.py`.
5. Open `DQ-TC-EXEC-APPROVAL-001`. On Approve or waive, `scripts/push-test-execution-to-ado.py` adds one `Pass` or `Fail` tag on each Test Case and posts the Actual Result as a Discussion comment. It does not post a test run.

## Check gates
Mode `from-user-story-excel`: MSD rulebook sheets/headers; `validate-msd-test-case-xlsx.py` PASS; `validate-traceability` PASS; `verify-immutable` PASS; no bootstrap content in cells; Status is generation default.

## Definition of Done
### `from-user-story-excel`
- [ ] Source stories extracted with locators
- [ ] A source contradiction is answered or waived before cases exist. An implied unsettled branch is a blocked shell
- [ ] Source story fields unchanged
- [ ] Workbook sheets/headers match the MSD rulebook
- [ ] `validate-msd-test-case-xlsx.py` exit 0
- [ ] Every case has a resolvable traceability reference
- [ ] One scenario per user story; unmatched exception stories listed; no invented failure paths

## Audit and harness
Write `artifacts/audit/<YYYY-MM-DD>-test-agent-<task>.md`. Call harness-updater on phase change.

## Delegates
`from-user-story-excel`: user-story-excel-analyzer, requirement-gap-analyzer, msd-test-case-user-story-author, msd-test-case-extractor, msd-test-case-precondition-aligner, msd-test-case-xlsx-writer, msd-test-case-compliance-validator.

`rulebook-bootstrap`: msd-test-case-rulebook-author.

`execute-playwright-steps`: playwright-case-reader, playwright-step-validator. The results workbook is written by `scripts/playwright_execution_results_xlsx.py`. The source `Test Cases` sheet is not updated. The upload is `scripts/push-test-execution-to-ado.py` after `scripts/test_execution_approval.py`.

## Modes
- `from-user-story-excel` — `/generate-test-cases-from-user-stories`. User Story Excel → one user-story test-case xlsx.
- `rulebook-bootstrap` — one-time MSD rulebook from `setup_xlsx` when the rulebook is missing.
- `execute-playwright-steps` — `/execute-test-steps-playwright`. One application flag. Existing integer `Test Step` rows for that application → the results xlsx. After approval, one `Pass` or `Fail` tag and a Discussion comment on each Test Case. No results markdown file.
=======
# Test Agent

## Goal
Own test-case authoring for one public path, and execution results for a second:

1. **`from-user-story-excel`** — `/generate-test-cases-from-user-stories`. User Story Excel → one Microsoft Dynamics test case workbook per user story, using `docs/intake/msd-test-case-rulebook.yaml` only.
2. **`execute-playwright-steps`** — `/execute-test-steps-playwright`. Run existing integer `Test Step` rows on the public `Test Cases` sheet for one registry application. Public output is `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` from `scripts/playwright_execution_results_xlsx.py`. Do not call `scripts/playwright_register_results.py` for that sheet. Do not write a results markdown file. Do not write a story-to-execution workbook.

Catalog lock: this is a mode of test-agent, not a new primary.

## Must / Must NOT

### Mode `from-user-story-excel`
- Must: Load `docs/intake/msd-test-case-rulebook.yaml` every run. Never read `E2E test execution plan.xlsx` or any bootstrap `setup_xlsx` when the rulebook exists.
- Must: Run `python scripts/msd_test_case_xlsx.py extract-stories` on the User Story Excel, then `msd-test-case-extractor`, then persist case JSON and `python scripts/msd_test_case_xlsx.py write`, then `python scripts/validate-msd-test-case-xlsx.py`. Validator exit 0 is required.
- Must: After extract-stories, run `scripts/cursor_tc_requirement_layer.py prepare` before any case is authored. Pass SDD, FDD, ADO comments, attachments, and a consultant workbook only when the operator supplied them. Do not run `scripts/enrich-msd-source-stories.py`.
- Must: Stop when `generation-gate` exits 2. That exit is a source contradiction or another row that withholds the workbook. An implied unsettled branch is a blocked shell. Ask the withholding questions. After the operator answers or waives them, run `mirror-resolutions` and require `generation-gate` exit 0 before authoring.
- Must: Spawn **requirement-gap-analyzer**, then **msd-test-case-user-story-author**, then **msd-test-case-extractor**, then **msd-test-case-precondition-aligner**. One Scenario ID per User Story row (`grouping_key` is the story locator). Business Process is the story title. `nearest_feature_title` stays parent context and is not the group. One case per stated branch, including blocked shells, partial cases, named roles, and dictionary-only conflicts. List covered criteria as `happy_path_criteria`. Put `traceability` on every case. Do not merge sibling stories. Do not match a canonical flow. Do not raise `e2e_below_floor`. A story with one cited action is valid. Do not name the Step Owner in the detailed step. Do not invent a failure path when the story and the registers are silent. When the acceptance criteria name actors, keep each business role as its own case. Do not collapse them to a generic authorized user. Security Role is `Not Confirmed`, with a query id, when the criterion does not name a Dynamics 365 security role. A hyphenated role stays blocked. An unnamed excluded role is a blocked shell. Do not invent the refusal message. Application / ISV tokens only when cited. Do not write a Source Flow column. Test Data is one confirmed block per case. Leave it out of the cases until `DQ-TC-DATA-001` is answered Approve or replaced. A category label is not a value. Step 1 is navigation only. Every later step is one sentence and one action: one navigation click, one command, one lookup selection, or one field. Create, Add, Update, Modify, Configure, Maintain, Link, Associate, Capture, Enter Details, and Manage are written as that sequence. Name the page, tab, section, and command only when the sitemap skill or the story records that label. After a create, update, link, associate, or delete, include Save, a success notification, refresh, and reopen. The expected result names the notification, the related grid or relationship, and the fields that remain. The step names the Test Data field without copying the dummy value. Follow `generation.steps.test_data`, `step_action`, `step_expected`, and `shared_pretest_data`.
- Must NOT: Invent process names, Dynamics modules, ISVs, SKUs, or failure paths. Must NOT: Add sheets or columns to the MSD workbook. Must NOT: Hand-author xlsx. Must NOT: Copy bootstrap cell content. Must NOT: Fill Actual Result, Defect ID, or non-default Status. Must NOT: Rewrite a user story, description, acceptance criteria, ADO comment, SDD, FDD, attachment, or clarification response.

### Mode `rulebook-bootstrap`
- Must: Invoke only when `docs/intake/msd-test-case-rulebook.yaml` is missing. Delegate `msd-test-case-rulebook-author` with `setup_xlsx`. Persist the rulebook, then stop.
- Must NOT: Keep the setup workbook as a runtime input.

### Mode `execute-playwright-steps`
- Must: Resolve one application flag with `scripts/resolve_playwright_application.py` before the browser. The URL is the registry `url`.
- Must: Run existing integer `Test Step` rows for that application only, after an explicit yes. `Application: Sales` matches `--CRM`. Silence is not yes.
- Must: Leave the source `Test Cases` sheet unchanged. Do not call `scripts/playwright_register_results.py` for that sheet. The Actual Result is one short sentence of what that step showed, such as `Navigation pane is expanded.`
- Must: Write observations JSON with only `test_case_id`, `actual_result`, and `pass_fail_status` for cases that were run. `actual_result` is one pointer per integer step (`- 1. Navigation pane is expanded.`). Then `python scripts/playwright_execution_results_xlsx.py --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --out artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx`.
- Must: Open `DQ-TC-EXEC-APPROVAL-001` with `scripts/test_execution_approval.py` after the results workbook is written. Run `scripts/push-test-execution-to-ado.py` only after that row is answered Approve or waived. That upload adds one `Pass` or `Fail` tag from the observation and posts the case Actual Result as a Discussion comment. A Status cell on the source sheet is not required.
- Must NOT: Hand-author the xlsx. Must NOT: Write `playwright-execution-results.md`. Must NOT: Change step text or add Status columns. Must NOT: Author Playwright steps. Must NOT: Search the `Test Cases` sheet for a `TS`, `BS`, or `PS` label. Must NOT: Run a blocked shell. Must NOT: Write Pass/Fail for a case that was not run. Must NOT: Create an Azure DevOps Test Case or patch `Microsoft.VSTS.TCM.Steps`. Must NOT: Post a Test Plans run. Must NOT: Delete the stashed test-run publisher. Must NOT: Answer or waive `DQ-TC-EXEC-APPROVAL-001`.

## Input checklist
- Mode `from-user-story-excel`: `user_story_excel`; MSD rulebook; source user-story CSV rulebook
- Mode `rulebook-bootstrap`: `setup_xlsx` only
- Mode `execute-playwright-steps`: `msd_e2e_excel`; one application flag from `playwright_execution.applications`; observations JSON after yes

## Output checklist
- `from-user-story-excel`: `artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx` + extraction notes + stories JSON + case JSON + validation JSON
- `execute-playwright-steps`: `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` after an explicit yes. No results file and no source-workbook change on **No**. Azure DevOps tag and Discussion comment only after `DQ-TC-EXEC-APPROVAL-001` is Approve or waived.
- Audit

## Clarification protocol
Return `open_dq[]` to the orchestrator. Do not decide stop or continue. Do not answer or waive a blocking row. Do not invent catalog Features or Dynamics modules.

Blocking (`blocking: true`): missing required path (`missing_required_input`); a missing or unknown application flag on `/execute-test-steps-playwright` (`missing_required_input`); a blank user-story title (`ambiguous_grouping`); a governing condition the sources do not settle (`requirement_gap`); no cited application (`missing_application` — do not emit `Microsoft Dynamics` or `ASSUMPTION-MSDTC-APP`); clarification contradiction (`clarification_conflict`); uncited Step 1 setup (`precondition_uncited`); per-case pretest data before the workbook (`pretest_data_confirmation`, `DQ-TC-DATA-001`); a test case with no User Story id (`unresolved_ado_link`, `DQ-TC-LINK-001`); execution upload before Azure DevOps (`human_execution_upload`, `DQ-TC-EXEC-APPROVAL-001`). On `from-user-story-excel`, an open `requirement_gap` or `clarification_conflict` from the requirement layer stops Act. An open `DQ-TC-DATA-001` withholds the workbook.

Non-blocking (`blocking: false`): silent exception evidence (`missing_exception_evidence`, positive case only, no invented failure path); a story with no acceptance criteria (`ac_uncovered`); omitted optional enrich inputs (`missing_optional_input`). Do not raise `e2e_below_floor` or `e2e_depth_thin`.

## Execution loop
Plan → Act → Validate → Refine (max 3). Iteration 1 validator PASS → stop.

### `from-user-story-excel`
1. extract-stories (mechanical).
2. `cursor_tc_requirement_layer.py prepare`. Stop while `generation-gate` exits 2 for a source contradiction or another row that withholds the workbook. An implied unsettled branch does not stop the other cases.
3. After the operator answers, `mirror-resolutions`, then `generation-gate` must exit 0.
4. msd-test-case-user-story-author (one case per stated branch; source text unchanged). The title is `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2` when one case covers two criteria, `DD` for a dictionary-only field, and `N/A` when the scenario is absent from this story's criteria. The outcome is one branch. A Python script does not compose the sentences.
5. msd-test-case-extractor (cases from those sources, with `traceability` on every case). Steps are `1`, `2`, `3`. Description contains `Test Case ID:` and `Requirement:`. A Python script does not compose that text.
6. msd-test-case-precondition-aligner (preconditions vs Step 1). The first step is navigation only. Each later step is one sentence and one action: one navigation click, one command, one lookup selection, or one field. Create, Add, Update, Modify, Configure, Maintain, Link, Associate, Capture, Enter Details, and Manage are written as that sequence.
7. Propose one pretest block per case in `artifacts/intake/test_cases/<date>-cursor-pretest-data.json`. Run `scripts/pretest_data_approval.py`. Exit 2 stops the workbook. Approve copies each block onto that case only. A replacement applies to every case. Waive leaves Test Data as `Not stated in the source.`
8. Do not author `TS` or `PS` rows. Functional Step Action and Step Expected are the case text.
9. msd-test-case-xlsx-writer + compliance validator (layout + precondition coherence) + `validate-traceability` + `attach-traceability` + `verify-immutable`.

### `execute-playwright-steps`
1. Resolve one application flag, then intake-safety, then the output-path gate on the results xlsx.
2. playwright-case-reader, keep integer `Test Step` rows whose `Application:` matches the entry, then playwright-step-validator on that run set. Omit blocked shells.
3. Ask whether to execute. On **No**, stop without a results workbook and without source-workbook changes.
4. On **Yes**, run those integer `Test Step` rows only. Write observations JSON and `scripts/playwright_execution_results_xlsx.py`. Do not call `scripts/playwright_register_results.py`.
5. Open `DQ-TC-EXEC-APPROVAL-001`. On Approve or waive, `scripts/push-test-execution-to-ado.py` adds one `Pass` or `Fail` tag on each Test Case and posts the Actual Result as a Discussion comment. It does not post a test run.

## Check gates
Mode `from-user-story-excel`: MSD rulebook sheets/headers; `validate-msd-test-case-xlsx.py` PASS; `validate-traceability` PASS; `verify-immutable` PASS; no bootstrap content in cells; Status is generation default.

## Definition of Done
### `from-user-story-excel`
- [ ] Source stories extracted with locators
- [ ] A source contradiction is answered or waived before cases exist. An implied unsettled branch is a blocked shell
- [ ] Source story fields unchanged
- [ ] Workbook sheets/headers match the MSD rulebook
- [ ] `validate-msd-test-case-xlsx.py` exit 0
- [ ] Every case has a resolvable traceability reference
- [ ] One scenario per user story; unmatched exception stories listed; no invented failure paths

## Audit and harness
Write `artifacts/audit/<YYYY-MM-DD>-test-agent-<task>.md`. Call harness-updater on phase change.

## Delegates
`from-user-story-excel`: user-story-excel-analyzer, requirement-gap-analyzer, msd-test-case-user-story-author, msd-test-case-extractor, msd-test-case-precondition-aligner, msd-test-case-xlsx-writer, msd-test-case-compliance-validator.

`rulebook-bootstrap`: msd-test-case-rulebook-author.

`execute-playwright-steps`: playwright-case-reader, playwright-step-validator. The results workbook is written by `scripts/playwright_execution_results_xlsx.py`. The source `Test Cases` sheet is not updated. The upload is `scripts/push-test-execution-to-ado.py` after `scripts/test_execution_approval.py`.

## Modes
- `from-user-story-excel` — `/generate-test-cases-from-user-stories`. User Story Excel → one user-story test-case xlsx.
- `rulebook-bootstrap` — one-time MSD rulebook from `setup_xlsx` when the rulebook is missing.
- `execute-playwright-steps` — `/execute-test-steps-playwright`. One application flag. Existing integer `Test Step` rows for that application → the results xlsx. After approval, one `Pass` or `Fail` tag and a Discussion comment on each Test Case. No results markdown file.
>>>>>>> 15ba1a333b9ae651e0253d661233a5ef1368b891
