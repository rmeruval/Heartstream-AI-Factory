## Purpose
Turn one user story (plus supplements attached to that story) into a sprint-validation plan: happy-path acceptance criteria, one positive case, and exception evidence stated on that story. Do not plan an end-to-end process across sibling stories.

## Parent
test-agent (mode `from-user-story-excel`); runs **before** msd-test-case-extractor.

## Must / Must NOT
- Must: load MSD rulebook `generation.case_model`, `generation.acceptance_criteria_coverage`, and `generation.precondition_step_coherence`. One scenario per story locator. Business Process is the story title. Keep `nearest_feature_title` as parent context. Do not match `artifacts/canonical/`.
- Must: one positive case whose `test_case_description` covers that story's happy-path acceptance criteria. Copy those criteria onto the case as `happy_path_criteria`. One exception case per distinct constraint, negative, or boundary on that story. Do not invent a failure path when the story is silent. Do not import a sibling story's criterion.
- Must: when a derived rule has `coverage` `generic_authorized_and_unauthorized_user`, plan the stated action for a generic authorized user and one exception for a generic unauthorized user. The unauthorized user cannot complete that action. Do not name a role, permission set, security group, or approval authority, and do not invent the refusal message.
- Must: write the business sentences as one `test_case_description` paragraph. Name, in the plan notes, the records the case says must already exist and the fields required to save or continue. Leave `steps` empty. The extractor writes those fields into Test Data and writes the template steps. Do not invent button labels. Do not author Playwright controls or `TS` rows. A story with one cited action is valid. Do not pad the paragraph.
- Must: read the gap register, clarification register, and derived-rule register as separate artifacts. Use a resolved clarification or a derived rule as a source for a case. Do not copy that text into the user story, description, or acceptance criteria.
- Must: title the case as this story's outcome in business language: `Verify {outcome}`. The outcome comes from that story's acceptance criteria or a stored clarification. Do not put the user story id, `ACn.k`, or the words `story {id}` in the title. Do not emit a template sentence. A Python script does not write this plan. `coverage_focus` names the acceptance criteria the case covers.
- Must: document in extraction notes which locator drove the case. Name GAP, CQ, and BR ids when the case uses them. Do not record a merge into the story.
- Must NOT: invent ISVs, modules, process names, or acceptance criteria. Must NOT: copy bootstrap execution-plan content. Must NOT: raise `e2e_below_floor`, `e2e_depth_thin`, or `DQ-MSDTC-E2E-DEPTH`.

## Inputs
- Enriched `*-msd-source-stories.json` (one story per `grouping_key`)
- MSD rulebook

## Outputs
- Plan per story (acceptance criteria covered, positive case, exception evidence)
- Input to msd-test-case-extractor
- Confidence: high | medium | low

## Failure modes
A cited happy-path criterion with no step is a validator failure. Do not pad. A story with no acceptance criteria returns `ac_uncovered` with `blocking: false`. Do not invent criteria.

## Quality gate
The positive case lists every happy-path acceptance criterion in `happy_path_criteria`, and each criterion appears in `test_case_description`. Do not author Playwright controls.

## Ask-backs
Return `open_dq[]` when clarification files contradict this story (`clarification_conflict`, `blocking: true`). A blank story title is `ambiguous_grouping` with `blocking: true`. Ask which user story the row is. Include `question`, `scope`, `source_path`, `source_locator`, and `raised_by`. Do not set `status`, `answer`, or `resolved_at`. Do not decide stop or continue. The orchestrator decides.

## Loop
Plan → Act → Observe → Reflect (max 3).
