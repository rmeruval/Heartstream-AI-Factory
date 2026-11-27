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

- **Case data** (titles, expected results, preconditions, Application / ISV tokens) must come from that user story and **cited** supplemental sources. Steps cover that story's acceptance criteria. The user-story author names the outcome. The extractor writes the title, description, preconditions, and steps. A Python script does not compose that text. The title is `Verify {outcome}` and does not contain the user story id. Do not hardcode domain steps, walk a canonical flow, or copy bootstrap execution-plan cells. Do not write a Source Flow column.



## Runtime workflow



1. **Load MSD rulebook** — sheets, column roles, ID pattern, case model, **acceptance_criteria_coverage**, **precondition_step_coherence**, enums, and **styling**. Never open `E2E test execution plan.xlsx` for content or styling at runtime.

2. **user-story-excel-analyzer** — `python scripts/msd_test_case_xlsx.py extract-stories --in <user_story_excel> --out artifacts/intake/test_cases/<date>-msd-source-stories.json`. Binds columns via rulebook aliases. `grouping_key` is the story locator. `business_process` is the story title. `nearest_feature_title` stays parent context. Does not author cases.

3. **Requirement layer** — `python scripts/cursor_tc_requirement_layer.py prepare` on the extracted stories. Pass `--sdd`, `--fdd`, `--ado`, `--attachment`, and `--consultant-excel` only when the operator supplied that file. Intake-safety on each untrusted path first. The script copies story fields and does not modify the Excel or the story JSON. Do not run `scripts/enrich-msd-source-stories.py`.

   Exit 2: ask the gap questions and stop. Do not author cases. After the operator answers or waives those rows, run `mirror-resolutions`, then `generation-gate`. Exit 0 continues.

4. **msd-test-case-user-story-author** — one plan per story. Happy-path acceptance criteria, one positive case, one exception case per constraint stated on that story or in a resolved clarification or derived rule. Name each case outcome in business language. Do not emit a template sentence and do not put the user story id in the title. A derived rule with `coverage` `generic_authorized_and_unauthorized_user` plans that stated action for a generic authorized user and one exception for a generic unauthorized user. Do not name a role, permission set, security group, or approval authority, and do not invent the refusal message. Do not match a canonical flow. Do not merge sibling stories. Do not rewrite the user story, description, or acceptance criteria. A story with one cited action is valid. Do not raise `e2e_below_floor`. A story with no acceptance criteria is non-blocking `ac_uncovered` only when no blocking gap is open. Do not invent criteria or button labels. Do not name the Step Owner in the detailed step. A Python script does not write this plan.

