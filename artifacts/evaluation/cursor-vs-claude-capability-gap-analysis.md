# Executive Summary

Cursor can produce one Microsoft Dynamics test case per user story, prove that every happy-path acceptance criterion is covered, write Finance and Operations confirm steps from a settled page capture, and withhold the Azure DevOps upload until that case is tied to one User Story. Claude still plans an end-to-end scenario across a Feature group, walks a canonical process flow, refuses Finance and Operations confirm steps, and requires both a Feature id and every User Story id in the group before upload.

The same split shows up on user stories. Cursor asks a blocking GxP question for each story whose use is still unnamed, and it withholds the working CSV, the INVEST scorecard, the mapping, and the Excel until the operator answers Yes, No, or waive. Claude classifies what it can, records an unclassified story as a non-blocking question, and continues to the workbook.

Shared Python under `scripts/` and the live rulebook `docs/intake/msd-test-case-rulebook.yaml` already implement the Cursor model (`acceptance_criteria_coverage`, no end-to-end step floor, `scripts/gxp_impact_gate.py`). Claude’s prompts still describe the older model. A Claude run against the current scripts would fight the validator.

**Baseline.** The working tree `.claude` directory currently holds `settings.local.json` and a bytecode cache. The behavior below is the last recoverable factory: Claude Code file history, the 6 November 2026 project zip, and the 17 files Cursor local history captured on 13 November 2026 when those files were removed. Current `.cursor` is the live tree. Restoring that factory is the first migration step. The gaps below remain after a restore.

**Keep when porting.** Claude’s main-session execution mode (primaries are procedures, specialists are Agent-tool calls), `secret-guard` / `scope-guard` / `provenance-guard`, the Open Question display, and the Open Question Resolution Log are Claude controls Cursor does not duplicate. Port Cursor behavior into those files. Do not replace them with a raw copy of `.cursor`.

# Capability Differences

| Area | Cursor | Claude (last recoverable factory) |
|---|---|---|
| Test-case unit | One scenario per user story | One scenario per Feature title, else Area Path |
| Case planner | `msd-test-case-user-story-author` | `msd-test-case-business-process-author` |
| Step source | That story’s acceptance criteria | In-memory canonical flow plus a minimum `BS` count |
| Coverage gate | A cited happy-path criterion with no `BS` step fails | A positive case under the `BS` floor fails |
| Playwright confirm | `ps-step-improviser` plus sitemap, settled capture, and module references | Finance and Operations confirm step is a recorded gap |
| ADO link | One User Story id required. Parent Feature id is linked when it resolves | Feature id and every User Story id in the group required |
| Public workbook | `artifacts/intake/test_cases/<date>-msd-user-story-test-cases.xlsx` | `artifacts/intake/<date>-msd-e2e-test-cases.xlsx` |
| GxP unnamed use | Blocking `gxp_impact_decision` before the CSV | Non-blocking `DQ-US-GXP-*`; workbook may proceed |
| Feature catalog | Slide 2 feature BPM file. Orchestrator matches the command | Command uses the feature BPM file. Orchestrator text still treats `SOW.json` as the catalog stop |
| Artifact folders | `user_stories/`, `test_cases/`, `execution_results/` | Flat `artifacts/intake/` |

Of 162 `.cursor` files, 149 have a Claude counterpart after the usual mapping (`subagents/` → `agents/`, `.mdc` → `.md`). Thirteen have no counterpart. Sixteen Claude files are platform-specific and should stay (hook guards, Claude GxP shape checker, rule skills that stand in for three `.mdc` files).

# New Cursor Features

## One scenario per user story

The command, skill, test agent, config key `business_process_author`, and specialist `msd-test-case-user-story-author` plan one positive case from that story’s happy-path acceptance criteria. `grouping_key` is the story locator. The Business Process column is the story title. `nearest_feature_title` stays parent context and is not the group. Sibling stories are not merged. A story with one cited action is valid.

This exists so a test case can be reviewed, linked, and executed against the story that justified it. A Feature-level scenario hides which acceptance criterion failed and attaches sibling stories to one Azure DevOps Test Case.

If Claude keeps Feature grouping, reviewers cannot trace a failure to one story, and the upload links every story in the group.

