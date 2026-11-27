---
name: test-agent
description: 'Own test-case authoring for two public paths, and execution results for a third:'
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
Own test-case authoring for two public paths, and execution results for a third:

1. **`from-transcript`** — `/expand-test-coverage`. Transcript requirements matched to catalog Features; public output is one CSV using `docs/intake/user-story-csv-rulebook.yaml`.
2. **`from-user-story-excel`** — `/generate-test-cases-from-user-stories`. User Story Excel → one Microsoft Dynamics test case workbook per user story, using `docs/intake/msd-test-case-rulebook.yaml` only.
3. **`execute-playwright-steps`** — `/execute-test-steps-playwright`. Run existing `PS` rows for one registry application. Public output is `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` from `scripts/playwright_execution_results_xlsx.py`. After a yes, `scripts/playwright_register_results.py` writes Status on the `BS` and `PS` rows of cases that were run, and Actual Result on `PS` rows only. Do not write a results markdown file. Do not write a story-to-execution workbook.

Catalog lock: this is a mode of test-agent, not a new primary.

## Must / Must NOT

### Mode `from-transcript`
- Must: Read the transcript and list requirements with a locator before any case is written.
- Must: Match each requirement to `artifacts/work-items/feature.json`. Keep a Feature only when the score meets `work_item_mapping.strong_threshold`, beats the next Feature by `winner_margin`, and `parent.workItemId` exists in `artifacts/work-items/epic.json`.
- Must: Write test cases only for those matched Features. Steps and expected results come from the transcript locator or that Feature's title and `description.plainText`.
- Must: Write Epic rows, then Feature rows, then Test Case rows. Epic and Feature `ID`, title (Title 1 / Title 2), Description, and Area Path are copied from JSON. Test Case title in Title 3; Test Case `ID` stays blank.
- Must: Put traceability in the Test Case Description using the user-story rulebook `test_case.description_format`. Expected results go in Acceptance Criteria as ASCII `- ` bullets.
- Must: Persist `artifacts/intake/test_cases/<date>-test-case-rows.json`, then run `python scripts/ado_user_story_csv.py write` and `python scripts/validate-user-story-csv.py`. Validator exit 0 is required.
- Must NOT: Invent Epic or Feature titles or IDs. Must NOT: Add or remove CSV columns. Must NOT: Write a test case for an unmatched requirement. Must NOT: Hand-author CSV text.

### Mode `from-user-story-excel`
- Must: Load `docs/intake/msd-test-case-rulebook.yaml` every run. Never read `E2E test execution plan.xlsx` or any bootstrap `setup_xlsx` when the rulebook exists.
- Must: Run `python scripts/msd_test_case_xlsx.py extract-stories` on the User Story Excel, then `msd-test-case-extractor`, then persist case JSON and `python scripts/msd_test_case_xlsx.py write`, then `python scripts/validate-msd-test-case-xlsx.py`. Validator exit 0 is required.
- Must: After extract-stories, optionally run `scripts/enrich-msd-source-stories.py` when operator supplies consultant excel, clarification files, workshop KB, or transcript ref (intake-safety on untrusted paths first).
- Must: Spawn **msd-test-case-user-story-author** then **msd-test-case-extractor** then **msd-test-case-precondition-aligner**. One Scenario ID per User Story row (`grouping_key` is the story locator). Business Process is the story title. `nearest_feature_title` stays parent context and is not the group. One positive case covers that story's happy-path acceptance criteria and lists them as `happy_path_criteria`. One exception case per constraint stated on that story. Do not merge sibling stories. Do not match a canonical flow. Do not raise `e2e_below_floor`. A story with one cited action is valid. Do not name the Step Owner in the detailed step. Do not invent a failure path when the story is silent. Application / ISV tokens only when cited. Do not write a Source Flow column. Test Data lists only fields the form cannot save or continue without, plus records that case states must already exist. Steps name those Test Data fields and do not copy tester values. Follow `generation.steps.test_data`, `step_action`, and `step_expected`.
- Must NOT: Invent process names, Dynamics modules, ISVs, SKUs, or failure paths. Must NOT: Add sheets or columns. Must NOT: Hand-author xlsx. Must NOT: Copy bootstrap cell content. Must NOT: Fill Actual Result, Defect ID, or non-default Status.

