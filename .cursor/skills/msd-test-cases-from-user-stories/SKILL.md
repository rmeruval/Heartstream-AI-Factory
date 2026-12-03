<<<<<<< HEAD
---

name: msd-test-cases-from-user-stories

description: >-

  User Story Excel → one MSD test-case workbook per user story, using the stored MSD rulebook.

  Acceptance-criteria coverage, requirement-gap analysis, clarification registers,

  and precondition alignment. Use for /generate-test-cases-from-user-stories. Never read the bootstrap

  execution-plan Excel at runtime.

---



# MSD test cases from User Story Excel



## Preconditions



1. **MSD rulebook exists:** `docs/intake/msd-test-case-rulebook.yaml` (status Active).

2. **Source story rulebook exists:** `docs/intake/user-story-csv-rulebook.yaml`.

3. If the MSD rulebook is missing, run **one-time bootstrap** only: test-agent mode `rulebook-bootstrap` + `msd-test-case-rulebook-author` with `setup_xlsx`. Persist the rulebook; do not retain the setup workbook as a runtime dependency.

4. **Intake safety** on the User Story Excel: convert `.xlsx` → CSV under `artifacts/intake/.pipeline/`, then `python scripts/intake-safety-scan.py <csv>` — STOP on 2; redact/waive on 1.

5. **Requirement freshness:** When workshop open items were clarified after the initial session (e.g. post 28/09 follow-ups), supply `clarification_paths` and/or re-run `/generate-user-stories-from-transcript` before test generation. Attach consultant `consultant_story_excel` when functional stories exist — extraction notes must show traceability.



## Styling vs case data



- **Styling** (fonts, colors, Excel tables, row heights, column widths) is a **fixed factory contract** in `workbook.styling` and `scripts/msd_test_case_xlsx_layout.py`. Hardcoded styling values are allowed; they are not story content.

- **Case data** (titles, expected results, preconditions, Application / ISV tokens) must come from that user story and **cited** supplemental sources. Steps cover that story's acceptance criteria. The user-story author names the outcome. The extractor writes the title, description, preconditions, and steps. A Python script does not compose that text. The title is `{storyId}-AC{n} — Verify: {one outcome}`. Do not hardcode domain steps, walk a canonical flow, or copy bootstrap execution-plan cells. Do not write a Source Flow column.



## Runtime workflow



1. **Load MSD rulebook** — sheets, column roles, ID pattern, case model, **acceptance_criteria_coverage**, **precondition_step_coherence**, enums, and **styling**. Never open `E2E test execution plan.xlsx` for content or styling at runtime.

2. **user-story-excel-analyzer** — `python scripts/msd_test_case_xlsx.py extract-stories --in <user_story_excel> --out artifacts/intake/test_cases/<date>-msd-source-stories.json`. Binds columns via rulebook aliases. `grouping_key` is the story locator. `business_process` is the story title. `nearest_feature_title` stays parent context. Does not author cases.

3. **Requirement layer** — `python scripts/cursor_tc_requirement_layer.py prepare` on the extracted stories. Pass `--sdd`, `--fdd`, `--ado`, `--attachment`, and `--consultant-excel` only when the operator supplied that file. Intake-safety on each untrusted path first. The script copies story fields and does not modify the Excel or the story JSON. Do not run `scripts/enrich-msd-source-stories.py`.

   Exit 2 stops Act only for a source contradiction or another row that withholds the workbook. An implied unsettled branch is recorded and authored as a blocked shell. After the operator answers or waives a withholding row, run `mirror-resolutions`, then `generation-gate`. Exit 0 continues.

4. **msd-test-case-user-story-author** — one plan per story. One case per stated branch: named actors, an or of entry points, an or of fields, an or of association, and each attribute maintained after create. The first named actor, the contact form, and the active-account path may share one case. Keep the business role name. Do not collapse named actors to a generic authorized user. Security Role is Not Confirmed, with a query id, when the criterion does not name a Dynamics 365 security role. A hyphenated role stays blocked. When the criterion implies a branch and does not settle it, plan a blocked shell with query id `Q-{storyId}-{nn}`. A partial case keeps the stated outcome and puts the unstated mapping in Comments. A named data dictionary is a required read-only attachment. A dictionary mandatory field absent from the criteria is a `DD` case. A scenario absent from this story's criteria is an `N/A` case. Title is `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2` when one case covers two criteria, `DD` for a dictionary-only field, and `N/A` when the scenario is absent from this story's criteria. The outcome is one branch. `scripts/msd_case_branches.py` checks the split and does not compose the sentences. Do not match a canonical flow. Do not merge sibling stories. Do not rewrite the user story, description, or acceptance criteria. A story with one cited action is valid. Do not raise `e2e_below_floor`. A story with no acceptance criteria is non-blocking `ac_uncovered`. Do not invent criteria, the message, the region, or the list.