## Acceptance-criteria coverage

`happy_path_criteria` is copied onto the positive case. Each criterion must appear as a `BS` step or that step’s expected result. `PS` rows do not cover a criterion. A story with no acceptance criteria returns non-blocking `ac_uncovered`. The agent does not invent criteria. The validator fails a cited criterion that has no step. `e2e_below_floor`, `e2e_depth_thin`, and `DQ-MSDTC-E2E-DEPTH` are not raised.

This exists because the live rulebook section `generation.acceptance_criteria_coverage` is the contract the workbook must meet. Padding steps to look like an end-to-end process invents behavior the story did not state.

If absent, Claude either invents steps to clear a floor or ships a case that never touches a stated criterion. Both fail the current validator or the provenance rule.

## PS confirm steps from settled capture

`.cursor/skills/ps-step-improviser/SKILL.md` runs before `playwright-step-expander` writes a confirm step. It uses, in order, the application’s settled page capture, the sitemap skill, the reference table, and the case cell. It does not start a browser and does not write the workbook. Config points Finance and Operations at `fixed-assets-reference.md`, `general-ledger-reference.md`, and `accounts-payable-reference.md`, and at `artifacts/intake/.pipeline/fno-tour-pages/` when that directory exists. CRM uses `crm-tour-pages/` when present. The old “unclicked” New/Delete/Post/Transfer/Lend list is gone. A control that none of those sources record is `<Control> was left unexplored.`

This exists so a confirm step names a control that was actually observed, instead of a generic caption.

Claude’s command, skill, test agent, and `playwright-step-expander` say the confirm-step skill is not supplied and write `Confirm step rules not available for Finance and Operations.` General-ledger and accounts-payable reference files are absent. Finance and Operations cases stop before the check that the page opened on the right record.

## Story-level Azure DevOps link

After validation, `scripts/test_case_approval.py` opens blocking `DQ-TC-LINK-001` only when a case has no User Story id. A missing parent Feature id does not open that row and does not block the upload. When the User Story map is complete, or the link row is waived, `DQ-TC-APPROVAL-001` asks Approve, Reject, or Review First. The push creates one Test Case per `TC##-P##` / `TC##-N##` and relates it with `Microsoft.VSTS.Common.TestedBy-Reverse` to that one User Story id, plus the parent Feature id when `nearest_feature_title` resolves to one id. Sibling stories are not attached.

This exists so Tested By matches the story that owns the scenario. Requiring a Feature id blocks upload of a valid story-level case whose parent title did not resolve. Attaching every story in a Feature group marks stories the case never tested.

## Blocking GxP question before the workbook

After Fit-Gap and the GxP classifier, and after User Story Type, `scripts/gxp_impact_gate.py` opens one blocking `gxp_impact_decision` row (`DQ-GXP-###`) per story whose GxP Impact is still blank. The classifier writes `Pending question:` and does not write `Need Clarification`. The gate question shows the title, the description, the missing fact, and asks Yes or No. It is not a Clarification question and it does not undo stories already written. It stops the working CSV, the INVEST scorecard, mapping, and the public Excel. Yes or No stores that value and why. Waive stores `Need Clarification` and why the cited text does not name the use. The agent cannot record the answer. Rules 00, 09, 10, and 11, the orchestrator, the user-story command, the GxP skill, and the plan-as-input protocol all say this.

This exists so a regulated-use flag is not published as blank or guessed. The client still confirms the final classification. The gate only stops the package until a human chooses.

Claude’s classifier leaves the cell blank with `Unclassified because`, does not open a blocking DQ, and `scripts/register_gxp_questions.py` writes non-blocking `DQ-US-GXP-*` rows. `.claude/scripts/claude_gxp_validation.py` accepts `Yes`, `No`, or `Requires Validation/Clarification` and fails a blank. Those two Claude mechanisms disagree with each other, and both disagree with the shared layout module, which accepts a blank plus a pending reason. A Claude package can leave the regulated-use decision unresolved and still reach approval.

## Split artifact directories

Config and commands write user-story outputs under `artifacts/intake/user_stories/`, test-case outputs under `artifacts/intake/test_cases/`, and Playwright execution outputs under `artifacts/intake/execution_results/`. The feature BPM extract stays in `artifacts/intake/.pipeline/`.

