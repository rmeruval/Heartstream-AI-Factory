# Claude parity remediation delta report

Date: 2026-11-15. Input: `artifacts/evaluation/claude-parity-independent-audit.md` (verdict FAIL, five FAIL findings). This report covers the five FAIL findings only. Each claim below was checked by running code or reading the file after the edit. The gap-closure matrix and the earlier remediation report were not used as evidence.

E2E fixtures and outputs were written to the session scratchpad (`C:\Users\303995\AppData\Local\Temp\claude\d53d38378619bf16\88867da1-42f9-4cfe-8e82-159babb5980b\scratchpad`), not to the repository. The harness scripts are `e2e_user_stories.py` and `tc\` in that folder.

## Summary

| Finding | Root cause | Status after this delta |
|---|---|---|
| G-11 Open Question display | `scripts/open_questions.py` did not exist; `package_approval.py` had no display gate and no exit 3 | Fixed: script added, gate added, callers wired, tests and E2E pass |
| G-12 SOW catalog drift | Two instruction sets the transcript run reads still extracted "one pass per SOW.json row" | Fixed: instructions rewritten to the feature BPM file; residual SOW wording replaced |
| G-58 Claude GxP checker | Checker was imported only by `.claude/scripts/` entrypoints that no command ran | Fixed: commands call the Claude entrypoints; a pending-row check was added. Known divergence from the shared layout remains (see G-58) |
| G-65 GxP reviewer guidance | `gxp_reviewer_guidance.py` could not import `open_questions`; no caller | Fixed: import resolves, command invokes it, runs on fixtures |
| G-55 Meta closure | Depended on the four items above | Re-evaluated: PASS WITH GAPS. Not closed; see the re-audit |

## G-11 Open Question display

**Root cause.** The command, orchestrator, rule 09, and rule 10 call `scripts/open_questions.py` for `show`, `resolve`, and `audit`. The file was missing. `scripts/package_approval.py` had no check that the operator had seen the open rows, and it exited only 0, 1, or 2. Nothing enforced the display the documents require.

**Files changed**

- `scripts/open_questions.py` (new). Subcommands:
  - `show --register R [--rows-json J] [--out-md M]`: prints the list of open rows and writes a display receipt, `<register-stem>.open-questions-display.json`. The receipt fingerprints each row by id, condition, and question.
  - `resolve --register R --id ID --answer Yes|No|Waive [--response TEXT]`: records the answer for a row that is open and was displayed. Yes and No set `answered`; Waive sets `waived`. Each resolve appends an event with the operator's words.
  - `audit --register R --audit-md M [--rows-json J]`: replaces the block between `<!-- open-question-resolution-log:start -->` and `…:end -->`, or appends it. It refuses to create a missing audit file.
  - It refuses: rows that were not displayed (exit 2); DQ-US-APPROVAL-001 (recorded by package_approval); `gxp_impact_decision` rows (recorded by `gxp_impact_gate.py --record`); answers other than Yes, No, or Waive.
  - Helper functions `open_rows`, `load_stories`, `enrich`, `render_questions`, `load_register` are also used by `.claude/scripts/gxp_reviewer_guidance.py`.
- `scripts/package_approval.py` (tracked, shared). Before anything is written, it checks `undisplayed(register)`. If a display row is missing or changed, it writes nothing and exits **3**. The approval question also gains a table of every register row with its status.
- `scripts/test_open_questions.py` (new). Covers display, receipt, resolve refusals, audit idempotence, missing audit file, and the package-approval exit-3 path.
- `.claude/commands/generate-user-stories-from-transcript.md`:
  - the resolve invocation is spelled out;
  - the exit-3 description matches the script;
  - after approval, `gxp_reviewer_guidance.py` runs, and the Open Question Resolution Log is rendered with `open_questions.py audit`.

**Validation evidence**

- `python scripts/test_open_questions.py` → "open_questions tests OK" (exit 0).
- `python scripts/test_package_approval.py` → OK (exit 0).
- E2E user-story path (section "Validation of the path" below): `show` → `resolve` → `package_approval` returns 3 when a new row appears after display, 2 when displayed and waiting, and 0 after `--record Approve`. The audit log is written and is idempotent.

**Status: FIXED.**

**Cross-factory note.** `package_approval.py` is a shared script (tracked, used by `.cursor/` as well). The display gate and approval question now apply to Cursor runs too. This is a deliberate change: Cursor's own rule text also requires the Open Question display before approval.

## G-12 SOW catalog drift

**Root cause.** The orchestrator, config, command, mapping agent, and hierarchy matcher were corrected earlier. Two instruction sets still described per-row extraction from `SOW.json`: `agents/business-analyst-agent.md` (line 74) and `templates/plan-act-validate-refine-loop.md` (line 48). The transcript run reads both.

**Files changed**

- `.claude/agents/business-analyst-agent.md`: "one pass per `SOW.json` row" → one pass per slide 2 feature row in `<date>-feature-bpm.json`; ledger path and key wording; `validate-sow-coverage.py --sow <feature-bpm.json>`; mapping step wording.
- `.claude/templates/plan-act-validate-refine-loop.md`: "map to `SOW.json`" → the feature BPM file.
- `.claude/agents/transcript-story-extractor.md`: "for that SOW topic", "one object per SOW Workshop code", and the ledger line now name the slide 2 feature row and coverage key.
- `.claude/agents/workshop-scope-compliance-validator.md`: "SOW-coverage" → feature-BPM coverage.
- `.claude/commands/generate-user-stories-from-transcript.md`: ledger line now says "slide 2 coverage key".
- `.claude/skills/work-item-mapping/SKILL.md` and `.claude/agents/ado-user-story-csv-writer.md`: "SOW row" and "SOW Feature" wording replaced.

**Validation evidence.** A grep for affirmative `SOW.json` instructions in the transcript-path files (business analyst, orchestrator, extractor, hierarchy matcher, mapping agent, workshop validator, extraction template, user-story skill, rule 32, CLAUDE.md) returns only negations ("Do not fall back to…", "Do not load…", "not `SOW.json`"). The remaining `SOW.json` references belong to `/generate-html-for-user-stories`, a separate command that the parity model does not change. They are listed in the re-audit.

**Status: FIXED.**

## G-58 Claude GxP checker

**Root cause.** `.claude/scripts/claude_gxp_validation.py` was imported only by `.claude/scripts/ado_user_story_csv.py` and `.claude/scripts/validate-user-story-csv.py`. The commands called the root `scripts/` copies, which do not import it. The checker therefore never ran in a command. Its unit test passed in isolation. The report's premise was also wrong: the shared `gxp_impact_findings` rejects a blank GxP Impact, even with a pending reason (`scripts/ado_user_story_csv_layout.py:1176`). I confirmed this by running it.

**Files changed**

- `.claude/commands/generate-user-stories-from-transcript.md` (phase 2 and phase 3b): the writer and the validator are now `.claude/scripts/ado_user_story_csv.py write` and `.claude/scripts/validate-user-story-csv.py --register <this run's open-dq.json>`. The `--register` argument scopes the check to this run; without it, the validator read every earlier run's register (see the note below).
- `.claude/scripts/claude_gxp_validation.py`: new `pending_findings(rows, registers)`. A blank GxP Impact with a `Pending question:` reason is accepted only when the register holds an open `gxp_impact_decision` row for that story title. Otherwise it is a finding.
- `.claude/scripts/validate-user-story-csv.py`: calls `pending_findings` on every run.
- `.claude/scripts/test_claude_gxp_validation.py`: new assertions for the pending check.
- `.claude/commands/generate-test-cases-from-user-stories.md`: the MSD validator takes `--no-require-register` until this run's register exists (see note).

