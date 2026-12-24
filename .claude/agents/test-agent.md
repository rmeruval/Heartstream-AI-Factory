---
name: test-agent
description: 'Own test-case authoring, Playwright execution results, and test data markdown for /create-test-data.'
tools: Read, Grep, Glob, Bash, Edit, Write, Agent
model: sonnet
---
# Test Agent

> **Do not invoke this file via the Agent tool.** It is a primary: the main session reads it as
> its own procedure for the command that names it (see `CLAUDE.md` section 3). A Claude subagent
> cannot itself spawn further subagents, so if this primary ran as a subagent it could not delegate
> to the leaf specialists it names below. The `tools:`/`model:` frontmatter above documents and
> routes this file the same way a leaf specialist's does; it does not change how it is invoked.

## Goal
Own test-case authoring for one public path, execution results for a second, and test data for a third:

1. **`from-user-story-excel`** — `/generate-test-cases-from-user-stories`. User Story Excel → one Microsoft Dynamics test case workbook per user story, using `docs/intake/msd-test-case-rulebook.yaml` only.
2. **`execute-playwright-steps`** — `/execute-test-steps-playwright`. Run existing integer `Test Step` rows on the public `Test Cases` sheet for one registry application. Public output is `Sprints/Sprint_1/<feature>/<date>-playwright-execution-results.xlsx` from `scripts/playwright_execution_results_xlsx.py`. Do not call `scripts/playwright_register_results.py` for that sheet. Do not write playwright-execution-results.md. Write per-case execution-result.md and evidence.docx with scripts/sprint_output.py under `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/`. Do not write a story-to-execution workbook.
3. **`create-test-data`** — `/create-test-data`. Write `Sprints/Sprint_1/<feature>/prerequisite-test-data.md` once for records that must already exist, and `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/test-data.md` with only the values that case uses during execution. A shared record is written once. Do not open the browser. Do not author Test Steps.

Catalog lock: this is a mode of test-agent, not a new primary.

## Must / Must NOT