This exists so a later command can find the prior command’s push result without colliding on a flat date-stamped name. Claude still writes the flat `artifacts/intake/<date>-*` paths, so a restored Claude run and a Cursor run would not see each other’s workbooks.

# Enhanced Cursor Features

## Test-case generation model

**Cursor.** Phase 3 is `msd-test-case-user-story-author`. Phase 4 authors one positive case and one exception case per constraint on that story. Preconditions align to `BS01` with no end-to-end floor. Distinct-outcome checks stay inside one story. The rows JSON carries `source_locator`, `source_story_title`, and `happy_path_criteria`.

**Claude.** Phase 3 is `msd-test-case-business-process-author`. It loads `generation.business_process_e2e` and `generation.canonical_source_flow`, matches `artifacts/canonical/`, and plans trigger, handoffs, and outcome. Several positive cases are allowed for distinct actors, systems, or outcomes. `min_steps_positive` is a blocking floor (`e2e_below_floor`). The precondition aligner still loads the end-to-end section. The rulebook template still defines `business_process_e2e`. The live rulebook does not.

**Gap.** Claude’s chain is the previous product. The specialist Cursor now calls does not exist under `.claude/agents/`.

**Migration.** Add `msd-test-case-user-story-author` from the Cursor specialist, retarget the command, skill, test agent, config, extractor, aligner, writer, compliance validator, extraction template, and rows template. Stop routing the business-process author. Update `.claude/templates/msd-test-case-rulebook-template.yaml` to `acceptance_criteria_coverage`. Keep Claude frontmatter and the “do not invoke this primary via the Agent tool” banner.

## ADO link and approval question

**Cursor.** The approval question lists each test-case id with its User Story id and, when resolved, its parent Feature id. Push arguments read stories from `artifacts/intake/test_cases/` and the user-story push result from `artifacts/intake/user_stories/`.

**Claude.** The question asks for a Feature id and the User Story ids of the group. A missing Feature id blocks approval. The push links the Feature and every story whose title sits in that `business_process`.

**Gap.** Link policy and path contract.

**Migration.** Replace the link paragraph in the command, skill, test agent, orchestrator decision row, and rule 11. Point both scripts at the split directories.

## Playwright step authoring

**Cursor.** Confirm text comes from the improviser. `<Control> was left unexplored.` means the sitemap, the settled capture, the reference table, and the case cell do not record that control.

**Claude.** The same expander exists and still writes the Fixed assets click grammar (`Click <item> under <section>.`). It then stops and records that confirm-step rules are unavailable.

**Gap.** Navigation grammar is shared. The confirm step and the general-ledger and accounts-payable tables are not.

**Migration.** Add the skill and the two reference files. Point `playwright_execution.applications` at settled-capture directories and reference paths. Remove the “skill is not supplied” sentence from the command, skill, test agent, and expander.

## GxP decision versus unclassified continuation

**Cursor.** Pending is blocking and sits between User Story Type and the CSV. Values on a finished story are `Yes`, `No`, or `Need Clarification`. Reasoning says why. The BLOCKED banner lists the GxP question separately from Clarification.

**Claude.** Pending is non-blocking and uses `Unclassified because` plus `register_gxp_questions.py`. The definition of done allows a blank GxP cell. A separate Claude validator expects `Requires Validation/Clarification` and a `DQ-US-GXP-*` or `DQ-GXP-VAL-*` id. The Open Question display before package approval is stronger than Cursor’s current rule 10, which no longer renders `scripts/open_questions.py audit`.

**Gap.** When the question is asked, whether it blocks the workbook, and which stored value means “a human has not confirmed the use.”

**Migration.** Add the gate call to the command, orchestrator, rules 00, 09, and 11, the GxP skill, the classifier, and the plan-as-input protocol. Keep the Open Question display and the resolution log. Decide one stored waiver value. Cursor’s value is `Need Clarification`. Claude’s shape checker still says `Requires Validation/Clarification`. The shared CSV layout follows Cursor. Retire or narrow `claude_gxp_validation.py` so it does not fail a pending cell that the gate has not asked yet, and so it does not fail `Need Clarification` after a waive.

