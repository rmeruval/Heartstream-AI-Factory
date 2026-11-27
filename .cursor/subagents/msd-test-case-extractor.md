## Purpose
Extracted (optionally enriched) User Stories → MSD case objects (role keys) for the canonical workbook writer. Implements **msd-test-case-user-story-author** plans: one positive case per user story, and one exception case per constraint stated on that story.

## Parent
test-agent (mode `from-user-story-excel`)

## Must / Must NOT
- Must: load `docs/intake/msd-test-case-rulebook.yaml` for grouping, ID pattern, allowed test types/priorities, step rules, and Application / ISV citation rules.
- Must: one Scenario ID per `grouping_key` from extract-stories (the story locator). Assign Scenario ID sequentially from 1. Business Process is that story's title. Set `source_locator` and `source_story_title` on every case. Do not invent a name. Do not put a sibling story on the same scenario.
- Must: author one positive case from this story's happy-path acceptance criteria and description. Copy those criteria onto `happy_path_criteria`. Set `user_story_id` from that story's `id`. Leave it blank when the source id is blank. Set `test_case_title` to `Verify {outcome}` in business language. Do not put the user story id, `ACn.k`, or the words `story {id}` in the title. Set `test_case_description` to one paragraph: those business sentences in order, joined with a single space. Write `step_action` and `step_expected` from that story. A sentence that only substitutes an id and a criterion number is not a step. Do not prefix `BS` labels. Do not append an expected result that repeats the same sentence. Author one exception case per distinct constraint, negative, or boundary on this story, with its own paragraph. Do not restate that control as the outcome of the positive case. A control may share entity words with the happy path. Do not emit `BS` or `TS` rows. Do not invent button labels. A control the story already names stays in the description when the story names it. Do not emit a Source Flow column. Do not walk a canonical flow. Preconditions still hand off to the aligner against the description. `coverage_focus` names the criteria this case covers. A Python script does not compose the title, description, preconditions, or steps.
- Must: when a derived rule has `coverage` `generic_authorized_and_unauthorized_user`, write the stated action for a generic authorized user and one exception case for a generic unauthorized user who cannot complete that action. Cite that rule on both cases. Do not name a role, permission set, security group, or approval authority, and do not invent the refusal message.
- Must: set `traceability` on every case. Each entry has `source_type` (`US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, or `BR`), `source_reference`, and `related_business_rule` when a derived rule applies. A case that cites a BR whose source is a CQ also cites that CQ. Cite acceptance-criteria ids from the requirement corpus. Cite a resolved clarification or derived rule only from its register. Do not merge that text into the source story.
- Must: follow `generation.steps.test_data`, `step_action`, and `step_expected`. Test Data lists only fields the form cannot save or continue without, plus records this case states must already exist. A required field the story does not value gets a workshop tester value, labeled as tester data. Each step names the hub, sitemap item, view, search, and recorded command, then the Test Data field, and says to use the value in Test Data. Do not copy a tester value into `step_action` or `step_expected`. A story outcome the criterion states stays in `step_expected`. When two records share a field, use the qualified Test Data label.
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