5. **msd-test-case-extractor** — implement the plan. Write `test_case_title`, `test_case_description`, the three pretest parts, `step_action`, and `step_expected` from that story. Steps are `1`, `2`, `3`. A positive case that saves a record ends with a reopen step whose expected result checks only the fields that case changed. Leave part 2, Test Data, as `Not stated in the source.` until `DQ-TC-DATA-001` is answered. Do not copy a tester value into the step. Step 1 is "From the left navigation menu, select {sitemap item}." Its expected result is "The {page} should be displayed." Open, New, Save, and reopen each stay one step. The expected result names the determined outcome: the form should be displayed, the entered values should be accepted, the record should be saved, or the selected record should open. When the story states a result of that action, include it. Fields entered on the same form are one step and one sentence that names those fields, such as "Enter Topic, Currency, Company, and Owner." Do not split them. A different form or a later page is a new step. Name only fields the story, the dictionary, or the sitemap skill records. A blocked shell uses step expected `To be confirmed` and execution status `Blocked - Pending Clarification`. Set `traceability` on every case. Source type is `US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, or `BR`. Set `user_story_id` from the source story `id`, or leave it blank. Area Path is copied from the source story row. Do not invent button labels. Do not emit `BS`, `PS`, or `TS` rows. Do not write a Source Flow column. A Python script does not compose the title, description, or steps.

5a. **OOB recipes** — whenever a story step names a standard Dynamics 365 action (for example creating a call on the opportunity timeline, closing an opportunity as won, or qualifying a lead), load `.cursor/skills/d365-crm-oob-recipes/SKILL.md` before msd-test-case-extractor writes `step_action`. Replace the story's one sentence with the matching recipe's steps: one row per click, selection, or read, and one row for the inputs on each form or dialog. Add an `OOB` row to the case `traceability` for each recipe used (`source_reference` is the recipe id). When no recipe matches, keep the story's sentence, mark the case `Execution Status: Blocked - Pending Clarification`, and open a non-blocking `oob_recipe_missing` question. `scripts/validate-msd-test-case-xlsx.py` fails a case whose Step Action still holds a sentence a recipe replaces.

6. **msd-test-case-precondition-aligner** — write `1) Pretest Setup`, `2) Test Data`, and `3) Security Role` on each case. Feature enablement the story cites stays in part 1. Do not invent entity state. Keep Test Data out of the case until that case's block is approved. Fields entered on the same form stay one step and one sentence that names those fields. Do not split that sentence into one step per field. Rewrite a Step Action that contains more than one sentence, or that mixes navigation with entry, into separate steps. One click, one search, and one save stay their own steps.

7. **Per-case pretest data** — persist `artifacts/intake/test_cases/<date>-msd-test-case-rows.json` first. Write one block per case at `artifacts/intake/test_cases/<date>-cursor-pretest-data.json` under `cases`, each with `test_case_id` and `lines`. Each line is `Field = <concrete value> (tester data, not a story fact)`. A category label is not a value. The agent writes the values. Then `python scripts/pretest_data_approval.py --proposal <proposal> --cases <rows.json> --register <open-dq>`. Exit 2 opens `DQ-TC-DATA-001` and withholds the workbook. **Approve** copies each block onto that case only. A replacement answer is stored verbatim and applies to every case. It is not written into the user story. **Waive** leaves Test Data as `Not stated in the source.` The agent that opens the row cannot answer or waive it. Do not write the workbook while the row is open.

8. This command does not author `TS` or `PS` rows. Functional Step Action and Step Expected are the case text. `/execute-test-steps-playwright` still runs `TS` rows that an older workbook already contains.

9. **msd-test-case-xlsx-writer** — after `pretest_data_approval.py` exits 0, `python scripts/msd_test_case_xlsx.py write --json <rows.json> --out artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx`. The script copies the agent title, description, preconditions, and steps. It does not compose that text. Steps stay `1`, `2`, `3`. It fills every header and step cell of a case whose Execution Status is `Blocked - Pending Clarification` with styling color `clarification_row` (`FFE5B4`). A case whose Execution Status is Not Executed stays unshaded.

10. **msd-test-case-compliance-validator** — `python scripts/validate-msd-test-case-xlsx.py --cases-json <rows.json>` (includes **acceptance-criteria coverage**, **precondition coherence**, **distinct outcome** inside one story, and the integer step numbering gate). A one-step positive case passes. A cited criterion missing from Test Case Description fails. Then `validate-traceability`, `attach-traceability`, and `verify-immutable`. Parent rejects FAIL. The traceability workbook is separate from the MSD register.

11. **test_case_approval** — after validator PASS, run `python scripts/test_case_approval.py --xlsx artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx --stories-json artifacts/intake/test_cases/<date>-msd-source-stories.json --feature-push-result artifacts/intake/user_stories/<date>-ado-push-result.json --register artifacts/intake/test_cases/<date>-msd-open-dq.json`. A case with no User Story id writes `DQ-TC-LINK-001` and does not open approval. A missing Feature id does not. A complete User Story map writes `DQ-TC-APPROVAL-001`. Stop. Do not push. Do not mark the run `COMPLETE`. Ask Approve, Reject, or Review First. The agent that opens the row cannot answer or waive it.

12. **push-test-cases-to-ado** — only after `DQ-TC-APPROVAL-001` is answered Approve or waived. `python scripts/push-test-cases-to-ado.py` with `--register`. Each new Test Case gets one `Microsoft.VSTS.Common.TestedBy-Reverse` relation for that story's User Story id, and one for the parent Feature id when `nearest_feature_title` resolves. Do not attach sibling stories. Do not patch Azure DevOps Test Cases 1781–1840.



## Output paths



| Artifact | Path |

|----------|------|

| Extraction notes | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-extraction.md` |