## Feature catalog wording in the orchestrator

**Cursor.** Orchestrator and command agree: slide 2 with no feature table is blocking `missing_catalog`. The catalog is `artifacts/intake/.pipeline/<date>-feature-bpm.json`. There is no fallback to `SOW.json`, `epic.json`, or `feature.json`. Config `feature_source` is `feature_bpm`.

**Claude.** The 13 November user-story command already says this. The orchestrator decision table still says a missing `SOW.json` is `missing_catalog`. Config still says `feature_source: sow_json`.

**Gap.** The command and the router disagree. A router that still looks for `SOW.json` can block a run the command would accept, or the reverse.

**Migration.** Update the orchestrator decision row and `config.yaml` to the feature BPM file. The command text can stay.

## Output locations

**Cursor.** User stories, test cases, and execution results have separate directories. Manual-effort summaries for the user-story command are under `artifacts/intake/user_stories/`.

**Claude.** Flat `artifacts/intake/<date>-*` names, including the test-case working CSV under `artifacts/intake/.pipeline/`.

**Gap.** Path contract only. The metrics scripts themselves exist on both sides.

**Migration.** Update `config.yaml` paths, then the commands and specialists that embed those paths. Do this in the same change as the test-case model so the validator is pointed at the file the writer just created.

# Generate-Test-Cases-From-User-Stories Deep Dive

Dependency chain on both sides:

`commands/generate-test-cases-from-user-stories.md` → orchestrator → test-agent mode `from-user-story-excel` → skill `msd-test-cases-from-user-stories` → user-story Excel analyzer (`scripts/msd_test_case_xlsx.py extract-stories`) → optional `scripts/enrich-msd-source-stories.py` → case planner → extractor → precondition aligner → `playwright-step-expander` → xlsx writer → `scripts/validate-msd-test-case-xlsx.py` (coherence, distinct outcomes, and, on Cursor, acceptance-criteria coverage) → `scripts/test_case_approval.py` → `scripts/push-test-cases-to-ado.py`.

Rules 07 and 11, the extraction template, the rows JSON template, and `config.yaml` `msd_test_cases` bind the paths and the gates. Intake safety is `scripts/intake-safety-scan.py` before test-agent starts. An existing output path stops for new versus overwrite.

## Workflow Comparison

### Cursor Workflow

1. Orchestrator loads the command, `.cursor/config.yaml`, and the test-agent allowlist.
2. Convert the User Story Excel to a working CSV and run intake safety. Exit 2 stops. Exit 1 stops until redaction or a dated waiver.
3. Run the output-path gate on the `artifacts/intake/test_cases/` files. An existing public workbook stops for new versus overwrite.
4. Extract stories. `grouping_key` is the story locator. `business_process` is the story title. A blank title is blocking `ambiguous_grouping`.
5. Optionally enrich with consultant Excel, clarifications, the workshop knowledge base, and the transcript. Omitted optional inputs are non-blocking.
6. `msd-test-case-user-story-author` writes one plan: happy-path criteria, one positive case, one exception case per constraint on that story. It does not open `artifacts/canonical/`.
7. `msd-test-case-extractor` implements the plan as `BS` rows and copies criteria to `happy_path_criteria`. It sets `source_locator` and `source_story_title`. It does not emit `PS` rows.
8. `msd-test-case-precondition-aligner` aligns Preconditions to `BS01`.
9. `playwright-step-expander` matches `Application / ISV` to `playwright_execution.applications`, loads the CRM or Finance and Operations sitemap, and follows `ps-step-improviser` before a confirm step. A missing application citation is blocking `missing_application`.
10. The writer persists rows JSON and calls `msd_test_case_xlsx.py write` to `artifacts/intake/test_cases/<date>-msd-user-story-test-cases.xlsx`.
11. The compliance validator must exit 0. Acceptance-criteria coverage, precondition coherence, distinct outcomes inside the story, and `BS` then `PS` order are gates. A one-step positive case passes.
12. `test_case_approval.py` opens `DQ-TC-LINK-001` or `DQ-TC-APPROVAL-001` and stops. Silence is not Approve.
13. After Approve or waive, `push-test-cases-to-ado.py` creates Test Cases and the story link, plus the Feature link when it resolves.
14. The orchestrator writes the audit and finishes workflow metrics. `COMPLETE` requires the approval row to be Approve or waived.

