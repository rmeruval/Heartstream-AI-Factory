---

name: msd-test-cases-from-user-stories

description: >-

  User Story Excel → one MSD test-case workbook per user story, using the stored MSD rulebook.

  Acceptance-criteria coverage, precondition alignment, optional consultant/clarification

  inputs. Use for /generate-test-cases-from-user-stories. Never read the bootstrap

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

- **Case data** (titles, expected results, preconditions, Application / ISV tokens) must come from that user story and **cited** supplemental sources. Steps cover that story's acceptance criteria. Do not hardcode domain steps, walk a canonical flow, or copy bootstrap execution-plan cells. Do not write a Source Flow column.



## Runtime workflow



1. **Load MSD rulebook** — sheets, column roles, ID pattern, case model, **acceptance_criteria_coverage**, **precondition_step_coherence**, enums, and **styling**. Never open `E2E test execution plan.xlsx` for content or styling at runtime.

2. **user-story-excel-analyzer** — `python scripts/msd_test_case_xlsx.py extract-stories --in <user_story_excel> --out artifacts/intake/test_cases/<date>-msd-source-stories.json`. Binds columns via rulebook aliases. `grouping_key` is the story locator. `business_process` is the story title. `nearest_feature_title` stays parent context. Does not author cases.

3. **Optional enrich** — when operator supplies supplements (intake-safety on each untrusted path first):

   `python scripts/enrich-msd-source-stories.py --in artifacts/intake/test_cases/<date>-msd-source-stories.json --out artifacts/intake/test_cases/<date>-msd-source-stories-enriched.json [--consultant-excel ...] [--clarification ...] [--workshop-kb ...] [--transcript ...]`

   Use enriched JSON for downstream steps when present.

4. **msd-test-case-user-story-author** — one plan per story. Happy-path acceptance criteria, one positive case, one exception case per constraint on that story. Do not match a canonical flow. Do not merge sibling stories. A story with one cited action is valid. Do not raise `e2e_below_floor`. A story with no acceptance criteria is non-blocking `ac_uncovered`. Do not invent criteria or button labels. Do not name the Step Owner in the detailed step.

5. **msd-test-case-extractor** — implement the plan. Follow `generation.steps.test_data`, `step_action`, and `step_expected`. Test Data keeps required fields and records the case says must exist. Each step names the Test Data field and tells the tester to use the value in Test Data. Do not copy a tester value into the step. `Step #` values are `BS01`, `BS02`, …. Each happy-path acceptance criterion is a `BS` step or that step's expected result, and is listed on `happy_path_criteria`. Set `source_locator` and `source_story_title` on the case. Do not name the Step Owner in the detailed step. Do not invent button labels. Do not emit `PS` rows. An exception case only when this story states that constraint. Do not write a Source Flow column. A control may share entity words with the happy path; it must not repeat the positive outcome.

6. **msd-test-case-precondition-aligner** — align Preconditions with `BS01`; no unstated active contract / approved onboarding / ISV state. Do not treat a `PS` row as setup.

7. **playwright-step-expander** — the only author of `PS` sentences. Read `Application / ISV`. Match the token, split on ` / `, to `playwright_execution.applications`. CRM, Sales Hub, or Customer Service Hub loads `crm-sitemap-map`. Finance and Operations, including `Finance and Operations / Excel`, loads `fno-sitemap-map`. Before a confirm step for the matched application, follow `.claude/skills/ps-step-improviser/SKILL.md`. Any other application, including SCM, has no sitemap. Append `PS01`, `PS02`, … after the `BS` rows, one browser action per step, from the chosen sitemap. No Python sequence script writes those rows. After `Select Expand all on the Fixed assets module flyout.`, a leaf is `Click <item> under <section>.` `under <section>` is the location and is not a click. The same form covers Journal entries, Inquiries and reports, Transaction reports, Fixed asset attributes, and a child under Fixed assets (`Click Fixed assets acquired under Fixed assets.`). The list itself stays `Open Fixed assets.` A fast tab stays `Open the Purchase orders fast tab.` Do not write `Collapse all`. Do not write `Open <section>, then <item>.` No opened page: zero `PS` rows. Set `playwright_gap` to the reason that blocked the steps: `Sitemap not available for <application>.`, `Sitemap not available for <module or page>.`, or `<Control> was left unexplored.` `<Control> was left unexplored.` means the sitemap, the settled capture, the reference table, and the case cell do not record that control. State each reason that applies. A full `PS` sequence leaves `playwright_gap` unset. Record the same sentence in the extraction notes and in Comments on the last step of the case only. It is non-blocking. This command is the only creator of `PS` rows. `/execute-test-steps-playwright` does not create them. Do not write the xlsx here. Do not emit a `.spec.ts`.