| Source stories JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-source-stories.json` |

| Requirement corpus | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-requirement-corpus.json` |

| Gap register | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-gap-register.json` |

| Clarification register | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-clarification-register.json` |

| Derived business rules | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-derived-business-rules.json` |

| Input manifest | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-input-manifest.json` |

| Traceability workbook | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-requirement-traceability.xlsx` |

| Case rows JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-rows.json` |

| Working register CSV (internal) | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-cases-working.csv` |

| Validation JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-validation.json` |

| Public Excel | `artifacts/intake/test_cases/<YYYY-MM-DD>_TestCases_<FeatureName>.xlsx` |

| Approval register | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-open-dq.json` |



## Row rules (summary)



- **Grain:** the public sheet is `Test Cases`. The case header row carries the case fields. Step rows carry only Test Step, Step Action, and Step Expected. Steps are `1`, `2`, `3`. ID and Assigned To stay blank.

- **IDs:** the public Test Case ID is `TC-{storyId}-{nnn}` in the Description. The title is `{storyId}-AC{n} — Verify: {one outcome}`. Scenario ID is the story sequence.

- **Acceptance coverage:** each covered criterion is named in Description as `Requirement:`. Description contains `Test Case ID: TC-{story}-{nnn}`. A one-criterion story is valid. A positive save case reopens the record. Do not invent button labels. The workbook has no Source Flow column.

- **Preconditions:** three numbered parts on that case: `1) Pretest Setup`, `2) Test Data`, `3) Security Role`.

- **Application / ISV:** tokens **cited** in stories or clarifications. Composite separator from the rulebook.



## Provenance



Each case in extraction notes: `behavior_id`, statement, `source_path`, `source_locator`, `confidence`, and `traceability` (`US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, `BR`, or `OOB`). Name the gap id and clarification id when a case uses them. Do not describe a clarification as merged into the user story.



Silent requirements → `ASSUMPTION-xxx` in notes; do not mark Done with pending blocking assumptions.



## Do not



- Read the bootstrap execution-plan workbook when the rulebook is present.

- Hand-author xlsx or add/remove columns.

- Invent acceptance criteria, or pad steps to look like an end-to-end process.

- Invent process names, Dynamics modules, ISVs, SKUs, or failure paths.