### Mode `rulebook-bootstrap`
- Must: Invoke only when `docs/intake/msd-test-case-rulebook.yaml` is missing. Delegate `msd-test-case-rulebook-author` with `setup_xlsx`. Persist the rulebook, then stop.
- Must NOT: Keep the setup workbook as a runtime input.

### Mode `execute-playwright-steps`
- Must: Resolve one application flag with `scripts/resolve_playwright_application.py` before the browser. The URL is the registry `url`.
- Must: Run existing workbook `PS` rows for that application only, after an explicit yes. Silence is not yes.
- Must: After each executed `PS` step, run `scripts/playwright_register_results.py` so that row receives Status and Actual Result. The Actual Result is one short sentence of what that step showed, such as `Navigation pane is expanded.` `--close-case` sets Status on the `BS` rows of that case and does not write their Actual Result.
- Must: Write observations JSON with only `test_case_id`, `actual_result`, and `pass_fail_status` for cases that were run. `actual_result` is one pointer per `PS` step (`- PS01. Navigation pane is expanded.`). Then `python scripts/playwright_execution_results_xlsx.py --workbook <msd_e2e_excel> --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json --out artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx`.
- Must: Open `DQ-TC-EXEC-APPROVAL-001` with `scripts/test_execution_approval.py` after the register save. Run `scripts/push-test-execution-to-ado.py` only after that row is answered Approve or waived. That upload adds one `Pass` or `Fail` tag on the Test Case and posts the case Actual Result as a Discussion comment.
- Must NOT: Hand-author the xlsx. Must NOT: Write `playwright-execution-results.md`. Must NOT: Change Defect ID, Comments, or step text. Must NOT: Author Playwright steps. Must NOT: Run `BS` rows. Must NOT: Write Pass/Fail for a case that was not run. Must NOT: Create an Azure DevOps Test Case or patch `Microsoft.VSTS.TCM.Steps`. Must NOT: Post a Test Plans run. Must NOT: Delete the stashed test-run publisher. Must NOT: Answer or waive `DQ-TC-EXEC-APPROVAL-001`.

## Input checklist
- Mode `from-transcript`: `transcript_path`; `epic.json` / `feature.json`; user-story CSV rulebook; mapping thresholds
- Mode `from-user-story-excel`: `user_story_excel`; MSD rulebook; source user-story CSV rulebook
- Mode `rulebook-bootstrap`: `setup_xlsx` only
- Mode `execute-playwright-steps`: `msd_e2e_excel`; one application flag from `playwright_execution.applications`; observations JSON after yes

## Output checklist
- `from-transcript`: `artifacts/intake/test_cases/<date>-test-cases.csv` + rows JSON + validation JSON
- `from-user-story-excel`: `artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx` + extraction notes + stories JSON + case JSON + validation JSON
- `execute-playwright-steps`: `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` after an explicit yes, plus Status and Actual Result on the source register for cases that were run. No results file and no register change on **No**. Azure DevOps tag and Discussion comment only after `DQ-TC-EXEC-APPROVAL-001` is Approve or waived.
- Audit

## Clarification protocol
Return `open_dq[]` to the orchestrator. Do not decide stop or continue. Do not answer or waive a blocking row. Do not invent catalog Features or Dynamics modules.

Blocking (`blocking: true`): missing required path (`missing_required_input`); a missing or unknown application flag on `/execute-test-steps-playwright` (`missing_required_input`); weak or tied Feature match on `/expand-test-coverage` (`ambiguous_parent_feature`); a blank user-story title (`ambiguous_grouping`); no cited application (`missing_application` — do not emit `Microsoft Dynamics` or `ASSUMPTION-MSDTC-APP`); clarification contradiction (`clarification_conflict`); uncited Step 1 setup (`precondition_uncited`); a test case with no User Story id (`unresolved_ado_link`, `DQ-TC-LINK-001`); execution upload before Azure DevOps (`human_execution_upload`, `DQ-TC-EXEC-APPROVAL-001`).

Non-blocking (`blocking: false`): silent exception evidence (`missing_exception_evidence`, positive case only, no invented failure path); a story with no acceptance criteria (`ac_uncovered`); omitted optional enrich inputs (`missing_optional_input`). Do not raise `e2e_below_floor` or `e2e_depth_thin`.

## Execution loop
Plan → Act → Validate → Refine (max 3). Iteration 1 validator PASS → stop.

### `from-transcript`
1. Requirements from the transcript with locators.
2. Match to feature.json / epic.json.
3. test-case-generator writes row JSON, CSV, validator.