**Validation evidence**

- `python .claude/scripts/test_claude_gxp_validation.py` → "claude gxp validation tests OK".
- Runtime, not unit: the Claude writer and validator on a fixture with a pending story:
  - no gate row → validator **FAIL, exit 1** ("GxP Impact is pending but no open gxp_impact_decision row … Run scripts/gxp_impact_gate.py first");
  - with the gate row open → shape PASS, exit 2 (the gate row blocks until answered).
- A fixture with `Requires Validation/Clarification` → writer exit 1 and validator exit 1 ("GxP Impact must be Yes, No, or Need Clarification").
- E2E (section below): the Claude writer and validator run after the gate, with `--register`, and exit 0.

**Divergence that remains.** The source report requires the checker to accept a blank with a pending reason before the gate. The Claude checker does that only when the gate has opened the row. This is stricter than the report's wording but matches the gate, which runs before the CSV is written. The shared layout is still stricter than both. This should be decided as a contract question, not closed as a code fix. Status: **PASS WITH GAPS**.

**Note on register discovery (shared, not changed).** `scripts/validate-msd-test-case-xlsx.py` and `scripts/validate-user-story-csv.py` read every `*-open-dq.json` under `artifacts/intake/` when no `--register` is given. In this repository that set includes old runs with open blocking rows. A fresh test-case validation returned `BLOCKED` (`multiple_registers`) for that reason. Both commands now scope the check. The shared scripts still default to the broad scan, which affects Cursor too.