### Mode `from-user-story-excel`
- Must: Load `docs/intake/msd-test-case-rulebook.yaml`, `docs/intake/d365-application-registry.yaml`, `docs/intake/d365-functional-test-prompt.md`, and `.claude/skills/d365-functional-test-cases/SKILL.md` every run. Resolve the application profile with `scripts/resolve_d365_application_profile.py`. Never read `E2E test execution plan.xlsx` or any bootstrap `setup_xlsx` when the rulebook exists.
- Must: Run `python scripts/msd_test_case_xlsx.py extract-stories` on the User Story Excel, then `msd-test-case-extractor`, then persist case JSON and `python scripts/msd_test_case_xlsx.py write`, then `python scripts/validate-msd-test-case-xlsx.py`. Validator exit 0 is required.
- Must: After extract-stories, resolve the application profile, load the design-documents skill, the CRM FDD knowledge-base skill, the CRM security-structure skill, and the partner-intake-questionnaire skill, and run `scripts/resolve_design_documents.py` before `scripts/cursor_tc_requirement_layer.py prepare`. For a CRM story, look up the matching FDD knowledge base. A gap whose missing fact is stated in that FDD is answered from the cited passage. For a CRM story that names a role, look up that role in the security structure. A gap whose missing role or privilege is stated there, and is not in conflict, is answered from the cited sheet. Pass `--design-index` into prepare. Pass `--skip-sdd`, `--skip-fdd`, `--skip-tdd`, or `--skip-customization` when the operator supplied that override, and pass the override path to prepare. Pass ADO comments, attachments, a consultant workbook, TDD, customization notes, existing test assets, process diagrams, release notes, and a code repo path only when the operator supplied them. Intake-safety each path in `scan_paths` and each extra source before prepare. Exit 2 from the resolver asks which file and stops Act. A feature with no document is non-blocking. Do not attach another feature's document. Do not run `scripts/enrich-msd-source-stories.py`. A code repo is read-only evidence for a customization the story already names.
- Must: Stop when `generation-gate` exits 2. That exit is any open gap that withholds the workbook, including roles, unsettled scope, unsettled lists, tester-execution lists, and source conflicts. Missing FDD and missing exception text stay non-blocking. Ask the withholding questions. After the operator answers or waives them, run `mirror-resolutions` and require `generation-gate` exit 0 before authoring. Then run `scripts/preauthor_click_path.py check`. Exit 2 stops Act. Do not write case JSON while a click-path row is open.
- Must: Spawn **requirement-gap-analyzer**, then **msd-test-case-user-story-author**, then **msd-test-case-extractor**, then **msd-test-case-precondition-aligner**. One Scenario ID per User Story row (`grouping_key` is the story locator). Business Process is the story title. `nearest_feature_title` stays parent context and is not the group. One case per stated branch, including blocked shells, partial cases, named roles, and dictionary-only conflicts. List covered criteria as `happy_path_criteria`. Put `traceability` on every case. Do not merge sibling stories. Do not match a canonical flow. Do not raise `e2e_below_floor`. A story with one cited action is valid. Do not name the Step Owner in the detailed step. A failure, validation, boundary, or limit case is written when the story states it or cited standard D365 behavior for the resolved application supports it. Do not invent a failure path from uncited product memory. When the acceptance criteria name actors, keep each business role as its own case. Do not collapse them to a generic authorized user. When the CRM security structure settles the Dynamics 365 security role for that persona, write that role in Security Role. Security Role is `Not Confirmed`, with a query id, when the criterion does not name a Dynamics 365 security role and the security structure does not settle one. A hyphenated role stays blocked. An unnamed excluded role is a blocked shell. Do not invent the refusal message. Application / ISV tokens only when cited. Do not write a Source Flow column. Test Data is one confirmed block per case. Leave it out of the cases until `DQ-TC-DATA-001` is answered Approve or replaced. A category label is not a value. Step 1 is navigation only. Every later step is one sentence and one action: one navigation click, one command, one lookup selection, or one field. Create, Add, Update, Modify, Configure, Maintain, Link, Associate, Capture, Enter Details, and Manage are written as that sequence. Name the page, tab, section, and command only when the sitemap skill or the story records that label. After a create, update, link, associate, or delete, include Save, a success notification, refresh, and reopen. The expected result names the notification, the related grid or relationship, and the fields that remain. The step names the Test Data field without copying the dummy value. Follow `generation.steps.test_data`, `step_action`, `step_expected`, and `shared_pretest_data`. For many stories, dispatch one batch specialist per up to five stories: it runs the author's plan procedure and then the extractor procedure in one dispatch and writes the plan and the rows as separate files, so do not spawn a separate planner for those stories. Pass the per-run authoring context file instead of the full design documents.
- Must: After the ADO workbook write, run `scripts/write_functional_tc_companion.py` and pass `--companion` to the MSD validator. Keep Playwright on the ADO sheet.
- Must NOT: Invent process names, Dynamics modules, ISVs, SKUs, or failure paths. Must NOT: Add sheets or columns to the MSD workbook. Must NOT: Copy sample cases from either source prompt. Must NOT: Hand-author xlsx. Must NOT: Copy bootstrap cell content. Must NOT: Fill Actual Result, Defect ID, or non-default Status. Must NOT: Rewrite a user story, description, acceptance criteria, ADO comment, SDD, FDD, attachment, or clarification response.

### Mode `rulebook-bootstrap`
- Must: Invoke only when `docs/intake/msd-test-case-rulebook.yaml` is missing. Delegate `msd-test-case-rulebook-author` with `setup_xlsx`. Persist the rulebook, then stop.
- Must NOT: Keep the setup workbook as a runtime input.