### Claude Workflow

1. The main session reads the orchestrator and test-agent as procedures and spawns specialists itself. Hooks come from `.claude/settings.json`.
2. Intake safety is the same script and the same exit behavior.
3. The output-path gate checks flat `artifacts/intake/<date>-msd-*` paths, including `msd-e2e-test-cases.xlsx`.
4. Extract stories. Group by nearest Feature title, otherwise Area Path. A tie or two empty keys is blocking `ambiguous_grouping`. The story title is not the group.
5. Optional enrich is the same idea, written to `artifacts/intake/`.
6. `msd-test-case-business-process-author` matches one canonical flow and plans trigger, handoffs, and outcome. Two flows that tie return an open DQ and do not pick a side.
7. The extractor writes one or more positive cases for distinct actors, systems, or outcomes, and walks the in-memory flow. Steps below `min_steps_positive` are blocking `e2e_below_floor`.
8. The precondition aligner loads both coherence and `business_process_e2e`.
9. `playwright-step-expander` writes sitemap steps. Finance and Operations gets no confirm step. The gap reason is stored on the case.
10. The writer produces `artifacts/intake/<date>-msd-e2e-test-cases.xlsx`.
11. The validator is the same script. The Claude specialist text still says a positive case under the `BS` floor fails, and it does not mention acceptance-criteria coverage.
12. Approval opens `DQ-TC-LINK-001` when any case lacks a Feature id or a User Story id. The question asks for both. Then `DQ-TC-APPROVAL-001`.
13. The push links the Feature and every User Story in that business process.
14. Audit and workflow metrics exist. `COMPLETE` still requires approval. The files they point at are the flat paths.

### Missing Stages

- Story-level planning (`msd-test-case-user-story-author`) in place of Feature-level canonical planning.
- Confirm-step authoring (`ps-step-improviser`) between sitemap match and the `PS` confirm sentence.
- General-ledger and accounts-payable reference lookup during that confirm step.

Intake safety, enrich, extract, align, write, validate, approve, and push still exist. They implement the older grouping and link rules.

### Missing Quality Gates

- Acceptance-criteria coverage: every happy-path criterion is a `BS` step or that step’s expected result.
- Non-blocking `ac_uncovered` when the story has no acceptance criteria, without inventing any.
- Explicit pass for a one-step positive case, and an instruction not to fail a case for having fewer than three `BS` steps.
- Distinct-outcome comparison limited to one story scenario.
- `<Control> was left unexplored.` when confirm sources do not record the control, instead of a blanket Finance and Operations gap.

Claude still treats `e2e_below_floor` as blocking. Cursor forbids that condition on this command.

### Missing Governance

- `DQ-TC-LINK-001` scoped to a missing User Story id. A missing Feature id is not a link failure.
- Push limited to that one story, with the parent Feature added only when the title resolves to one id.
- Prohibition on attaching sibling stories.
- Approval question text that lists the User Story id and the Feature id only when the Feature id resolved.
- Artifact root `artifacts/intake/test_cases/` so the approval register, rows JSON, and push result sit with the workbook.

Human approval itself (`DQ-TC-APPROVAL-001`, Approve / Reject / Review First, agent cannot self-approve) is already in Claude.

### Missing Outputs

- `artifacts/intake/test_cases/<date>-msd-user-story-test-cases.xlsx`
- Rows JSON fields `source_locator`, `source_story_title`, and `happy_path_criteria`
- Extraction notes whose plan table is “acceptance criteria covered” rather than “trigger / handoffs / outcome”
- Working CSV under `artifacts/intake/test_cases/` rather than `artifacts/intake/.pipeline/`
- Playwright confirm sentences for Finance and Operations and CRM when a settled capture or reference table exists

### Missing Metrics

Workflow metrics, the manual-effort summary, and the orchestrator audit are present in both factories. Claude is not missing the metrics pipeline.

