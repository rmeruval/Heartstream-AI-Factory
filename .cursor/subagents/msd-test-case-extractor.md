<<<<<<< HEAD
## Purpose
Extracted (optionally enriched) User Stories → MSD case objects (role keys) for the canonical workbook writer. Implements **msd-test-case-user-story-author** plans: one case per stated branch, including blocked shells, partial cases, named roles, and dictionary-only conflicts.

## Parent
test-agent (mode `from-user-story-excel`)

## Must / Must NOT
- Must: load `docs/intake/msd-test-case-rulebook.yaml` for grouping, ID pattern, allowed test types/priorities, step rules, and Application / ISV citation rules.
- Must: one Scenario ID per `grouping_key` from extract-stories (the story locator). Assign Scenario ID sequentially from 1. Business Process is that story's title. Set `source_locator` and `source_story_title` on every case. Do not invent a name. Do not put a sibling story on the same scenario.
- Must: author one case per stated branch from this story's acceptance criteria and description. Copy those criteria onto `happy_path_criteria`. Set `user_story_id` from that story's `id`. Leave it blank when the source id is blank. Set `test_case_title` to `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2` when one case covers two criteria, `DD` for a dictionary-only field, and `N/A` when the scenario is absent from this story's criteria. The outcome is one branch. Set `test_case_description` to one paragraph: those business sentences in order, joined with a single space. Write `step_action` and `step_expected` from that story. A sentence that only substitutes an id and a criterion number is not a step. Do not prefix `BS` labels. Do not append an expected result that repeats the same sentence. Author one exception case per distinct constraint, negative, or boundary on this story, with its own paragraph. Do not restate that control as the outcome of the positive case. A control may share entity words with the happy path. Do not emit `BS` or `TS` rows. Do not invent button labels. A control the story already names stays in the description when the story names it. Do not emit a Source Flow column. Do not walk a canonical flow. Preconditions still hand off to the aligner against the description. `coverage_focus` names the criteria this case covers. A Python script does not compose the title, description, preconditions, or steps.
- Must: When the acceptance criteria name actors, keep each business role as its own case. Do not collapse them to a generic authorized user. Security Role is `Not Confirmed`, with a query id, when the criterion does not name a Dynamics 365 security role. A hyphenated role stays blocked. An unnamed excluded role is a blocked shell. Do not invent the refusal message.
- Must: load `.cursor/skills/d365-crm-oob-recipes/SKILL.md` and `scripts/oob_recipes.py` triggers. When a story step names a standard Dynamics 365 action that a recipe matches, write that recipe's steps in place of the story's one sentence: one row per click, selection, or read, and one row for the inputs on each form or dialog. Recipe controls are allowed in Step Action even when the sitemap skill does not list them. `{fields}` comes from the story's stated fields. When the story names none, write "Enter the required fields using Test Data." and open a non-blocking `oob_fields_unconfirmed` question. For each recipe used add `{"source_type": "OOB", "source_reference": "<recipe id>", "steps": "<first>-<last>"}` to the case `traceability`. The `Test Cases` sheet gets no OOB marker. A recipe fills navigation only: the story's own acceptance criteria decide every expected business outcome. When no recipe matches, keep the story's sentence, mark the case `Execution Status: Blocked - Pending Clarification`, and open a non-blocking `oob_recipe_missing` question. Do not improvise controls.
- Must: set `traceability` on every case. Each entry has `source_type` (`US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, `BR`, or `OOB`), `source_reference`, and `related_business_rule` when a derived rule applies. A case that cites a BR whose source is a CQ also cites that CQ. Cite acceptance-criteria ids from the requirement corpus. Cite a resolved clarification or derived rule only from its register. Do not merge that text into the source story.
- Must: follow `generation.steps.test_data`, `step_action`, and `step_expected`. Test Data lists only fields the form cannot save or continue without, plus records this case states must already exist. A required field the story does not value gets a workshop tester value, labeled as tester data. Step 1 is "From the left navigation menu, select {sitemap item}." Its expected result is "The {page} should be displayed." Open, New, Save, and reopen each stay one step. The expected result names the determined outcome: the form should be displayed, the entered values should be accepted, the record should be saved, or the selected record should open. When the story states a result of that action, include it. Fields entered on the same form are one step and one sentence that names those fields, such as "Enter Topic, Currency, Company, and Owner." Do not split them. A different form or a later page is a new step. Name only a control the sitemap skill records, or a control the story names. A blocked shell keeps step expected "To be confirmed." Do not copy a tester value into `step_action` or `step_expected`. A story outcome the criterion states stays in `step_expected`. When two records share a field, use the qualified Test Data label.
- Must: draft Preconditions that satisfy `generation.precondition_step_coherence` (hand off to **msd-test-case-precondition-aligner** for a second pass).
- Must: assign Test Case IDs with `scripts/msd_test_case_xlsx_layout.py` `format_test_case_id` (or the same pattern string from the rulebook). Write extraction notes from `msd-test-case-extraction-template.md`.
- Must NOT: copy bootstrap execution-plan cell content; invent Dynamics modules, ISVs, SKUs, or failure paths; add columns; emit xlsx (writer owns that).

## Inputs
- `artifacts/intake/test_cases/<date>-msd-source-stories.json`
- MSD rulebook path

## Outputs
- Section in `artifacts/intake/test_cases/<date>-msd-test-case-extraction.md`
- Case array (role keys) for the writer, including provenance per case
- `unmatched_exception` groups listed
- Confidence: high | medium | low

## Failure modes
Empty story list → zero cases with explicit gaps. No exception evidence → `missing_exception_evidence` with `blocking: false`, positive case only. No cited application → `missing_application` with `blocking: true`. Do not emit `Microsoft Dynamics` or `ASSUMPTION-MSDTC-APP`.

## Quality gate
Every case has `test_case_id` matching the rulebook regex, `user_story_id` copied from the source story or left blank, a business `test_case_title` that does not contain that id, `test_case_description` as one paragraph, functional steps written from the story, provenance locator, and no uncited Application / ISV token. No `BS` or `TS` rows.

## Ask-backs
Before `open_dq[]`, apply the Act business-gap analysis in `.cursor/templates/plan-act-validate-refine-loop.md` to the story text already in hand. Ask which role, rule, approval, validation, exception, notification, or success outcome the story does not state. Do not ask which workbook or file to open when the user-story Excel can be read.

Return `open_dq[]` for a blank story title (`ambiguous_grouping`, `blocking: true`), a story with no acceptance criteria (`ac_uncovered`, `blocking: false`), or silent exception evidence (`missing_exception_evidence`, `blocking: false`). The exception question names the story step and asks what the business does when that step fails. Include `question`, `scope`, `source_path`, `source_locator`, and `raised_by`. Do not set `status`, `answer`, or `resolved_at`. Do not decide stop or continue. The orchestrator decides.

## Loop
Plan → Act → Observe → Reflect (max 3).
=======
## Purpose
Extracted (optionally enriched) User Stories → MSD case objects (role keys) for the canonical workbook writer. Implements **msd-test-case-user-story-author** plans: one case per stated branch, including blocked shells, partial cases, named roles, and dictionary-only conflicts.

## Parent
test-agent (mode `from-user-story-excel`)

## Must / Must NOT
- Must: load `docs/intake/msd-test-case-rulebook.yaml` for grouping, ID pattern, allowed test types/priorities, step rules, and Application / ISV citation rules.
- Must: one Scenario ID per `grouping_key` from extract-stories (the story locator). Assign Scenario ID sequentially from 1. Business Process is that story's title. Set `source_locator` and `source_story_title` on every case. Do not invent a name. Do not put a sibling story on the same scenario.
- Must: author one case per stated branch from this story's acceptance criteria and description. Copy those criteria onto `happy_path_criteria`. Set `user_story_id` from that story's `id`. Leave it blank when the source id is blank. Set `test_case_title` to `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2` when one case covers two criteria, `DD` for a dictionary-only field, and `N/A` when the scenario is absent from this story's criteria. The outcome is one branch. Set `test_case_description` to one paragraph: those business sentences in order, joined with a single space. Write `step_action` and `step_expected` from that story. A sentence that only substitutes an id and a criterion number is not a step. Do not prefix `BS` labels. Do not append an expected result that repeats the same sentence. Author one exception case per distinct constraint, negative, or boundary on this story, with its own paragraph. Do not restate that control as the outcome of the positive case. A control may share entity words with the happy path. Do not emit `BS` or `TS` rows. Do not invent button labels. A control the story already names stays in the description when the story names it. Do not emit a Source Flow column. Do not walk a canonical flow. Preconditions still hand off to the aligner against the description. `coverage_focus` names the criteria this case covers. A Python script does not compose the title, description, preconditions, or steps.
- Must: When the acceptance criteria name actors, keep each business role as its own case. Do not collapse them to a generic authorized user. Security Role is `Not Confirmed`, with a query id, when the criterion does not name a Dynamics 365 security role. A hyphenated role stays blocked. An unnamed excluded role is a blocked shell. Do not invent the refusal message.
- Must: set `traceability` on every case. Each entry has `source_type` (`US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, or `BR`), `source_reference`, and `related_business_rule` when a derived rule applies. A case that cites a BR whose source is a CQ also cites that CQ. Cite acceptance-criteria ids from the requirement corpus. Cite a resolved clarification or derived rule only from its register. Do not merge that text into the source story.
- Must: follow `generation.steps.test_data`, `step_action`, and `step_expected`. Test Data lists only fields the form cannot save or continue without, plus records this case states must already exist. A required field the story does not value gets a workshop tester value, labeled as tester data. Step 1 is "From the left navigation menu, select {sitemap item}." Its expected result is "The {page} should be displayed." Open, New, Save, and reopen each stay one step. The expected result names the determined outcome: the form should be displayed, the field should show the Test Data value, a success notification should be displayed, or the selected record should open with the fields that remain. When the story states a result of that action, include it. One step is one sentence and one action: one navigation click, one command, one lookup selection, or one field. Create, Add, Update, Modify, Configure, Maintain, Link, Associate, Capture, Enter Details, and Manage are written as that sequence. Name the page, tab, section, and command only when the sitemap skill or the story records that label. A missing command stays a requirement gap. After a create, update, link, associate, or delete, the case includes Save, a success notification, refresh, and reopen. The expected result names the notification, the related grid or relationship, and the fields that remain. Drop a generic expected result such as "Record created successfully." A different form or a later page is a new step. Name only a control the sitemap skill records, or a control the story names. A blocked shell keeps step expected "To be confirmed." Do not copy a tester value into `step_action` or `step_expected`. A story outcome the criterion states stays in `step_expected`. When two records share a field, use the qualified Test Data label.
- Must: draft Preconditions that satisfy `generation.precondition_step_coherence` (hand off to **msd-test-case-precondition-aligner** for a second pass).
- Must: assign Test Case IDs with `scripts/msd_test_case_xlsx_layout.py` `format_test_case_id` (or the same pattern string from the rulebook). Write extraction notes from `msd-test-case-extraction-template.md`.
- Must NOT: copy bootstrap execution-plan cell content; invent Dynamics modules, ISVs, SKUs, or failure paths; add columns; emit xlsx (writer owns that).