- Emit a transcript-to-epic CSV catalog or executable scripts from this skill.

- Push Test Cases to Azure DevOps before `DQ-TC-APPROVAL-001` is answered Approve or waived.


=======
---

name: msd-test-cases-from-user-stories

description: >-

  User Story Excel → one MSD test-case workbook per user story, using the stored MSD rulebook.

  Acceptance-criteria coverage, requirement-gap analysis, clarification registers,

  and precondition alignment. Use for /generate-test-cases-from-user-stories. Never read the bootstrap

  execution-plan Excel at runtime.

---



# MSD test cases from User Story Excel



## Preconditions



1. **MSD rulebook exists:** `docs/intake/msd-test-case-rulebook.yaml` (status Active).

2. **Source story rulebook exists:** `docs/intake/user-story-csv-rulebook.yaml`.

3. If the MSD rulebook is missing, run **one-time bootstrap** only: test-agent mode `rulebook-bootstrap` + `msd-test-case-rulebook-author` with `setup_xlsx`. Persist the rulebook; do not retain the setup workbook as a runtime dependency.

4. **Intake safety** on the User Story Excel: convert `.xlsx` → CSV under `artifacts/intake/.pipeline/`, then `python scripts/intake-safety-scan.py <csv>` — STOP on 2; redact/waive on 1.

5. **Requirement freshness:** When workshop open items were clarified after the initial session (e.g. post 28/09 follow-ups), supply `clarification_paths` and/or re-run `/generate-user-stories-from-transcript` before test generation. Attach consultant `consultant_story_excel` when functional stories exist — extraction notes must show traceability.



## Styling vs case data



- **Styling** (fonts, colors, Excel tables, row heights, column widths) is a **fixed factory contract** in `workbook.styling` and `scripts/msd_test_case_xlsx_layout.py`. Hardcoded styling values are allowed; they are not story content.

- **Case data** (titles, expected results, preconditions, Application / ISV tokens) must come from that user story and **cited** supplemental sources. Steps cover that story's acceptance criteria. The user-story author names the outcome. The extractor writes the title, description, preconditions, and steps. A Python script does not compose that text. The title is `{storyId}-AC{n} — Verify: {one outcome}`. Do not hardcode domain steps, walk a canonical flow, or copy bootstrap execution-plan cells. Do not write a Source Flow column.



## Runtime workflow



1. **Load MSD rulebook** — sheets, column roles, ID pattern, case model, **acceptance_criteria_coverage**, **precondition_step_coherence**, enums, and **styling**. Never open `E2E test execution plan.xlsx` for content or styling at runtime.

2. **user-story-excel-analyzer** — `python scripts/msd_test_case_xlsx.py extract-stories --in <user_story_excel> --out artifacts/intake/test_cases/<date>-msd-source-stories.json`. Binds columns via rulebook aliases. `grouping_key` is the story locator. `business_process` is the story title. `nearest_feature_title` stays parent context. Does not author cases.

3. **Requirement layer** — `python scripts/cursor_tc_requirement_layer.py prepare` on the extracted stories. Pass `--sdd`, `--fdd`, `--ado`, `--attachment`, and `--consultant-excel` only when the operator supplied that file. Intake-safety on each untrusted path first. The script copies story fields and does not modify the Excel or the story JSON. Do not run `scripts/enrich-msd-source-stories.py`.

   Exit 2 stops Act only for a source contradiction or another row that withholds the workbook. An implied unsettled branch is recorded and authored as a blocked shell. After the operator answers or waives a withholding row, run `mirror-resolutions`, then `generation-gate`. Exit 0 continues.

4. **msd-test-case-user-story-author** — one plan per story. One case per stated branch: named actors, an or of entry points, an or of fields, an or of association, and each attribute maintained after create. The first named actor, the contact form, and the active-account path may share one case. Keep the business role name. Do not collapse named actors to a generic authorized user. Security Role is Not Confirmed, with a query id, when the criterion does not name a Dynamics 365 security role. A hyphenated role stays blocked. When the criterion implies a branch and does not settle it, plan a blocked shell with query id `Q-{storyId}-{nn}`. A partial case keeps the stated outcome and puts the unstated mapping in Comments. A named data dictionary is a required read-only attachment. A dictionary mandatory field absent from the criteria is a `DD` case. A scenario absent from this story's criteria is an `N/A` case. Title is `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2` when one case covers two criteria, `DD` for a dictionary-only field, and `N/A` when the scenario is absent from this story's criteria. The outcome is one branch. `scripts/msd_case_branches.py` checks the split and does not compose the sentences. Do not match a canonical flow. Do not merge sibling stories. Do not rewrite the user story, description, or acceptance criteria. A story with one cited action is valid. Do not raise `e2e_below_floor`. A story with no acceptance criteria is non-blocking `ac_uncovered`. Do not invent criteria, the message, the region, or the list.