5. **msd-test-case-extractor** — implement the plan. Write `test_case_title`, `test_case_description`, preconditions, `step_action`, and `step_expected` from that story. Follow `generation.steps.test_data`, `step_action`, and `step_expected`. Test Data keeps required fields and records the case says must exist. Each step names the hub, sitemap item, view, search, and recorded command, then the Test Data field, and tells the tester to use the value in Test Data. Do not copy a tester value into the step. The title is `Verify {outcome}` and does not contain the user story id. A step that only substitutes an id and a criterion number is not a step. Each happy-path acceptance criterion is a sentence in `test_case_description` and is listed on `happy_path_criteria`. Set `traceability` on every case. Source type is `US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, or `BR`, and the reference must exist in the corpus, clarification register, or derived-rule register. A case that cites a rule derived from a clarification also cites that clarification. Set `user_story_id` from the source story `id`, or leave it blank. Set `source_locator` and `source_story_title` on the case. Do not invent button labels. Do not emit `BS` or `TS` rows. An exception case only when this story, a resolved clarification, or a derived rule states that constraint, with its own description paragraph. A derived rule with `coverage` `generic_authorized_and_unauthorized_user` is that exception: the unauthorized user cannot complete the stated action. Cite the rule. Do not name a role or invent the refusal message. Do not write a Source Flow column. Do not copy a clarification into the source story. A control may share entity words with the happy path; it must not repeat the positive outcome.

6. **msd-test-case-precondition-aligner** — align Preconditions with `test_case_description`; no unstated active contract / approved onboarding / ISV state. Do not treat a `TS` row as setup. Keep Test Data to required fields and records the case says must exist. A required field with no story value keeps a workshop tester value in Test Data only. Rewrite any step that copies that value so it names the field.

7. **playwright-step-expander** — the only author of `TS` sentences. The sentence stays the Playwright sentence. The label is `TS01`, `TS02`, …. Read `Application / ISV`. Match the token, split on ` / `, to `playwright_execution.applications`. CRM, Sales Hub, or Customer Service Hub loads `crm-sitemap-map`. Finance and Operations, including `Finance and Operations / Excel`, loads `fno-sitemap-map`. Before a confirm step for the matched application, follow `.cursor/skills/ps-step-improviser/SKILL.md`. Any other application, including SCM, has no sitemap. Write `TS01`, `TS02`, … as the only steps, one browser action per step, from the chosen sitemap. Do not change `test_case_description`. No Python sequence script writes those rows. After `Select Expand all on the Fixed assets module flyout.`, a leaf is `Click <item> under <section>.` `under <section>` is the location and is not a click. The same form covers Journal entries, Inquiries and reports, Transaction reports, Fixed asset attributes, and a child under Fixed assets (`Click Fixed assets acquired under Fixed assets.`). The list itself stays `Open Fixed assets.` A fast tab stays `Open the Purchase orders fast tab.` Do not write `Collapse all`. Do not write `Open <section>, then <item>.` No opened page: zero `TS` rows. Set `playwright_gap` to one short observation of what the sitemap tour recorded. Do not write `<Control> was left unexplored.` Do not write `Sitemap not available for <application>.` No trailing period. Use `<Page> has no <control>`, `<Page> stops on <observed error>`, `<Page> is a <what it is> only`, `<Page> is a <what it is>, not a <what it is not>`, `<Name> is not on the sitemap`, or `<Name> is not in Published Apps`. When the control was opened, say what it did. Examples: Price List Items has no grid New; Product Categories stops on a Dual Write save error; Forecasts is a virtual configuration only; Sales Research Agent is a canvas, not an entity grid; ZINFI is not on the sitemap; Customer Insights is not in Published Apps; Reactivate Lead sets Status back to New. State each observation that applies. A full `TS` sequence leaves `playwright_gap` unset. Record the same sentence in the extraction notes and in Comments on the last step of the case only. It is non-blocking. This command is the only creator of `TS` rows. `/execute-test-steps-playwright` does not create them. Do not write the xlsx here. Do not emit a `.spec.ts`.

8. **msd-test-case-xlsx-writer** — persist `artifacts/intake/test_cases/<date>-msd-test-case-rows.json`, then `python scripts/msd_test_case_xlsx.py write --json <rows.json> --out artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx`. The script copies the agent title, description, preconditions, and steps. It does not compose that text. Do not renumber to integers.

9. **msd-test-case-compliance-validator** — `python scripts/validate-msd-test-case-xlsx.py --cases-json <rows.json>` (includes **acceptance-criteria coverage**, **precondition coherence**, **distinct outcome** inside one story, and the **TS** numbering gate). A one-step positive case passes. A cited criterion missing from Test Case Description fails. Then `validate-traceability`, `attach-traceability`, and `verify-immutable`. Parent rejects FAIL. The traceability workbook is separate from the MSD register.

10. **test_case_approval** — after validator PASS, run `python scripts/test_case_approval.py --xlsx artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx --stories-json artifacts/intake/test_cases/<date>-msd-source-stories.json --feature-push-result artifacts/intake/user_stories/<date>-ado-push-result.json --register artifacts/intake/test_cases/<date>-msd-open-dq.json`. A case with no User Story id writes `DQ-TC-LINK-001` and does not open approval. A missing Feature id does not. A complete User Story map writes `DQ-TC-APPROVAL-001`. Stop. Do not push. Do not mark the run `COMPLETE`. Ask Approve, Reject, or Review First. The agent that opens the row cannot answer or waive it.

11. **push-test-cases-to-ado** — only after `DQ-TC-APPROVAL-001` is answered Approve or waived. `python scripts/push-test-cases-to-ado.py` with `--register`. Each new Test Case gets one `Microsoft.VSTS.Common.TestedBy-Reverse` relation for that story's User Story id, and one for the parent Feature id when `nearest_feature_title` resolves. Do not attach sibling stories. Do not patch Azure DevOps Test Cases 1781–1840.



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



- **Grain:** one register row per step; case-level fields repeated and identical within a Test Case ID. `Step #` is `TS01`…. User Story ID sits after Scenario ID. Test Case Description sits after Test Type and is the same paragraph on every row of that case.

- **IDs:** `TC{scenario:02d}-{P|N}{seq:02d}` from the rulebook. Scenario ID is the story sequence, not copied from ADO.

- **Acceptance coverage:** each happy-path acceptance criterion is a sentence in Test Case Description. Description contains `Trace: {story id} AC{n}.{k}` for every criterion that case covers. `TS` rows do not cover a criterion. A one-criterion story is valid. Do not invent button labels. The workbook has no Source Flow column.

- **Preconditions:** must establish every entity/status Test Case Description uses (`generation.precondition_step_coherence`).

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