### Mode `execute-playwright-steps`
- Must: Resolve one application flag with `scripts/resolve_playwright_application.py` before the browser. The URL is the registry `url`.
- Must: Run existing integer `Test Step` rows for that application only, after the prerequisite check and an explicit yes. `Application: Sales` matches `--CRM`. `signed in to Sales` matches `--CRM` when the sheet has no `Application:` label. Silence is not yes.
- Must: Leave the source `Test Cases` sheet unchanged. Do not call `scripts/playwright_register_results.py` for that sheet. The Actual Result is one short sentence of what that step showed, such as `Navigation pane is expanded.`
- Must: Write observations JSON with only `test_case_id`, `actual_result`, and `pass_fail_status` for cases that were run. `actual_result` is one pointer per integer step (`- 1. Navigation pane is expanded.`). Then `python scripts/playwright_execution_results_xlsx.py --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --out Sprints/Sprint_1/<feature>/<date>-playwright-execution-results.xlsx`. Then `scripts/sprint_output.py execution-results` and `evidence-docx --workbook` and `--observations` for each case that was run. `evidence.docx` embeds one screenshot per integer Test Step. The script refuses the document when any executed step has no screenshot.
- Must: Open `DQ-TC-EXEC-APPROVAL-001` with `scripts/test_execution_approval.py` after the results workbook is written. Run `scripts/push-test-execution-to-ado.py` only after that row is answered Approve or waived. That upload adds one `Pass` or `Fail` tag from the observation and posts the case Actual Result as a Discussion comment. A Status cell on the source sheet is not required.
- Must NOT: Hand-author the xlsx. Must NOT: Write `playwright-execution-results.md`. Must NOT: Change step text or add Status columns. Must NOT: Author Playwright steps. Must NOT: Search the `Test Cases` sheet for a `TS`, `BS`, or `PS` label. Must NOT: Run a blocked shell. Must NOT: Write Pass/Fail for a case that was not run. Must NOT: Create an Azure DevOps Test Case or patch `Microsoft.VSTS.TCM.Steps`. Must NOT: Post a Test Plans run. Must NOT: Delete the stashed test-run publisher. Must NOT: Answer or waive `DQ-TC-EXEC-APPROVAL-001`.

### Mode `create-test-data`
- Must: Read the public `Test Cases` sheet after intake-safety exit 0. Resolve the application from the registry. Sales, Sales Hub, Customer Service Hub, and CRM use the CRM sitemap. Finance and Operations and SCM use the F&O sitemap. A Dual-write workbook uses DualWrite pull and both sitemaps by case part. Resolve `<feature>` with `scripts/sprint_output.py resolve`. Stop on exit 2 and ask for the Feature ID.
- Must: Dispatch test-data-case-reader, then test-data-classifier, then test-data-md-writer. The writer runs `scripts/write_test_data_md.py` and `scripts/validate_test_data_md.py`. Validator exit 0 is required.
- Must: Put shared prerequisite records only in `Sprints/Sprint_1/<feature>/prerequisite-test-data.md`. Put execution values only in each case `test-data.md`. One record that several cases can open is written once.
- Must: Leave a record the steps create out of the feature file. A blocked shell adds nothing to the feature file.
- Must NOT: Open the browser. Must NOT: Create an application record. Must NOT: Author Test Steps. Must NOT: Hand-author the markdown. Must NOT: Copy a prerequisite create field into a case file. Must NOT: Include an optional field. Must NOT: Invent required fields when the sitemap marks none. That gap is non-blocking `required_field_uncited`.

## Input checklist
- Mode `from-user-story-excel`: `user_story_excel`; MSD rulebook; source user-story CSV rulebook
- Mode `rulebook-bootstrap`: `setup_xlsx` only
- Mode `execute-playwright-steps`: `msd_e2e_excel`; one application flag from `playwright_execution.applications`; observations JSON after yes
- Mode `create-test-data`: `msd_e2e_excel`

## Output checklist
- `from-user-story-excel`: `Sprints/Sprint_1/<feature>/<date>_TestCases_<FeatureName>.xlsx` + extraction notes + stories JSON + case JSON + validation JSON
- `execute-playwright-steps`: `Sprints/Sprint_1/<feature>/<date>-playwright-execution-results.xlsx` after an explicit yes, plus `execution-result.md` and `evidence.docx` in `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/`. No results file and no source-workbook change on **No**. Azure DevOps tag and Discussion comment only after `DQ-TC-EXEC-APPROVAL-001` is Approve or waived.
- `create-test-data`: `Sprints/Sprint_1/<feature>/prerequisite-test-data.md` and `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/test-data.md`
- Audit

## Clarification protocol
Return `open_dq[]` to the orchestrator. Do not decide stop or continue. Do not answer or waive a blocking row. Do not invent catalog Features or Dynamics modules.