What Claude does not record, because it never produces the fields, is acceptance-criteria coverage in the validation JSON, per-story scenario ids, and the story-level Tested By relation in the push result. Execution results still land in `artifacts/intake/` instead of `artifacts/intake/execution_results/`, so a metrics or audit reader pointed at the Cursor paths will not find a Claude run.

# Missing Workflow Stages

Beyond the test-case chain:

- GxP question stage `1d` on `/generate-user-stories-from-transcript`, after User Story Type and before the working CSV (`scripts/gxp_impact_gate.py`).
- Confirm-step stage inside Playwright expansion.
- Story-plan stage inside test-case generation.

Claude already has Fit-Gap, GxP classification, User Story Type, slide 2 feature extraction, mapping, package approval, and the Open Question display. Those stages should stay. The GxP stage must change from “register a non-blocking row and continue” to “ask and withhold the workbook.”

# Missing Validation Gates

- `acceptance_criteria_coverage` in the specialist contract and the rulebook template. The live rulebook already has the section. Claude’s template and specialists still name `business_process_e2e`.
- Story-scoped distinct-outcome failure.
- Removal of the `BS` floor as a failure.
- User-story id completeness before `DQ-TC-APPROVAL-001` can open. Feature id completeness is no longer the gate.
- GxP pending as a gate exit 2 that blocks the CSV and the Excel without blocking story extraction.
- Orchestrator and config agreement that a missing slide 2 table is `missing_catalog`, not a missing `SOW.json`.

# Missing Governance Controls

- Blocking `gxp_impact_decision` with operator-only Yes, No, or waive, and `Need Clarification` only on waive.
- GxP questions excluded from the Clarification list and listed on their own in the BLOCKED banner (rule 10).
- Test-case upload refused unless `DQ-TC-APPROVAL-001` is Approve or waived, already present, but the preceding link rule is weaker because it demands a Feature id and then links sibling stories.
- `alwaysApply` on the governance rules. Cursor rule files set `alwaysApply: true`. The recovered Claude copies of rules 00, 07, 09, 10, 11, and 22 do not. Claude loads rules through its own settings. If that load is path-based rather than always-on, the test-case and GxP gates are easier to skip. Confirm Claude’s rule load when porting, and keep the behavioral sentences either way.
- Split directories as the only legal output locations in config, so a specialist cannot write the old flat path and still look “done.”

Claude’s secret, scope, and provenance hook guards are stronger than Cursor’s `hooks.json` and should not be removed to chase parity.

# Missing Outputs

- `artifacts/intake/test_cases/<date>-msd-user-story-test-cases.xlsx` and its rows, validation, and open-DQ siblings.
- `artifacts/intake/user_stories/<date>-*` for the user-story workbook, INVEST scorecard, knowledge base, business-fact model, and ADO push result. Claude’s 13 November command still embeds the flat paths even though it already uses the feature BPM catalog.
- `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` and the execution open-DQ and push-result files.
- `happy_path_criteria` on each positive case.
- Finance and Operations confirm `PS` rows grounded in the general-ledger and accounts-payable references.
- A validation report whose critical findings include an uncovered acceptance criterion.

# Missing Metrics

No second metrics system is missing. The gap is what a run is able to count:

- Covered versus uncovered happy-path criteria (`ac_uncovered` and validator failures).
- One scenario id per story, so coverage is a story ratio rather than a Feature-group ratio.
- Push-result relations that name one User Story id.
- Workflow-metrics and manual-effort files written beside the split directories the rest of the factory reads.

Cursor’s `hooks.json` starts workflow metrics on prompt, stop, and on the user-story and test-case push scripts. Claude’s `settings.json` already starts the same `workflow-metrics.mjs` on prompt, stop, subagent stop, and shell start/finish. That part is at parity.

# Risk Assessment

## Lower quality outputs

Claude merges sibling stories into one scenario and walks a canonical flow the live rulebook no longer uses. Steps get padded toward an end-to-end floor, or the validator fails the floor. Acceptance criteria on the source story can be skipped because nothing checks `happy_path_criteria`. Finance and Operations cases omit the confirm step, so execution cannot show that the opened page is the right one. General ledger and accounts payable have no reference table, so later modules would have the same hole even after the improviser is added.

