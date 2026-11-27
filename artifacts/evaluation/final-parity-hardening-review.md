# Final parity hardening review

Date: 2026-11-15. Updated after the approved hardening actions. Scope: the eight findings that were PASS WITH GAPS (G-03, G-04, G-07, G-19, G-31, G-55, G-58, G-70). No runtime, orchestration, governance, validation, or approval logic was changed. No Azure DevOps push was run, no approval record was created, and nothing was committed.

## Approved decisions applied

| ID | Decision | Result |
|---|---|---|
| G-58 | Stricter Claude contract accepted | CLOSED. A blank GxP Impact with a pending reason passes only when an open `gxp_impact_decision` row exists for that story. Reason: the gate runs before the CSV is written, and the source premise (shared layout accepts blank-with-pending) was wrong; the shared layout rejects blank. |
| G-03 | Documentation correction | CLOSED. The author loads `generation.acceptance_criteria_coverage`; the compliance validator enforces it through `scripts/validate-msd-test-case-xlsx.py`. The "specialists load" claim is corrected to that statement here. |
| G-07 | Text/config cleanup | CLOSED. Removed the three unused legacy config keys (`user_stories_dir`, `user_stories_csv`, `invest_scorecard_csv`, all pointing at `artifacts/user-stories/`; no consumer outside `config.yaml`). Corrected the flat `<date>-intake-notes.md` path in `transcript-analyzer` to the split directory `artifacts/intake/user_stories/<date>-transcript-story-extraction.md`, the file the command already writes for cited facts. |
| G-19 | Text cleanup | CLOSED. Removed the retired `min_steps_positive` slice condition from `plan-as-input-protocol.md` (no `.claude` file uses it). The `e2e_below_floor` enum entry stays in the protocol and the register schema as an intentional exception: it is kept so older registers still parse, and the test-case command does not raise it. |
| G-70 | Text cleanup | CLOSED. `.claude/README.md` retitled "Claude factory index"; the dead link to `rules/cursor-factory-governance.md` replaced with a statement that Cursor keeps its own copy under `.cursor/`; the nonexistent `subagents/` folder removed from the layout table. |
| G-04 | Stale path removed; data dependency kept open | OPEN (data dependency). The stale CRM cases path (`artifacts/intake/2026-10-27-playwright-crm-cases.md`) was removed from `playwright-step-expander.md`. The settled-capture directories `artifacts/intake/.pipeline/crm-tour-pages/` and `fno-tour-pages/` are still absent. Tracked as an operator-produced data dependency, not a factory-code defect. |
| G-31 | Treated as operator-produced data | NOT APPLICABLE. Settled captures come from a browser tour. The factory config and skill already read them only when present. Absence does not block closure. |

## Final status of the eight items

| ID | Before | Now |
|---|---|---|
| G-03 | PASS WITH GAPS | PASS |
| G-04 | PASS WITH GAPS | PASS WITH GAPS (data dependency; open) |
| G-07 | PASS WITH GAPS | PASS |
| G-19 | PASS WITH GAPS | PASS |
| G-31 | PASS WITH GAPS | NOT APPLICABLE |
| G-55 | PASS WITH GAPS | PASS WITH GAPS (meta; depends on G-04) |
| G-58 | PASS WITH GAPS | PASS |
| G-70 | PASS WITH GAPS | PASS |

## Updated totals (74 findings)

| Verdict | Before this hardening | Now |
|---|---|---|
| PASS | 66 | **71** |
| PASS WITH GAPS | 8 | **2** |
| FAIL | 0 | **0** |
| NOT APPLICABLE | 0 | **1** |

Check: 71 + 2 + 0 + 1 = 74.

## Remaining OPEN findings

1. **G-04**: settled-capture data for CRM and Finance and Operations is missing. The factory code is correct and waits on a tour. Finance and Operations and CRM confirm steps use the sitemap and reference sources until then.
2. **G-55**: meta closure. Closes once G-04 is closed or the operator accepts it as a data dependency with G-04 left open. The meta claim then needs restating with that evidence.

## Readiness for commit

Ready for a review commit, with these caveats the operator should see before committing:

- **Known issues outside these eight items, not changed:**
  - `.claude/hooks/scope.json` (read by `scope-guard.mjs`) denies `.cursor/**`, while `.claude/scope.yaml` denies `.claude/**`. The two copies still differ.
  - The shared validators (`scripts/validate-msd-test-case-xlsx.py`, `scripts/validate-user-story-csv.py`) read every earlier run's register when `--register` is not given. The Claude commands now pass a register or `--no-require-register`; the shared defaults still affect Cursor.
  - `scripts/package_approval.py` is a shared script. The display gate from the earlier delta applies to Cursor runs too.
  - Test-case approval and the Azure DevOps push were not run end to end; the link gate was verified.
  - Pre-existing unit-test failures unrelated to this work: `test_business_reconciliation.py`, `test_clarification_priority.py` (missing fixtures); `test_push_user_stories_to_ado.py` (missing `compact_features` and reconcile decisions); `test_map_user_stories_to_work_items.py` (legacy mapper). `test_case_approval.py` and `test_execution_approval.py` are CLI scripts named like tests.
- **Side effects of this session that need a decision before commit.** My unit-test sweep and E2E runs wrote into tracked and untracked artifact folders. Git status now shows modified tracked files under `artifacts/` (`artifacts/audit/2026-11-11-orchestrator-agent-…`, `artifacts/design/clarification-protocol-phase7-evidence.json`, `artifacts/metrics/2026-11-12-generate-user-stories-from-transcript.json` and `.md`, and `hook-payload-trace.*`) and untracked files such as `artifacts/metrics/2026-11-14-ado-push*.json|md`. I have not verified which test produced each one. Recommend restoring the tracked files and deleting the untracked ones before commit. I have not changed them; they need your approval first.
- **Repository state.** The new and changed files are the remediation set: `scripts/open_questions.py`, `scripts/test_open_questions.py`, `scripts/package_approval.py`, `.claude/` (including the text edits above), and the `artifacts/evaluation/` reports. `GxP reasoning/` and `CLAUDE.md` are untracked and were present before this work.

## Verification of this hardening pass

- `.claude/scripts/test_claude_gxp_validation.py` → "claude gxp validation tests OK".
- `scripts/test_open_questions.py` → "open_questions tests OK" (negative-path messages print to stderr by design).
- The text edits were checked by grep: no remaining reference to `2026-10-27-playwright-crm-cases`, `min_steps_positive` in `.claude`, the three legacy config keys, `subagents/` in the README, or the Cursor governance link.
- No runtime logic was edited. The only code-adjacent edits are the config key removal and the protocol and expander text.