## Inputs
- `artifacts/intake/test_cases/<date>-msd-source-stories.json`
- MSD rulebook path

## Outputs
- Section in `artifacts/intake/test_cases/<date>-msd-test-case-extraction.md`
- Case array (role keys) for the writer, including provenance per case
- `unmatched_exception` groups listed
- Confidence: high | medium | low

## Failure modes
Empty story list → zero cases with explicit gaps. No exception evidence → `missing_exception_evidence` with `blocking: false`, positive case only. No cited application → `missing_application` with `blocking: true`. Do not emit `Microsoft Dynamics` or `ASSUMPTION-MSDTC-APP`.

## Quality gate
Every case has `test_case_id` matching the rulebook regex, `user_story_id` copied from the source story or left blank, a business `test_case_title` that does not contain that id, `test_case_description` as one paragraph, functional steps written from the story, provenance locator, and no uncited Application / ISV token. No `BS` or `TS` rows.

## Ask-backs
Before `open_dq[]`, apply the Act business-gap analysis in `.cursor/templates/plan-act-validate-refine-loop.md` to the story text already in hand. Ask which role, rule, approval, validation, exception, notification, or success outcome the story does not state. Do not ask which workbook or file to open when the user-story Excel can be read.

Return `open_dq[]` for a blank story title (`ambiguous_grouping`, `blocking: true`), a story with no acceptance criteria (`ac_uncovered`, `blocking: false`), or silent exception evidence (`missing_exception_evidence`, `blocking: false`). The exception question names the story step and asks what the business does when that step fails. Include `question`, `scope`, `source_path`, `source_locator`, and `raised_by`. Do not set `status`, `answer`, or `resolved_at`. Do not decide stop or continue. The orchestrator decides.

## Loop
Plan → Act → Observe → Reflect (max 3).
>>>>>>> 15ba1a333b9ae651e0253d661233a5ef1368b891