## Governance risks

`DQ-TC-LINK-001` in Claude demands a Feature id and then links every story in the group. A Test Case in Azure DevOps can show Tested By links for stories it did not exercise, and a case with a good User Story id can be stuck because the Feature title did not resolve. The orchestrator still describes `SOW.json` as the catalog while the command forbids that fallback, so two runs can stop for different reasons. Flat output paths let a Claude workbook overwrite or miss a Cursor workbook from the same day.

## Compliance risks

An unnamed regulated use does not block Claude’s workbook. The classifier is told not to open a blocking DQ. The Claude-only shape checker then disagrees with the shared CSV validator about whether a blank is legal and which waiver string is legal. A package can reach package approval with GxP Impact blank, or it can fail validation for using the shared pending-reason format. Cursor withholds the Excel until each pending story is Yes, No, or an explicit waive. That difference is the compliance gap.

## User experience

Operators get one test case per Feature instead of one per story, so review comments do not land on the story they approved. The approval question asks for a Feature id they may not have. Finance and Operations runs stop with “confirm step rules not available” even when a page capture exists. GxP questions, when they appear, are mixed into the open-question list as non-blocking items after the workbook exists, rather than a Yes or No stop before the CSV. After a restore, paths will not match the directories Cursor operators already use.

The empty working-tree `.claude` directory is a separate experience failure: the factory cannot be started from disk until the recoverable tree is restored.

# Prioritized Migration Backlog

| Priority | Component | Current Cursor behavior | Current Claude behavior | Recommendation | Complexity |
|---|---|---|---|---|---|
| P0 | `.claude/` tree on disk | Full factory under `.cursor/` | Working tree has `settings.local.json` and a bytecode cache | Restore the recoverable factory first. Then apply the rows below. Do not treat a restore as parity | Low |
| P0 | Test-case planner and command | One story, one scenario, `msd-test-case-user-story-author`, no canonical flow, no step floor | Feature/Area Path group, `msd-test-case-business-process-author`, canonical flow, blocking `e2e_below_floor` | Retarget command, skill, test-agent, extractor, aligner, writer, validator specialist, extraction template, rows template, and config `business_process_author`. Add the user-story author. Stop calling the business-process author | High |
| P0 | Acceptance-criteria gate | `happy_path_criteria` plus validator failure when a cited criterion has no `BS` step. `ac_uncovered` is non-blocking | No such field. Floor check instead. Rulebook template still documents `business_process_e2e` | Point specialists at `generation.acceptance_criteria_coverage`. Update the Claude rulebook template to the live rulebook. Pass `source_locator`, `source_story_title`, and `happy_path_criteria` through the writer | Medium |
| P0 | GxP gate | Blocking `gxp_impact_gate.py` before the CSV. Waive stores `Need Clarification`. Pending does not undo extraction | Blank plus `Unclassified because`, non-blocking `register_gxp_questions.py`, and a shape checker that wants `Requires Validation/Clarification` | Add the gate to the command, orchestrator, rules, skill, and classifier. Keep the Open Question display and resolution log. Make the Claude shape checker accept the shared values, including pending before the gate and `Need Clarification` after waive | High |
| P1 | ADO test-case link | User Story id required. Feature id optional. No sibling links | Feature id and all group story ids required | Update command, skill, test-agent, orchestrator decision row, and rule 11. Approval question lists the story id and the Feature id only when resolved | Medium |
| P1 | Playwright confirm steps | `ps-step-improviser`, settled capture, fixed assets, general ledger, and accounts payable references | Confirm step omitted for Finance and Operations. General-ledger and accounts-payable references absent | Add the skill and the two reference files. Update expander, command, skill, test-agent, and `playwright_execution.applications` | Medium |
| P1 | Artifact directories | `user_stories/`, `test_cases/`, `execution_results/` | Flat `artifacts/intake/<date>-*` | Update config, then every embedded path in the three public commands and their specialists, including output-path gate arguments | Medium |
| P1 | Orchestrator catalog stop | Missing slide 2 table is `missing_catalog`. Config `feature_source: feature_bpm` | Command already uses the feature BPM file. Orchestrator and config still name `SOW.json` | Align the orchestrator decision row and config with the command | Low |
| P2 | Rule 07 and rule 11 test-case sentences | One scenario per story. Acceptance-criteria coverage. Story-level link. Split paths | End-to-end workbook path. Precondition coherence only. Group link | Replace those sentences. Preserve Claude paths (`.claude/rules/...`) and the Open Question paragraph in rule 09 | Low |
| P2 | Rows and extraction templates | Story plan columns and the three new JSON fields | Trigger / handoff / outcome plan | Replace the plan tables and the example JSON. Keep the Open DQ view language | Low |
| P2 | GxP skill and classifier wording | `Pending question:`. Gate writes `Need Clarification` only on waive. No blocking DQ from the classifier itself | `Unclassified because`. Classifier must not open a blocking DQ. Registration script writes non-blocking rows | Update the skill and classifier. Leave registration in place only if it no longer contradicts the gate | Medium |
| P3 | `model-routing.yaml` | Present under `.cursor/` | Absent. Agents carry `model:` in frontmatter | Leave frontmatter as the Claude source of truth unless operators want one routing file | Low |
| P3 | `hooks/README.md` | Documents Cursor hook events | Hook behavior lives in `settings.json` and the `.mjs` files. README is absent | Add a short README that names the Claude events already wired, including the three guards Cursor does not have | Low |
| P3 | `commands/README.md` | Command index | Absent | Add the index after the command texts match | Low |