5. **msd-test-case-extractor** — implement the plan. Write `test_case_title`, `test_case_description`, the three pretest parts, `step_action`, and `step_expected` from that story. Steps are `1`, `2`, `3`. A positive case that saves a record ends with a reopen step whose expected result checks only the fields that case changed. Leave part 2, Test Data, as `Not stated in the source.` until `DQ-TC-DATA-001` is answered. Do not copy a tester value into the step. Step 1 is "From the left navigation menu, select {sitemap item}." Its expected result is "The {page} should be displayed." Open, New, Save, and reopen each stay one step. The expected result names the determined outcome: the form should be displayed, the field should show the Test Data value, a success notification should be displayed, or the selected record should open with the fields that remain. When the story states a result of that action, include it. One step is one sentence and one action: one navigation click, one command, one lookup selection, or one field. Create, Add, Update, Modify, Configure, Maintain, Link, Associate, Capture, Enter Details, and Manage are written as that sequence. Name the page, tab, section, and command only when the sitemap skill or the story records that label. A missing command stays a requirement gap. After a create, update, link, associate, or delete, the case includes Save, a success notification, refresh, and reopen. The expected result names the notification, the related grid or relationship, and the fields that remain. Drop a generic expected result such as "Record created successfully." A different form or a later page is a new step. Name only fields the story, the dictionary, or the sitemap skill records. A blocked shell uses step expected `To be confirmed` and execution status `Blocked - Pending Clarification`. Set `traceability` on every case. Source type is `US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, or `BR`. Set `user_story_id` from the source story `id`, or leave it blank. Area Path is copied from the source story row. Do not invent button labels. Do not emit `BS`, `PS`, or `TS` rows. Do not write a Source Flow column. A Python script does not compose the title, description, or steps.

6. **msd-test-case-precondition-aligner** — write `1) Pretest Setup`, `2) Test Data`, and `3) Security Role` on each case. Feature enablement the story cites stays in part 1. Do not invent entity state. Keep Test Data out of the case until that case's block is approved. Rewrite a Step Action that contains more than one sentence, that mixes navigation with entry, or that enters more than one field, into separate steps. One click, one search, one field, and one save stay their own steps. After a create, update, link, associate, or delete, keep Save, the success notification, refresh, and reopen as separate steps.

7. **Per-case pretest data** — persist `artifacts/intake/test_cases/<date>-msd-test-case-rows.json` first. Write one block per case at `artifacts/intake/test_cases/<date>-cursor-pretest-data.json` under `cases`, each with `test_case_id` and `lines`. Each line is `Field = <concrete value> (tester data, not a story fact)`. A category label is not a value. The agent writes the values. Then `python scripts/pretest_data_approval.py --proposal <proposal> --cases <rows.json> --register <open-dq>`. Exit 2 opens `DQ-TC-DATA-001` and withholds the workbook. **Approve** copies each block onto that case only. A replacement answer is stored verbatim and applies to every case. It is not written into the user story. **Waive** leaves Test Data as `Not stated in the source.` The agent that opens the row cannot answer or waive it. Do not write the workbook while the row is open.

8. This command does not author `TS` or `PS` rows. Functional Step Action and Step Expected are the case text. `/execute-test-steps-playwright` still runs `TS` rows that an older workbook already contains.

9. **msd-test-case-xlsx-writer** — after `pretest_data_approval.py` exits 0, `python scripts/msd_test_case_xlsx.py write --json <rows.json> --out artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx`. The script copies the agent title, description, preconditions, and steps. It does not compose that text. Steps stay `1`, `2`, `3`. It fills every header and step cell of a case whose Execution Status is `Blocked - Pending Clarification` with styling color `clarification_row` (`FFE5B4`). A case whose Execution Status is Not Executed stays unshaded.

10. **msd-test-case-compliance-validator** — `python scripts/validate-msd-test-case-xlsx.py --cases-json <rows.json>` (includes **acceptance-criteria coverage**, **precondition coherence**, **distinct outcome** inside one story, and the integer step numbering gate). A one-step positive case passes. A cited criterion missing from Test Case Description fails. Then `validate-traceability`, `attach-traceability`, and `verify-immutable`. Parent rejects FAIL. The traceability workbook is separate from the MSD register.

11. **test_case_approval** — after validator PASS, run `python scripts/test_case_approval.py --xlsx artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx --stories-json artifacts/intake/test_cases/<date>-msd-source-stories.json --feature-push-result artifacts/intake/user_stories/<date>-ado-push-result.json --register artifacts/intake/test_cases/<date>-msd-open-dq.json`. A case with no User Story id writes `DQ-TC-LINK-001` and does not open approval. A missing Feature id does not. A complete User Story map writes `DQ-TC-APPROVAL-001`. Stop. Do not push. Do not mark the run `COMPLETE`. Ask Approve, Reject, or Review First. The agent that opens the row cannot answer or waive it.

12. **push-test-cases-to-ado** — only after `DQ-TC-APPROVAL-001` is answered Approve or waived. `python scripts/push-test-cases-to-ado.py` with `--register`. Each new Test Case gets one `Microsoft.VSTS.Common.TestedBy-Reverse` relation for that story's User Story id, and one for the parent Feature id when `nearest_feature_title` resolves. Do not attach sibling stories. Do not patch Azure DevOps Test Cases 1781–1840.



## Output paths



| Artifact | Path |

|----------|------|

| Extraction notes | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-extraction.md` |