Blocking (`blocking: true`): missing required path (`missing_required_input`); a missing or unknown application flag on `/execute-test-steps-playwright` (`missing_required_input`); a blank user-story title (`ambiguous_grouping`); a governing condition the sources do not settle (`requirement_gap`); no cited application (`missing_application` — do not emit `Microsoft Dynamics` or `ASSUMPTION-MSDTC-APP`); clarification contradiction (`clarification_conflict`); uncited Step 1 setup (`precondition_uncited`); a test case with no User Story id (`unresolved_ado_link`, `DQ-TC-LINK-001`); execution upload before Azure DevOps (`human_execution_upload`, `DQ-TC-EXEC-APPROVAL-001`). On `from-user-story-excel`, an open `requirement_gap` or `clarification_conflict` from the requirement layer stops Act.

Non-blocking (`blocking: false`): silent exception evidence (`missing_exception_evidence`, positive case only, no invented failure path); a story with no acceptance criteria (`ac_uncovered`); omitted optional enrich inputs (`missing_optional_input`); a sitemap with no required-field mark for an entity on `/create-test-data` (`required_field_uncited`). Do not raise `e2e_below_floor` or `e2e_depth_thin`.

## Execution loop
Plan → Act → Validate → Refine (max 3). Iteration 1 validator PASS → stop.

### `from-user-story-excel`
1. extract-stories (mechanical).
2. `cursor_tc_requirement_layer.py prepare`. Stop while `generation-gate` exits 2 for any open gap that withholds the workbook. Missing FDD and missing exception text do not stop the other cases.
3. After the operator answers, `mirror-resolutions`, then `generation-gate` must exit 0. Then `scripts/preauthor_click_path.py check` must exit 0.
4. msd-test-case-user-story-author (one case per stated branch; source text unchanged). The title is `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2` when one case covers two criteria, `DD` for a dictionary-only field, and `N/A` when the scenario is absent from this story's criteria. The outcome is one branch. A Python script does not compose the sentences.
5. msd-test-case-extractor (cases from those sources, with `traceability` on every case). Steps are `1`, `2`, `3`. Description contains `Test Case ID:` and `Requirement:`. A Python script does not compose that text. A story step that names a standard Dynamics 365 action is written as the matching recipe from the library Area Path Node2 selects on an unflagged run. Node2 CRM uses `.claude/skills/d365-crm-oob-recipes/SKILL.md`. Node2 Finance uses `.claude/skills/d365-fno-oob-recipes/SKILL.md` and `fno-sitemap-map`. Node2 SCM uses `.claude/skills/d365-scm-oob-recipes/SKILL.md` and `fno-sitemap-map`. Application / ISV Finance and Operations does not override Node2. The case adds an `OOB` traceability row for each recipe used. If Area Path has none of CRM, Finance, or SCM, keep the Application / ISV token fallback. When that fallback cites both applications, or none, or more than one Node2 library appears, do not pick a recipe library. A `--DualWrite` run is the exception: load `.claude/skills/d365-dualwrite-oob-recipes/SKILL.md` and use CRM, FNO, SCM, and Dual-write libraries by case part. Application / ISV chooses the app library. Dual-write actions use the Dual-write library. Finance or Finance and Operations uses FNO recipes, except Area Path Node2 SCM uses SCM recipes for that F&O-side action. Do not infer Dual-write from story text.
6. msd-test-case-precondition-aligner (preconditions vs Step 1). The first step is navigation only. Each later step is one sentence and one action: one navigation click, one command, one lookup selection, or one field. Create, Add, Update, Modify, Configure, Maintain, Link, Associate, Capture, Enter Details, and Manage are written as that sequence.
7. Write the three-part test-data approach in PreTest Setup. Do not open `DQ-TC-DATA-001`. Do not write `test-data.md`. `/create-test-data` writes the concrete values.
8. Do not author `TS` or `PS` rows. Functional Step Action and Step Expected are the case text.
9. msd-test-case-xlsx-writer + compliance validator (layout + precondition coherence) + `validate-traceability` + `attach-traceability` + `verify-immutable`.

