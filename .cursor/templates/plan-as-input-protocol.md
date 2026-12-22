# Plan-as-input protocol

Slash commands resolve runtime inputs from the command file, the named rulebook, and prior artifacts before classifying remaining gaps.

Register path: `artifacts/intake/user_stories/<YYYY-MM-DD>-open-dq.json`. Schema: `.cursor/templates/open-dq-register.schema.json`. Gate: `scripts/open-dq-gate.py` (exit 2 while any blocking row is `open`). Phase 2 does not wire the gate into validators.

## Installed commands

| Command | Required inputs |
|---------|-----------------|
| `/generate-user-stories-from-transcript` | One readable business source: `transcript_path`, `mom_paths`, `preread_paths`, or an existing workshop knowledge base. `prerequisite_paths` is not a Plan stop and is not a file-selection question. |
| `/generate-test-cases-from-user-stories` | `user_story_excel` |
| `/evaluate-user-stories` | `manual_csv`, `generated_csv`, `transcript_path` |
| `/execute-test-steps-playwright` | `msd_e2e_excel` and one application flag from `playwright_execution.applications` |
| `/create-test-data` | `msd_e2e_excel` |

## Blocking DQ

A blocking DQ is a gap where the public artifact would have to choose a business fact the sources do not settle, or a Required input is absent. The row has `blocking: true` and, until the operator speaks, `status: open`.

The agent that opens the row cannot set `answered` or `waived`. Only an operator message can. A blanket "proceed" does not waive every row. Intake-safety exit 2 cannot be waived by a DQ answer.

Condition ids: `missing_required_input`, `header_bind_mismatch`, `ambiguous_parent_feature`, `ambiguous_grouping`, `missing_application`, `transcript_mom_conflict`, `clarification_conflict`, `missing_catalog`, `e2e_below_floor`, `precondition_uncited`, `missing_required_column`, `output_path_conflict`, `intake_safety`, `evaluation_conflict`, `uncited_term`, `oob_recipe_missing`, `requirement_gap`, `scope_boundary`, `gxp_impact_decision`, `human_package_approval`, `human_ado_push_scope`, `human_execution_upload`, `unresolved_ado_link`. `e2e_below_floor` stays in the enum for older registers. `/generate-test-cases-from-user-stories` does not raise it.

`requirement_gap` is raised by `scripts/cursor_tc_requirement_layer.py` on `/generate-test-cases-from-user-stories` when a source names a definition, condition, validation, permission, approval outcome, integration behavior, or exception and does not state that missing detail. It is also raised when a tester cannot execute a referenced field list, rule, mapping, or decision, or cannot see the result of a stated check, validation, block, or calculation. A story that already states that list, rule, or visible result does not open the question. A capability, activity, or action name alone does not open a gap. A role, access, or permission question is raised only when the cited sentence itself names access, permission, role, or authorization and does not name who is allowed. A generic authorized, permitted, or approved user is a stated actor. It does not open that question. It is recorded for generic authorized-user and unauthorized-user coverage. A question remains when the sentence depends on a role, permission set, security group, or approval authority and does not identify it. The question asks for the missing detail and does not ask when the capability is allowed. Scope is `gap:GAP-###`. An open full-step `requirement_gap` withholds Act: no case JSON and no workbook. That includes roles, unsettled `when ... in scope` branches, example-only agreed lists, tester-execution lists and rules, and missing definition, condition, or validation. Missing FDD (`design_document_missing_fdd` or unmatched functional design) and missing exception text stay non-blocking and are recorded while generation continues. The answer is stored in the clarification register. It is not written into the user story, the description, or the acceptance criteria. A contradiction uses `clarification_conflict` and does not pick a side. A missing recipe or click path is blocking `oob_recipe_missing` from `scripts/preauthor_click_path.py` before case JSON.

## Non-blocking DQ

A non-blocking DQ is a recorded absence. The sources are silent, an optional input was not supplied, or a side step failed after a valid public artifact exists. The row has `blocking: false`. The run states the gap and does not invent the missing fact.

Condition ids: `missing_optional_input`, `mom_silent`, `missing_exception_evidence`, `e2e_depth_thin`, `ac_uncovered`, `ado_push_failed`, `test_data_silent`, `step_owner_silent`, `method_assumption`, `fit_gap_clarification`, `required_field_uncited`.

`required_field_uncited` is written on `/create-test-data` when the sitemap marks no required field for an entity. That record is omitted. Other records are still written. The row does not stop the feature file.

`ac_uncovered` is a story with no acceptance criteria on `/generate-test-cases-from-user-stories`. Do not invent criteria. `e2e_depth_thin` stays in the enum for older registers. This command does not raise it.

`fit_gap_clarification` is written in Act on `/generate-user-stories-from-transcript`, one row per Fit-Gap question whose Clarification Required is Yes. Template: `.cursor/templates/fit-gap-assessment.md`. The row does not stop Act or the workbook. Unknown product support is Gap in that section. It is not a blocking `uncited_term`, and it is not a confirmed capability.

`gxp_impact_decision` is blocking and is opened by `scripts/gxp_impact_gate.py` after the stories exist and after GxP classification, one row per user story whose GxP Impact is still pending. It does not stop or undo story extraction. It does not appear in the Clarification message. It stops the working CSV, the INVEST scorecard, mapping, and the public Excel. The question shows the title, the description, and asks Yes or No. Yes or No writes that value with a reason that says why. Waive writes Need Clarification and why the cited text does not name the use. The agent cannot answer or waive it.