Rules 13, 17, and 31 are not missing. Cursor stores them as `.mdc` files. Claude stores the same guidance as skills `rule-13-business-analysis-invest`, `rule-17-test-results-logging`, and `rule-31-untrusted-intake`.

# Recommended Claude Remediation Plan

1. Restore `.claude` from the recoverable factory into the working tree. Confirm `settings.json` still wires scaffold, workflow metrics, verify-artifacts, secret-guard, scope-guard, and provenance-guard. Do not drop those guards.
2. Port the test-case model in one change set: user-story author, command, skill, test-agent, extractor, aligner, writer, compliance validator, templates, rulebook template, config key, and rules 07 and 11. Rewrite paths to `.claude/` and keep the Claude execution-mode section at the top of the command.
3. Add `ps-step-improviser` and the general-ledger and accounts-payable references. Point the Finance and Operations registry entry at the settled-capture directory and those references. Delete the sentence that says confirm-step rules are unavailable.
4. Switch link policy to one User Story id, optional parent Feature, no sibling attachment. Update the orchestrator decision row in the same change.
5. Move output paths to `user_stories/`, `test_cases/`, and `execution_results/` in config and in the commands that embed paths. Run the output-path gate against the new paths.
6. Add `gxp_impact_gate.py` to the user-story command and orchestrator. Update the GxP skill so unnamed use stays blank with `Pending question:` and the gate, not the classifier, asks the question. Keep Open Question display before package approval and the resolution log in the audit. Adjust `claude_gxp_validation.py` so it matches the shared CSV values.
7. Set config `feature_source` to `feature_bpm` and fix the orchestrator’s `SOW.json` decision row so it matches the command.
8. Re-read a sample story through the Claude command text only: one scenario, criteria listed, no canonical flow, confirm step present or an explicit unexplored-control reason, link row only when the User Story id is missing, GxP gate before the CSV. Then run `scripts/validate-msd-test-case-xlsx.py` on a fixture that omits one cited criterion and confirm it fails.

# Final Conclusions

Cursor’s test-case factory tests the story the workshop approved. Claude’s test-case factory still tests a Feature-level process against a canonical flow and a step floor the live rulebook has retired. The shared validator will not accept that older contract cleanly, and the Azure DevOps link will attach the wrong parent set.

Cursor’s GxP factory withholds the workbook until a human answers each unnamed use. Claude records that gap as non-blocking and continues, while a second Claude-only checker expects a different waiver string than the shared layout. That is the compliance defect to close first after the test-case model.

Restore the deleted `.claude` tree, then port the story-level case model, the confirm-step skill, the story-level link, the split directories, and the blocking GxP gate. Keep Claude’s execution mode, hook guards, and Open Question log. Those are not leftovers. They are the controls that make the ported behavior enforceable in Claude.