### `from-user-story-excel`
1. extract-stories (mechanical).
2. optional enrich-msd-source-stories (consultant / clarifications / KB / transcript ref).
3. msd-test-case-user-story-author (acceptance-criteria plan per story).
4. msd-test-case-extractor (cases + steps from cited AC and supplements).
5. msd-test-case-precondition-aligner (preconditions vs Step 1).
6. playwright-step-expander. Read `Application / ISV` and load the sitemap skill whose `playwright_execution.applications` tokens match. This expander is the only author of `PS` sentences. Before a confirm step for the matched application, follow `.claude/skills/ps-step-improviser/SKILL.md`. Append one `PS` action per sitemap step. After Expand all, a Fixed assets leaf is `Click <item> under <section>.` The section is the location and is not a click. The list itself stays `Open Fixed assets.` Do not write `Open <section>, then <item>.` Do not write `Read the page caption Fixed assets Standard view.` Do not author `PS` rows from a Python sequence script. Set `playwright_gap` when a full sequence cannot be written.
7. msd-test-case-xlsx-writer + compliance validator (layout + precondition coherence).

### `execute-playwright-steps`
1. Resolve one application flag, then intake-safety, then the output-path gate on the results xlsx.
2. playwright-case-reader, keep `PS` rows whose Application / ISV matches the entry, then playwright-step-validator on that run set.
3. Ask whether to execute. On **No**, stop without a results workbook and without register changes.
4. On **Yes**, run those `PS` rows only. After each `PS` step, `scripts/playwright_register_results.py`. Then `--close-case`, observations JSON, and `scripts/playwright_execution_results_xlsx.py`.
5. Open `DQ-TC-EXEC-APPROVAL-001`. On Approve or waive, `scripts/push-test-execution-to-ado.py` adds one `Pass` or `Fail` tag on each Test Case and posts the Actual Result as a Discussion comment. It does not post a test run.

## Check gates
Mode `from-transcript`: user-story rulebook `column_order`; `validate-user-story-csv.py` PASS; every Test Case cites transcript locator + Epic/Feature IDs in the file.

Mode `from-user-story-excel`: MSD rulebook sheets/headers; `validate-msd-test-case-xlsx.py` PASS; no bootstrap content in cells; Status is generation default.

## Definition of Done
### `from-transcript`
- [ ] Requirements extracted from the transcript with locators
- [ ] Match uses epic.json and feature.json only
- [ ] Cases exist only for matched Features
- [ ] CSV headers match the user-story rulebook
- [ ] `validate-user-story-csv.py` exit 0
- [ ] Unmatched requirements listed in the audit with no case row

### `from-user-story-excel`
- [ ] Source stories extracted with locators
- [ ] Workbook sheets/headers match the MSD rulebook
- [ ] `validate-msd-test-case-xlsx.py` exit 0
- [ ] One scenario per user story; unmatched exception stories listed; no invented failure paths

## Audit and harness
Write `artifacts/audit/<YYYY-MM-DD>-test-agent-<task>.md`. Call harness-updater on phase change.

## Delegates
`from-transcript`: test-case-generator.

`from-user-story-excel`: user-story-excel-analyzer, msd-test-case-user-story-author, msd-test-case-extractor, msd-test-case-precondition-aligner, playwright-step-expander, msd-test-case-xlsx-writer, msd-test-case-compliance-validator.

`rulebook-bootstrap`: msd-test-case-rulebook-author.

`execute-playwright-steps`: playwright-case-reader, playwright-step-validator. The register is updated by `scripts/playwright_register_results.py`. The results workbook is written by `scripts/playwright_execution_results_xlsx.py`. The upload is `scripts/push-test-execution-to-ado.py` after `scripts/test_execution_approval.py`.

## Modes
- `from-transcript` — `/expand-test-coverage`. Requirements, catalog match, rulebook CSV.
- `from-user-story-excel` — `/generate-test-cases-from-user-stories`. User Story Excel → one user-story test-case xlsx.
- `rulebook-bootstrap` — one-time MSD rulebook from `setup_xlsx` when the rulebook is missing.
- `execute-playwright-steps` — `/execute-test-steps-playwright`. One application flag. Existing `PS` rows for that application → register Status and Actual Result, then the results xlsx. After approval, one `Pass` or `Fail` tag and a Discussion comment on each Test Case. No results markdown file.