`ASSUMPTION-USEVAL-*` is `method_assumption`. The report stays **Draft — Pending Method Review**. It does not stop the command.

## Stop criteria

Stop the public write when any of these is true:

- A blocking row for this command has `status: open`. On `/generate-user-stories-from-transcript`, an open row whose scope is `prerequisite_paths` does not count as that stop when any readable business source can be read. An open `gxp_impact_decision` row does not stop or undo story extraction, the coverage ledger, or issue rows already written. It stops the working CSV, INVEST scorecard, mapping log, and public workbook. Every other open blocking row stops Act on that command: no user-story rows, issues, working CSV, INVEST scorecard, coverage ledger, mapping log, or public workbook.
- A Required input in the table above is absent (`missing_required_input`). Hard stop: no public artifact and no invented rows.
- For `/generate-user-stories-from-transcript`, that absence is when the transcript, the minutes, the pre-read, and an existing workshop knowledge base are all unreadable, and also when Role or Domain is absent. Scope for the Role or Domain row is `role`, `domain`, or both. The question asks the operator to specify the missing value. It is not a file-selection question. A missing minutes file or pre-read does not become this question when another business source can be read. A missing `prerequisite_paths` is not `missing_required_input` when any readable business source can be read. Do not ask which prerequisite file or which scope file to use. Do not open a prerequisite file-selection row. An existing open row whose scope is `prerequisite_paths` is not asked and does not stop Clarification when any readable business source can be read. Do not set that row to `answered` or `waived` unless the operator message names the id. A Plan pass starts Clarification. Clarification writes every blocking and non-blocking question before Act. Act does not start while any blocking row other than that prerequisite file-selection row is `open`. An open `gxp_impact_decision` row is not a Clarification row. It does not hold Act and it does not rewind stories already written. While a business question is open, the Role or Domain question is asked in that same message, ahead of the business questions, and that row still stops Act. File, path, workbook, and overwrite questions stay out of that message.
- The header row lacks required bind fields (`header_bind_mismatch`). Hard stop.
- Intake-safety exit 2, or exit 1 until redaction or a dated waiver (`intake_safety`).
- A public output path already exists, until the operator chooses **new** or **overwrite** (`output_path_conflict`).

Slice withhold, not a hard stop, for commands other than `/generate-user-stories-from-transcript`: ambiguous parent Feature, ambiguous grouping, missing application, minutes-versus-transcript conflict, clarification conflict, missing catalog, uncited precondition, uncited term, scope boundary, evaluation conflict. Unaffected internal rows may be written. The public workbook is not written. The command is not `COMPLETE`.

On `/generate-user-stories-from-transcript`, those same conditions are not a slice withhold. Clarification writes them before Act. While any of them is `open`, Act does not start. No user-story rows, issues, scorecard, mapping, or workbook are written. The command is not `COMPLETE`.

Ask every open blocking question in one message, after the question quality gate in `.cursor/templates/clarification-priority.md`. Run `scripts/clarification_priority.py` before composing that message. It collects open register rows and business findings already written in notes, classifies each question as business or operational, and turns observations into stakeholder decisions. On `/generate-user-stories-from-transcript`, also run `scripts/business_reconciliation.py` before Act. That script merges the transcript, minutes, pre-read, knowledge base, and prerequisite text into one fact model. A source conflict, missing decision, scope ambiguity, approval gap, or undefined business rule comes back blocking, with the locators of the sources that disagree. The operator message is the script `message`: business questions only while any exist. Overwrite, path, workbook, and file questions are deferred until those business questions are resolved. `scripts/clarification_priority.py` does not write the register, does not change `blocking`, does not add a condition, and does not call `scripts/open-dq-gate.py`. The reconciliation script also does not write the register. The orchestrator appends its blocking rows. On `/generate-user-stories-from-transcript`, omit an open row whose scope is `prerequisite_paths` when any readable business source can be read. That omission does not set the row to `answered` or `waived`. Do not fill a platform name, parent Feature, failure path, column, or catalog id.

## Continue criteria

Continue when every blocking row is `answered` or `waived`, and any remaining gap is non-blocking. Author the public artifact. List the open non-blocking rows in the audit. The audit may be `COMPLETE`.

Continue, and do not invent, for: omitted optional enrich inputs, silent minutes (`mom_support: silent`), no exception evidence (positive case only), thin-but-legal end-to-end depth, a failed Azure DevOps push after the workbook exists, blank test data, and a blank step owner. For `/generate-user-stories-from-transcript`, Clarification records those non-blocking gaps and Act may still author stories. A blocking row must be `answered` or `waived` before that Act. Stories are authored once, from the resolved decisions.

Do not re-ask for a path or a fact the operator already supplied.

## Resolve-before-ask

1. Load the command file, `.cursor/config.yaml`, and the rulebook the command names.
2. Classify each gap. Append one register row. The same `command` + `condition` + `scope` is the same row. Do not invent transcript facts, catalog IDs, or case text.
3. Do not re-ask for a path the operator already supplied.
4. If any blocking row is `open`, stop under the stop criteria above. Intake-safety remains a stop before untrusted text is read. An open output-path row remains a stop for Act. On `/generate-user-stories-from-transcript`, that output-path row does not skip reconciliation, and it is not the primary question while a business clarification is open. An open row whose scope is `prerequisite_paths` does not stop Clarification when any readable business source can be read. An open `gxp_impact_decision` row does not stop Clarification or undo extraction. It stops the working CSV and the public Excel. Every other open blocking row stops Act.
5. If every blocking row is resolved, continue under the continue criteria above.
