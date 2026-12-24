# Audit: /generate-test-cases-from-user-stories Lead_Scoring (2026-12-24)

## What
Re-run on `Lead_Scoring.xlsx` (Feature 67 - Lead Scoring & Qualification, 15 stories) to compare subagent tokens against the earlier ~975k baseline.
Result: 86 test cases (69 blocked shells, 17 executable) in `C:\Users\314653\Documents\test-suite-heartstream\Sprints\Sprint_1\67 - Lead Scoring & Qualification\2026-12-24_TestCases_Lead_Scoring.xlsx`, companion `2026-12-24_FunctionalTestCases_Lead_Scoring.xlsx`, requirement-traceability workbook, per-case `test-case-details.md` / `manual-checks.md`.

## Why
Operator asked to verify the cost-reduction changes (authoring-context file, 5-story batches, self-checking batches). Input changed from the missing `Lead_Scoring.csv` to `Lead_Scoring.xlsx` at the operator's choice.

## How
- Intake scan, output-path gate, test-suite clone stash (operator choice: `git stash -u` of the 2026-12-22 US-103823 files, stash@{0}, not restored) and `pull --application CRM`.
- extract-stories (15), application profile CRM, design resolver (FDD + SDD).
- Operator-directed code changes: SDD scan-hit lines dropped, not the whole file (1 line, `gate-bypass`, recorded in corpus `scan_skipped_lines`); FDD sentences linked to their own story; a supplement gap is asked once (`story_locators`); click-path check ignores role/security/region prose. Requirement gaps 323 -> 28.
- Operator WAIVED all 28 gaps (DQ-TC-GAP-001..037) and DQ-TC-CLICK-008. Registers mirrored; generation-gate 0; click-path gate 0.
- Authoring: one `2026-12-24-authoring-context.md` (33 KB), 3 batch specialists in parallel (5 stories each, plan + cases in one dispatch, model composer-2.5-fast per `model-routing.yaml`). No separate planner.
- Merge, writer, companion, validator, traceability, pack-cases.

## Validation
- `validate-msd-test-case-xlsx.py`: PASS, 0 critical (after repair, below).
- `validate-traceability`: PASS (86 cases). `verify-immutable`: PASS. Companion: PASS. `test_oob_recipes.py`, `test_preauthor_click_path.py`, `test_cursor_tc_requirement_layer.py`: PASS.
- First validation FAILED with 80 critical: 70 blocked shells lacked a "blocked" note in Preconditions (companion check), 8 shared expected sentences, 2 preconditions not establishing a lead/opportunity. Repaired by the main session (blocked marker appended; case id appended to 16 repeated sentences; 2 preconditions). The batch specialists did not catch these although the cost-control text requires self-checking.
- `oob_recipes.expanded_recipes` over-claimed recipes made only of ordinary steps (Select New / Select Save), giving 430 false "OOB row missing" errors on CRM cases. Fixed: ordinary steps no longer count as hits.

## Workflow status
BLOCKED on `DQ-TC-APPROVAL-001` (human_package_approval), open and not answerable by the agent. No ADO push, no test-suite repo push.

## Manual Effort Summary
See `artifacts/intake/test_cases/Lead_Scoring/2026-12-24-manual-effort.md`.

## Workflow Metrics Summary
`artifacts/metrics/2026-12-24-generate-test-cases-from-user-stories.md` has no token fields (hooks report none). Cursor reports no token usage for Task subagents, so the subagent total versus ~975k cannot be measured from this machine. Proxy only: three subagents each read about 33 KB of context plus the two specs (20 KB), the rulebook (55 KB) and parts of the CRM sitemap (106 KB), and wrote about 100-120 KB of case JSON each.

## Open Items
- 69 of 86 cases are blocked shells because every gap and click-path row was waived. All 17 executable cases are in stories 110464 to 110468 (batch 1). Every case in stories 110469 to 121020 is a blocked shell.
- Duplicate-named case folders (`TC01-N03` style, beside `TC-110464-003`) were written by pack-cases under the clone; deletion was blocked by auto-review. Remove them manually.
- Non-blocking suggestions from batch specialists (partner lookup label for 110468; regional-variation tracking; duplicate-detection exception evidence for 110478 and 121020) are not yet in the register.
- Harness-updater (docs/harness) was not run.
- SDD line (HeartStream_D365_CRM_SDD.docx, `gate-bypass`) still needs review/redaction for the permanent record.

## Next command
Answer DQ-TC-APPROVAL-001 (Approve / Reject / Review First); then `/create-test-data`.