## G-65 GxP reviewer guidance

**Root cause.** `.claude/scripts/gxp_reviewer_guidance.py` imported `open_questions`, which did not exist (`ModuleNotFoundError`). Its only caller, `e2e_gxp_validation_run.py`, was not in any command.

**Files changed**

- `scripts/open_questions.py` (new): supplies `open_rows`, `load_stories`, `enrich`, and `render_questions`, the four functions the script uses. No change to `gxp_reviewer_guidance.py` was needed.
- `.claude/commands/generate-user-stories-from-transcript.md`: after `package_approval.py`, the command runs `python .claude/scripts/gxp_reviewer_guidance.py --register … --summary-md … --rows-json …`.

**Validation evidence**

- `python .claude/scripts/gxp_reviewer_guidance.py --help` now starts.
- On a fixture register with an open `gxp_impact_decision` row: prints the section with DQ ID, Story ID (US-002), Story Title, Category, Question, Reason Raised, and Status; exit 0.
- On an empty register: "No open GxP validation rows.", exit 0.

**Note on timing.** The gate runs before the approval, so by the time the command reaches this step, no GxP row is open. The section is therefore a confirmation step that normally prints "No open GxP validation rows." It is not a list of pending GxP questions at approval time.

**Status: FIXED.**

## G-55 Meta closure

Re-evaluated after G-11, G-12, G-58, and G-65. Behavior rows are implemented and wired, and the five FAILs are closed. Some gaps remain, so the claim is not closed. See `claude-parity-independent-audit-rerun.md`.

## Validation of the path

### Affected unit tests

| Test | Result |
|---|---|
| `scripts/test_open_questions.py` (new) | OK |
| `scripts/test_package_approval.py` | OK |
| `scripts/test_gxp_impact_gate.py` | OK |
| `scripts/test_ado_user_story_csv_layout.py` | OK |
| `scripts/test_manual_effort_summary.py` | OK |
| `scripts/test_push_test_cases_feature_links.py` | OK |
| `scripts/test_msd_test_case_xlsx_layout.py` | OK |
| `.claude/scripts/test_claude_gxp_validation.py` | OK |

Failing tests that do not come from this delta (checked):

- `scripts/test_business_reconciliation.py` and `scripts/test_clarification_priority.py` fail because a fixture under `artifacts/intake/.pipeline/` is missing.
- `scripts/test_push_user_stories_to_ado.py` fails on `compact_features` missing and reconcile decisions (`skip` vs `review`). It depends on reconcile code that this delta did not touch. Pre-existing, not re-run against an earlier checkout.
- `scripts/test_map_user_stories_to_work_items.py` is the legacy mapper; it fails on an index assumption.
- `scripts/test_case_approval.py` and `scripts/test_execution_approval.py` are CLI scripts whose names match the test pattern. They exit 2 with no arguments.