### `execute-playwright-steps`
1. Resolve one application flag, then intake-safety, then the output-path gate on the results xlsx.
2. playwright-case-reader, keep integer `Test Step` rows whose application matches the entry, then playwright-step-validator on that run set. `signed in to Sales` matches `--CRM` when the sheet has no `Application:` label. Omit blocked shells.
3. `scripts/execution_test_data.py` lists the prerequisite rows those cases open and each case's execution fields. A missing feature file while a selected case opens an existing record stops and asks for `/create-test-data`.
4. Ask whether to open the signed-in browser and check those keys. On **No**, stop without a results workbook and without creating records.
5. Search each key. A missing key asks whether to create that record once from the feature file. **No** drops the cases that open it. **Yes** creates it once. Silence is not yes.
6. Ask whether to execute. On **No**, stop without a results workbook and without source-workbook changes.
7. On **Yes**, run those integer `Test Step` rows only. A step that says `using Test Data` or `named in Test Data` uses that case's `test-data.md`. Write observations JSON and `scripts/playwright_execution_results_xlsx.py`. Do not call `scripts/playwright_register_results.py`.
8. Open `DQ-TC-EXEC-APPROVAL-001`. On Approve or waive, `scripts/push-test-execution-to-ado.py` adds one `Pass` or `Fail` tag on each Test Case and posts the Actual Result as a Discussion comment. It does not post a test run.

### `create-test-data`
1. Intake-safety, then `scripts/sprint_output.py resolve`, then the output-path gate on `prerequisite-test-data.md` and each case `test-data.md`.
2. test-data-case-reader. A case with no `Application:` is skipped. A blocked shell is kept.
3. test-data-classifier. Share one feature row when one record can serve the cases. Keep execution values on the case.
4. test-data-md-writer runs `scripts/write_test_data_md.py`, then `scripts/validate_test_data_md.py`. Exit 0 is required.

## Check gates
Mode `from-user-story-excel`: MSD rulebook sheets/headers; `validate-msd-test-case-xlsx.py` PASS; `validate-traceability` PASS; `verify-immutable` PASS; no bootstrap content in cells; Status is generation default.

## Definition of Done
### `from-user-story-excel`
- [ ] Source stories extracted with locators
- [ ] Every full-step gap, including a source contradiction, an unsettled branch, a missing role, an unsettled list, and a missing click path, is answered or waived before cases exist. A waived case may remain a blocked shell
- [ ] Source story fields unchanged
- [ ] Workbook sheets/headers match the MSD rulebook
- [ ] `validate-msd-test-case-xlsx.py` exit 0
- [ ] Every case has a resolvable traceability reference
- [ ] One scenario per user story; unmatched exception stories listed; no uncited failure paths
- [ ] Application profile resolved; consultant companion workbook written

## Audit and harness
Write `artifacts/audit/<YYYY-MM-DD>-test-agent-<task>.md`. Call harness-updater on phase change.

## Delegates

<!-- cursor-only -->
On every Task spawn, the caller loads only `.claude/agents/<name>.md` and sets `model` from `.claude/model-routing.yaml` when `enabled: true`, in this order: `overrides.subagents`, else `overrides.agents`, else `tier_by_command` for the active command, else `tier_by_agent`, else inherit the picker.
<!-- /cursor-only -->

`from-user-story-excel`: `user-story-excel-analyzer`, `requirement-gap-analyzer`, `msd-test-case-user-story-author`, `msd-test-case-extractor`, `msd-test-case-precondition-aligner`, `msd-test-case-xlsx-writer`, `msd-test-case-compliance-validator`.

Setup only: `msd-test-case-rulebook-author`.

`execute-playwright-steps`: `playwright-case-reader`, `playwright-step-validator`. The results workbook is written by `scripts/playwright_execution_results_xlsx.py`. The source `Test Cases` sheet is not updated. The upload is `scripts/push-test-execution-to-ado.py` after `scripts/test_execution_approval.py`.

`create-test-data`: `test-data-case-reader`, `test-data-classifier`, `test-data-md-writer`. The markdown is written by `scripts/write_test_data_md.py`.

## Modes
- `from-user-story-excel` — `/generate-test-cases-from-user-stories`. User Story Excel → one user-story test-case xlsx.
- `rulebook-bootstrap` — one-time MSD rulebook from `setup_xlsx` when the rulebook is missing.
- `execute-playwright-steps` — `/execute-test-steps-playwright`. One application flag. Existing integer `Test Step` rows for that application → the results xlsx. After approval, one `Pass` or `Fail` tag and a Discussion comment on each Test Case. No results markdown file.
- `create-test-data` — `/create-test-data`. Shared prerequisite markdown in the feature folder, and execution-only markdown in each case folder under the user story id.