8. **msd-test-case-xlsx-writer** — persist `artifacts/intake/test_cases/<date>-msd-test-case-rows.json`, then `python scripts/msd_test_case_xlsx.py write --json <rows.json> --out artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx`. Pass `BS` and `PS` labels through. Do not compose `PS` text. Do not renumber to integers.

9. **msd-test-case-compliance-validator** — `python scripts/validate-msd-test-case-xlsx.py --cases-json <rows.json>` (includes **acceptance-criteria coverage**, **precondition coherence**, **distinct outcome** inside one story, and **BS then PS** gates). A one-step positive case passes. A cited criterion with no step fails. Parent rejects FAIL.

10. **test_case_approval** — after validator PASS, run `python scripts/test_case_approval.py --xlsx artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx --stories-json artifacts/intake/test_cases/<date>-msd-source-stories.json --feature-push-result artifacts/intake/user_stories/<date>-ado-push-result.json --register artifacts/intake/test_cases/<date>-msd-open-dq.json`. A case with no User Story id writes `DQ-TC-LINK-001` and does not open approval. A missing Feature id does not. A complete User Story map writes `DQ-TC-APPROVAL-001`. Stop. Do not push. Do not mark the run `COMPLETE`. Ask Approve, Reject, or Review First. The agent that opens the row cannot answer or waive it.

11. **push-test-cases-to-ado** — only after `DQ-TC-APPROVAL-001` is answered Approve or waived. `python scripts/push-test-cases-to-ado.py` with `--register`. Each new Test Case gets one `Microsoft.VSTS.Common.TestedBy-Reverse` relation for that story's User Story id, and one for the parent Feature id when `nearest_feature_title` resolves. Do not attach sibling stories. Do not patch Azure DevOps Test Cases 1781–1840.



## Output paths



| Artifact | Path |

|----------|------|

| Extraction notes | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-extraction.md` |

| Source stories JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-source-stories.json` |

| Enriched stories (optional) | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-source-stories-enriched.json` |

| Case rows JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-rows.json` |

| Working register CSV (internal) | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-cases-working.csv` |

| Validation JSON | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-validation.json` |

| Public Excel | `artifacts/intake/test_cases/<YYYY-MM-DD>_TestCases_<FeatureName>.xlsx` |

| Approval register | `artifacts/intake/test_cases/<YYYY-MM-DD>-msd-open-dq.json` |



## Row rules (summary)



- **Grain:** one register row per step; case-level fields repeated and identical within a Test Case ID. `Step #` is `BS01`… then `PS01`…. `PS` may be absent. Every `PS` row follows every `BS` row.

- **IDs:** `TC{scenario:02d}-{P|N}{seq:02d}` from the rulebook. Scenario ID is the story sequence, not copied from ADO.

- **Acceptance coverage:** each happy-path acceptance criterion is a `BS` step or that step's expected result. `PS` rows do not cover a criterion. A one-criterion story is valid. Do not name the Step Owner in the detailed step. Do not invent button labels. The workbook has no Source Flow column.

- **Preconditions:** must establish every entity/status `BS01` uses (`generation.precondition_step_coherence`).

- **Application / ISV:** tokens **cited** in stories or clarifications. Composite separator from the rulebook.



## Provenance



Each case in extraction notes: `behavior_id`, statement, `source_path` (user-story excel, consultant excel, clarification, transcript), `source_locator`, `confidence`. List consultant-only merges and post-workshop clarifications used.



Silent requirements → `ASSUMPTION-xxx` in notes; do not mark Done with pending blocking assumptions.



## Do not



- Read the bootstrap execution-plan workbook when the rulebook is present.

- Hand-author xlsx or add/remove columns.

- Invent acceptance criteria, or pad steps to look like an end-to-end process.

- Invent process names, Dynamics modules, ISVs, SKUs, or failure paths.

- Emit `/expand-test-coverage` markdown catalogs or executable scripts from this skill.

- Push Test Cases to Azure DevOps before `DQ-TC-APPROVAL-001` is answered Approve or waived.


