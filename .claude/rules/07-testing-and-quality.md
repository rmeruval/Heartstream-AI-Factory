---
description: Testing and quality gates for workshop artifacts
alwaysApply: true
---

# Testing and Quality

- Map every test case to a transcript locator and a catalog id (Epic + Feature for `/expand-test-coverage`, or a User Story row for `/generate-test-cases-from-user-stories`).
- `/expand-test-coverage` public output is `artifacts/intake/test_cases/<date>-test-cases.csv`. Headers come from `docs/intake/user-story-csv-rulebook.yaml`. Validator `scripts/validate-user-story-csv.py` must exit 0. Unmatched requirements get no case row.
- `/generate-test-cases-from-user-stories` public output is `artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx`. Sheet `in` is the ADO import. The same workbook adds Story Classification, Requirement Gaps, Scope Clarifications, and Coverage Matrix. One scenario is one user story. A stated branch is one test case. An unstated slot required by the story class is a requirement gap with status BLOCKED and does not stop the workbook. `scripts/validate-msd-test-case-xlsx.py` must exit 0, including acceptance-criteria coverage and precondition coherence. Case text comes from that user story and the cited application's sitemap skill. Test Data lists only fields the form cannot save or continue without, plus records the case says must exist. Steps name those Test Data fields and do not copy tester values.
- Zero generic step placeholders (`.claude/templates/generic-step-denylist.md`). Heuristic bulk generators are forbidden.
- Quality-agent coordinates `/expand-test-coverage` only. It does not author cases and does not lower the CSV validator.
- Untrusted Excel and CSV must pass `scripts/intake-safety-scan.py` before case authoring.
- Do not invent coverage percentages, pass counts, or execution results. A case generated here has Status `Not Run` until a human executes it.
- `/execute-test-steps-playwright` executes existing `PS` rows for one registered application only. It must not execute `BS` rows and it must not author Playwright steps. It may write Pass/Fail only after the operator says yes and the signed-in browser shows that result. It writes that result on `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` (Test Case ID, Test Description, Test Steps, Expected Result, Actual Result, Pass/Fail Status) and, on the source register, Status on the `BS` and `PS` rows of cases that were run and Actual Result on those `PS` rows only. Register Status is `Pass` or `Fail / Blocked`. It must not change any other register column. A case with no `PS` rows is not executed. Silence is not yes. The Azure DevOps upload waits for `DQ-TC-EXEC-APPROVAL-001`. Do not write a story-to-execution workbook.