| Source stories JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-source-stories.json` |

| Requirement corpus | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-requirement-corpus.json` |

| Gap register | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-gap-register.json` |

| Clarification register | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-clarification-register.json` |

| Derived business rules | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-derived-business-rules.json` |

| Input manifest | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-input-manifest.json` |

| Traceability workbook | `artifacts/intake/test_cases/<YYYY-MM-DD>-cursor-requirement-traceability.xlsx` |

| Case rows JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-rows.json` |

| Working register CSV (internal) | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-cases-working.csv` |

| Validation JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-validation.json` |

| Public Excel | `artifacts/intake/test_cases/<YYYY-MM-DD>_TestCases_<FeatureName>.xlsx` |

| Approval register | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-open-dq.json` |



## Row rules (summary)



- **Grain:** the public sheet is `Test Cases`. The case header row carries the case fields. Step rows carry only Test Step, Step Action, and Step Expected. Steps are `1`, `2`, `3`. ID and Assigned To stay blank.

- **IDs:** the public Test Case ID is `TC-{storyId}-{nnn}` in the Description. The title is `{storyId}-AC{n} — Verify: {one outcome}`. Scenario ID is the story sequence.

- **Acceptance coverage:** each covered criterion is named in Description as `Requirement:`. Description contains `Test Case ID: TC-{story}-{nnn}`. A one-criterion story is valid. A positive save case reopens the record. Do not invent button labels. The workbook has no Source Flow column.

- **Preconditions:** three numbered parts on that case: `1) Pretest Setup`, `2) Test Data`, `3) Security Role`.

- **Application / ISV:** tokens **cited** in stories or clarifications. Composite separator from the rulebook.



## Provenance



Each case in extraction notes: `behavior_id`, statement, `source_path`, `source_locator`, `confidence`, and `traceability` (`US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, or `BR`). Name the gap id and clarification id when a case uses them. Do not describe a clarification as merged into the user story.



Silent requirements → `ASSUMPTION-xxx` in notes; do not mark Done with pending blocking assumptions.



## Do not



- Read the bootstrap execution-plan workbook when the rulebook is present.

- Hand-author xlsx or add/remove columns.

- Invent acceptance criteria, or pad steps to look like an end-to-end process.

- Invent process names, Dynamics modules, ISVs, SKUs, or failure paths.

- Emit a transcript-to-epic CSV catalog or executable scripts from this skill.

- Push Test Cases to Azure DevOps before `DQ-TC-APPROVAL-001` is answered Approve or waived.


>>>>>>> 15ba1a333b9ae651e0253d661233a5ef1368b891