### E2E: `/generate-user-stories-from-transcript` post-extraction path

Script: a scratch harness that runs the real scripts and the Claude entrypoints on a fixture from the 2026-11-06 rows. It runs 15 steps, and each step asserts the exit code the command document requires:

1. GxP gate, pending story → exit 2 (one `gxp_impact_decision` row).
2. Gate `--record "DQ-GXP-001 waive"` → exit 0.
3. Open a blocking `scope_boundary` row and a non-blocking `fit_gap_clarification` row.
4. `open_questions.py show` → exit 0 (receipt written).
5. `open_questions.py resolve … --answer Yes` → exit 0.
6. Claude writer → exit 0; Claude validator with `--register` → exit 0.
7. `reviewer_guidance_summary.py` → exit 0.
8. A new row is added after display; `package_approval.py` → **exit 3**.
9. `show` again; `package_approval.py` → exit 2 (approval requested; push blocked).
10. `package_approval.py --record Approve` → exit 0. This was a simulated approval on a scratch register; the agent does not record approvals in the real run.
11. `open_questions.py audit` twice → exit 0 both times; the log block is identical on the second run.
12. `gxp_reviewer_guidance.py` → exit 0.
13. `open-dq-gate.py` → exit 0.

Result: 15 of 15 steps as expected. The audit log lists the GxP row as Waived, the scope row as Answered with its user response, the non-blocking row as Open, and excludes the approval row.

### E2E: `/generate-test-cases-from-user-stories` path (partial)

Stopped before approval and push. The operator-decision steps (recording Approve or waiving the link) and the Azure DevOps push were not run. The run was blocked by the permission classifier when it included them, which was correct. The steps that ran:

1. `msd_test_case_xlsx.py extract-stories` on the 2026-11-12 user-story workbook → 8 stories.
2. A fixture rows file (one positive case per story, criteria copied from the acceptance criteria, `preconditions` set to a cited-state sentence). This is a stand-in for the agent's output, not an agent run.
3. `msd_test_case_xlsx.py write` → exit 0.
4. `validate-msd-test-case-xlsx.py … --no-require-register` → PASS, exit 0.
5. `test_case_approval.py --register <run register>` → exit 2; opens `DQ-TC-LINK-001` for all 8 cases because the fixture has no User Story ids. No approval row is written.

Not run: `DQ-TC-LINK-001` resolution, `DQ-TC-APPROVAL-001`, and `push-test-cases-to-ado.py`. The push would create work items in Azure DevOps and was not authorized.

Status of the test-case path: link gate verified; approval and push not verified.

## Files changed in this delta

- `scripts/open_questions.py` (new)
- `scripts/test_open_questions.py` (new)
- `scripts/package_approval.py` (shared; display gate, approval question block)
- `.claude/commands/generate-user-stories-from-transcript.md`
- `.claude/commands/generate-test-cases-from-user-stories.md`
- `.claude/agents/business-analyst-agent.md`
- `.claude/agents/transcript-story-extractor.md`
- `.claude/agents/workshop-scope-compliance-validator.md`
- `.claude/agents/ado-user-story-csv-writer.md`
- `.claude/templates/plan-act-validate-refine-loop.md`
- `.claude/skills/work-item-mapping/SKILL.md`
- `.claude/scripts/claude_gxp_validation.py`
- `.claude/scripts/validate-user-story-csv.py`
- `.claude/scripts/test_claude_gxp_validation.py`

Not changed: `scripts/ado_user_story_csv_layout.py`, `scripts/validate-user-story-csv.py`, `scripts/ado_user_story_csv.py`, and the other shared validators.
