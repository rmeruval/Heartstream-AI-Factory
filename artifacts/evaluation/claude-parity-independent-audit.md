# Claude parity independent audit

Date: 2026-11-14. Scope: `.claude/` (175 files), root `CLAUDE.md`, and the shared `scripts/` the Claude prompts call. Source of truth: `artifacts/evaluation/cursor-vs-claude-capability-gap-analysis.md`. The two report files were read as claims only: `artifacts/evaluation/claude-parity-remediation-report.md` and `artifacts/evaluation/claude-parity-gap-closure-matrix.md`.

# Executive Summary

**Verdict: FAIL.** Of the 74 findings, 60 PASS, 9 PASS WITH GAPS, and 5 FAIL.

The most serious defect is the Open Question display and resolution path that the Claude factory keeps on purpose. The user-story command, the orchestrator, rule 09, and rule 10 all require `scripts/open_questions.py` for `show`, `resolve`, and `audit`. That file does not exist. Only a stale `scripts/__pycache__/open_questions.cpython-313.pyc` remains. `scripts/package_approval.py` has no displayed-row check and no exit 3. The gap-closure matrix marks G-11 CLOSED. The report's own verification only grepped for the text `open_questions.py show` and never ran it.

The GxP checker that the report calls the Claude shape checker sits in `.claude/scripts/`. No command, agent, skill, or rule invokes anything in that folder. The runtime path uses the shared `scripts/ado_user_story_csv.py` and `scripts/validate-user-story-csv.py`, which do not import it. Its reviewer-guidance companion cannot import because it depends on the missing `open_questions` module.

The SOW catalog fix is correct in config, the orchestrator, the user-story command, and the mapping agent. Two other instruction sets still tell the transcript run to extract "one pass per `SOW.json` row": the `business-analyst-agent` primary (line 74) and the `plan-act-validate-refine-loop` template (line 48). Those are the report's own G-12 and G-62 failures.

The report's premise for G-58 is wrong. The source analysis (line 68) says the shared layout accepts a blank plus a `Pending question:` reason. The shared `gxp_impact_findings` rejects a blank value. I ran it: the blank-plus-pending case returns `GxP Impact must be Yes, No, or Need Clarification`. The runtime is still safe, because the gate runs before the working CSV is written, but the report's claim is false.

Other points that matter:

- Hooks are wired as the report says (`.claude/settings.json`). The scope allowlists are duplicated. `.claude/hooks/scope.json`, which scope-guard reads, denies `.cursor/**`. `.claude/scope.yaml` denies `.claude/**`. The two copies have drifted.
- The GL and AP references, the `ps-step-improviser` skill, the expander and test-agent wiring, the story-level link, the split output directories, the acceptance-criteria contract, and the fit-gap and user-story-type classifiers are all present and wired.
- The settled-capture directories named in `config.yaml` (`artifacts/intake/.pipeline/fno-tour-pages/`, `crm-tour-pages/`) do not exist on disk. The first source of the improviser is therefore inert.
- The shared `scripts/` tree is unmodified (`git status` shows no change under `scripts/`). `.claude/` is untracked, so a diff against the recovered factory was not possible.

**Method.** I read the public commands, the orchestrator, test-agent, the MSD specialists, the expander and improviser, the GxP classifier and skill, the rules, `config.yaml`, `settings.json`, and the hooks README. I ran a script that checks every `python scripts/*.py` invocation in the Claude docs for a file that exists and for flags the script source mentions. I ran the Claude GxP unit tests and six shared unit tests. I grepped the whole `.claude/` tree for retired terms and checked for dangling and orphan references.

**Limits.** I did not read all 60-odd specialist agent files line by line; I checked the ones on the MSD, GxP, Playwright, and user-story paths. I did not execute any public command end to end. I did not trace the full logic of the shared push, approval, and mapping scripts; for those I checked the relation string, argument names, and the unit-test results. Of the seven shared unit tests I ran, six passed and `scripts/test_clarification_priority.py` failed on a missing fixture. I could not compare `settings.local.json` against the recovered factory because no baseline is in git.

# G-01 to G-74 Validation Results

Verdict key: PASS, PASS WITH GAPS, FAIL.

| ID | Report claim (short) | Verdict | Evidence (actual files) | Notes |
|---|---|---|---|---|
| G-01 | Factory restored; allow-list unchanged | PASS | `.claude/` has 175 files: agents, commands, skills, rules, hooks, templates, `settings.json`, `settings.local.json` | Allow-list vs baseline not verifiable (no git baseline) |
| G-02 | One scenario per story; `grouping_key` = locator | PASS | `skills/msd-test-cases-from-user-stories/SKILL.md:55`; `agents/test-agent.md:41`; `agents/user-story-excel-analyzer.md:17`; `config.yaml` `business_process_author: msd-test-case-user-story-author` | |
| G-03 | Specialists load `acceptance_criteria_coverage`; coverage gate | PASS WITH GAPS | `agents/msd-test-case-user-story-author.md:15` loads the section. Extractor and compliance validator do not name it; enforcement sits in the shared validator | The report says "specialists load"; only the author does |
| G-04 | Confirm steps via improviser; GL/AP refs; "unexplored" sentence | PASS WITH GAPS | `skills/ps-step-improviser/SKILL.md`; `agents/playwright-step-expander.md:27,40`; GL 298 lines, AP 226 lines | Settled-capture dirs named in config do not exist on disk. `expander.md:25` cites `artifacts/intake/2026-10-27-playwright-crm-cases.md` (absent; conditional) |
| G-05 | Link rule: User Story id required, Feature optional | PASS | `commands/generate-test-cases-from-user-stories.md:108,112`; `orchestrator-agent.md:93-94`; `scripts/push-test-cases-to-ado.py:192` (`TestedBy-Reverse`); `scripts/test_case_approval.py:5-7` | |
| G-06 | GxP gate in command, orchestrator, rules, skill, classifier, protocol; checker and reviewer guidance updated | PASS WITH GAPS | Gate call at `commands/generate-user-stories-from-transcript.md:38,130`; `scripts/gxp_impact_gate.py` exists; `scripts/test_gxp_impact_gate.py` exit 0 | Claude checker and reviewer-guidance module not on any runtime path (G-58, G-65) |
| G-07 | Split dirs in config, commands, specialists, scaffold | PASS WITH GAPS | `config.yaml` user/test/execution paths; command lines 87, 97, 121, 130; `hooks/scaffold-from-command.mjs:24,27,30` | Legacy keys still point at `artifacts/user-stories/` (`user_stories_dir`, `user_stories_csv`, unused). `agents/transcript-analyzer.md:24` writes flat `artifacts/intake/<date>-intake-notes.md` |
| G-08 | Business-process author retired; test-agent spawns user-story author | PASS | `agents/msd-test-case-business-process-author.md` (retired, returns `wrong_planner`); `agents/test-agent.md:41,125` | Tombstone file kept; see Dead Assets |
| G-09 | Approval and push args read split dirs | PASS | `commands/generate-test-cases-from-user-stories.md:110,114` | |
| G-10 | Fixed-assets navigation grammar kept; blanket F&O sentence removed | PASS | `agents/playwright-step-expander.md:39`; `commands/...:40` | |
| G-11 | `open_questions.py show` mandatory; exit 3 withholds approval when a row was not displayed; rule 10 audit render | **FAIL** | `scripts/open_questions.py` **absent** (only `scripts/__pycache__/open_questions.cpython-313.pyc`); no `test_open_questions.py`. `scripts/package_approval.py` `main()` (lines 228–251) has no displayed-row check and exits only 0/1/2. Callers: `commands/...:152`, `orchestrator-agent.md:22`, `rules/09`, `rules/10` | Gap-closure matrix row marks CLOSED. The report's verification checked strings only |
| G-12 | Feature catalog is slide 2 feature BPM; orchestrator, config, command, skill agree; no SOW fallback | **FAIL** | `config.yaml` `feature_source: feature_bpm`; `orchestrator-agent.md:104`; command line 144; `skills/user-story-from-transcript/SKILL.md:21`. **Residual:** `agents/business-analyst-agent.md:74` ("transcript-story-extractor — one pass per `SOW.json` row", "map ... `SOW.json`"); `templates/plan-act-validate-refine-loop.md:48` ("map to `SOW.json`") | Report says duplicates were removed from "the command and the user-story skill". Two other instruction sets that the transcript run reads still contradict rule 32 |
| G-13 | User-story xlsx, INVEST CSV, KB, push result under `user_stories/` | PASS | `config.yaml` `user_story_pipeline`, `work_item_mapping` | |
| G-14 | `msd-test-case-user-story-author` exists, Claude frontmatter | PASS | `agents/msd-test-case-user-story-author.md` frontmatter (`name`, `description`, `tools`, `model: sonnet`) | |
| G-15 | Expander and test-agent both follow improviser before confirm step | PASS | `agents/playwright-step-expander.md:27`; `agents/test-agent.md:89`; `commands/...:40` | |
| G-16 | GL and AP references added and listed | PASS | `skills/fno-sitemap-map/general-ledger-reference.md`, `accounts-payable-reference.md`; `config.yaml` FNO `reference:` list | |
| G-17 | Template and author use `acceptance_criteria_coverage` | PASS | `templates/msd-test-case-rulebook-template.yaml:91`; author `:15` | |
| G-18 | `ac_uncovered` non-blocking; no invented criteria | PASS | `agents/test-agent.md:73`; author Failure modes; command line 102 | |
| G-19 | One-step positive case valid; `e2e_below_floor` not raised on this command | PASS WITH GAPS | Command `:102,121`; test-agent `:41,73`; author `:15`. Retained legacy text: `templates/plan-as-input-protocol.md:24` (id kept, "this command does not raise it") and `:51` (names `min_steps_positive` as a slice condition for other commands); `templates/open-dq-register.schema.json:73` enum | Behavior is right; stale names remain |
| G-20 | Distinct outcomes stay inside one story; no sibling merge | PASS | `agents/msd-test-case-extractor.md:18` | |
| G-21 | "`<Control> was left unexplored.`" replaces blanket F&O gap | PASS | `agents/playwright-step-expander.md:40`; `skills/msd-test-cases-from-user-stories/SKILL.md:69`; grep: "Confirm step rules not available" absent from `.claude` | |
| G-22 | `DQ-TC-APPROVAL-001` not opened while `DQ-TC-LINK-001` open; link row is User Story id only | PASS | `orchestrator-agent.md:93-94`; `rules/11` (CLAUDE.md-loaded); command `:108`; `scripts/test_case_approval.py:5-7` | |
| G-23 | Push: `TestedBy-Reverse` to one story id, Feature when resolved; two ids leave unresolved | PASS | Command `:112`; `scripts/push-test-cases-to-ado.py:192` | Two-id rule in the push script not traced line by line |
| G-24 | No sibling attachment, stated on planner, extractor, push | PASS | `agents/msd-test-case-extractor.md:18`; command `:112`; `skills/...SKILL.md:77` | |
| G-25 | Approval question lists each case with User Story id and Feature when resolved | PASS | `scripts/test_case_approval.py` `question_for()` lines 95–110; command `:108` | |
| G-26 | Register, rows JSON, push result under `test_cases/` | PASS | `config.yaml` `msd_test_cases` out_dir; command `:97` | |
| G-27 | Public workbook `<date>-msd-user-story-test-cases.xlsx` | PASS | `config.yaml`; command `:87,97`; `rules/07` (CLAUDE-loaded) | |
| G-28 | Rows JSON carries `source_locator`, `source_story_title`, `happy_path_criteria` | PASS | `templates/msd-test-case-rows-json-template.md`; `agents/msd-test-case-extractor.md:18`; skill `:65` | |
| G-29 | Extraction story-plan columns are "acceptance criteria covered" | PASS | `templates/msd-test-case-extraction-template.md` story plan table | |
| G-30 | Working CSV under `test_cases/` | PASS | Command `:97` `--working-csv artifacts/intake/test_cases/...` | |
| G-31 | Settled-capture dirs and references configured; order settled → sitemap → reference → cell | PASS WITH GAPS | `config.yaml` `playwright_execution.applications`; `skills/ps-step-improviser/SKILL.md:32-39` | `artifacts/intake/.pipeline/fno-tour-pages/` and `crm-tour-pages/` do not exist, so the capture source is inert on this checkout |
| G-32 | Run records AC coverage, per-story scenario id, story-level link; no new metrics engine | PASS | `settings.json` workflow-metrics hooks; `scripts/workflow_metrics.py` present; execution paths under `execution_results/` | |
| G-33 | Stage 1d GxP question on the user-story command | PASS | Command table row `1d GxP questions` `:38` | |
| G-34 | Rulebook template updated to the live section | PASS | `templates/msd-test-case-rulebook-template.yaml:91` has `acceptance_criteria_coverage`; no `business_process_e2e` | Template `grouping:` (lines 33–34) is still a stub; the live rulebook (`docs/intake/msd-test-case-rulebook.yaml:89-93`) carries the locator statement |
| G-35 | Story-scoped distinct-outcome failure is a critical gate | PASS | Command `:102` | Shared `scripts/msd_test_case_distinct.py` exists |
| G-36 | No `e2e_below_floor` failure on this command | PASS | Command `:102,121`; test-agent `:41,73`; author `:15`; retired planner | |
| G-37 | Same as G-22 | PASS | See G-22 | |
| G-38 | Open GxP pending blocks CSV and Excel, not extraction | PASS | `rules/00` (CLAUDE-loaded); `orchestrator-agent.md:71-72`; protocol `:36` | |
| G-39 | Missing slide 2 table is `missing_catalog` (orchestrator, config) | PASS WITH GAPS | `orchestrator-agent.md:104`; `config.yaml` | Inherits G-12 residual in `business-analyst-agent.md:74` |
| G-40 | Operator-only Yes/No/waive; `Need Clarification` only on waive | PASS | `skills/heartstream-gxp-impact/SKILL.md:8,70,76`; `agents/gxp-impact-classifier.md`; `scripts/gxp_impact_gate.py` `--record` (lines 304–306, only the operator's words) | |
| G-41 | GxP questions not folded into Clarification in BLOCKED banner | PASS | `rules/10` (CLAUDE-loaded): "Do not fold it into the Clarification list" (grep count 1) | |
| G-42 | Upload waits for `DQ-TC-APPROVAL-001` Approve or waive | PASS | `rules/10` completion sentence (grep line 24) | |
| G-43 | Governance rules load in Claude via `alwaysApply` and `CLAUDE.md` imports | PASS | `CLAUDE.md` imports 10 rule files; `grep alwaysApply: true` lists 00, 01, 02, 07, 09, 10, 11, 22, 30, 32 | Dangling "CLAUDE.md section 3" references (see Contradictions) |
| G-44 | Config output keys use split dirs | PASS | `config.yaml` | |
| G-45 | Keep secret-, scope-, provenance-guard; no `hooks.json` | PASS | `settings.json` wires scaffold, metrics, verify-artifacts, secret-guard, scope-guard, provenance-guard; `hooks/README.md` | Scope-guard reads a stale `scope.json` (see Contradictions) |
| G-46 | User-story outputs replace flat embeds | PASS | `config.yaml`; command `:181-195` | |
| G-47 | Execution workbook, open DQ, push result under `execution_results/` | PASS | `commands/execute-test-steps-playwright.md` step 3 gate; `config.yaml` `playwright_execution` | |
| G-48 | `happy_path_criteria` on each positive case | PASS | Extractor `:18`; rows template | |
| G-49 | GL/AP references usable from F&O | PASS | See G-16 | |
| G-50 | Validator must not waive an uncovered criterion | PASS | `agents/msd-test-case-compliance-validator.md` ("A cited happy-path criterion with no `BS` step is FAIL"; "Do not waive those findings") | Shared script not forked |
| G-51 | Covered vs uncovered criteria countable | PASS | `agents/test-agent.md:73`; author | |
| G-52 | One scenario id per story | PASS | `agents/msd-test-case-extractor.md` ("one Scenario ID per `grouping_key`") | |
| G-53 | One Test Case per `TC##-P##` / `TC##-N##` linked to one User Story id | PASS | Command `:112` | |
| G-54 | Metrics hook present and unchanged | PASS | `settings.json` | |
| G-55 | P0 restore is not parity; behavior rows implemented | **FAIL** | Meta claim. Contradicted by G-11 (missing script), G-12 residual, G-58 (checker not wired), G-65 (reviewer module broken) | |
| G-56 | Planner chain retargeted | PASS | See G-02, G-08 | |
| G-57 | Specialists point at `acceptance_criteria_coverage`; pass three JSON fields | PASS | Author `:15`; extractor `:18`; writer path; rows template | |
| G-58 | GxP checker accepts shared values incl. pending; `install()` in-process only; shared layout unchanged | **FAIL** | `.claude/scripts/claude_gxp_validation.py` is imported only by `.claude/scripts/ado_user_story_csv.py:31` and `.claude/scripts/validate-user-story-csv.py:38`. No command, agent, skill, rule, or config invokes `.claude/scripts/*` (grep). Commands call root `scripts/ado_user_story_csv.py` and `scripts/validate-user-story-csv.py`. Unit test passes (`python .claude/scripts/test_claude_gxp_validation.py`: "claude gxp validation tests OK") | Premise wrong: shared `gxp_impact_findings` (`scripts/ado_user_story_csv_layout.py:1165-1187`) rejects blank value; empirically confirmed. Shared layout is unmodified |
| G-59 | ADO test-case link | PASS | See G-05 | |
| G-60 | Confirm steps and reference files | PASS | See G-04, G-16 | |
| G-61 | Artifact directories and scaffold mkdir | PASS | `hooks/scaffold-from-command.mjs:24,27,30`; `hooks/README.md` | |
| G-62 | Orchestrator stop and `feature_source: feature_bpm`; duplicate SOW steps removed | PASS WITH GAPS | `one SOW topic` and `feature_source: sow_json` absent; command and skill cleaned | Residual SOW per-row text in `business-analyst-agent.md:74` and `plan-act-validate-refine-loop.md:48` |
| G-63 | Rules 07, 11 rewritten; rule 09 keeps Open Question paragraph | PASS | `rules/07`, `rules/11`, `rules/09` (CLAUDE-loaded) | |
| G-64 | Rows and extraction templates keep Open DQ register view | PASS | `templates/msd-test-case-extraction-template.md` Open DQ section ("JSON wins") | |
| G-65 | GxP skill and classifier use `Pending question:`; no contradicting registration script | **FAIL** | Skill and classifier are correct (`skills/heartstream-gxp-impact/SKILL.md:54-70`; `agents/gxp-impact-classifier.md`). No `register_gxp_questions` anywhere outside `.pytest_cache`. **But** `.claude/scripts/gxp_reviewer_guidance.py:26` imports `open_questions`, and `python .claude/scripts/gxp_reviewer_guidance.py --help` fails with `ModuleNotFoundError: open_questions`. Its only caller is `.claude/scripts/e2e_gxp_validation_run.py:157`, which no command runs | The GxP-row section of the Reviewer Guidance is not produced by any runtime path |
| G-66 | No `model-routing.yaml` | PASS | Absent; agents carry `model:` frontmatter | Intentional |
| G-67 | Hooks README names Claude events and three guards | PASS | `hooks/README.md` (UserPromptSubmit, Stop, SubagentStop, PreToolUse, PostToolUse) | |
| G-68 | Commands README lists seven commands | PASS | `commands/README.md` table (7 rows) | |
| G-69 | Rules 13, 17, 31 present as `.md`; skills exist; not `alwaysApply` | PASS | `rules/13`, `17`, `31`; `skills/rule-13-…`, `rule-17-…`, `rule-31-…` | Skills are referenced nowhere in the repo; loaded only by description (see Dead Assets) |
| G-70 | No `cursor-factory-governance.md`; `CLAUDE.md` is the entry | PASS WITH GAPS | Absent. **But** `.claude/README.md:1,3` is titled "Cursor drop-in (core)" and links `rules/cursor-factory-governance.md` (dead link) | |
| G-71 | No `hooks.json`; `settings.json` is the manifest | PASS | `.claude/hooks/hooks.json` absent | |
| G-72 | Cursor plan file not migrated | PASS | `.claude/plans` absent | |
| G-73 | Claude execution mode section on ported commands | PASS | "Claude execution mode" in `generate-user-stories-from-transcript.md:12`, `generate-test-cases-from-user-stories.md:12`, `execute-test-steps-playwright.md`; `CLAUDE.md` `## Execution` | |
| G-74 | Fit Gap is Fit or Gap; no Partial Fit | PASS | `agents/fit-gap-classifier.md` description; grep: "Partial Fit" absent from `.claude` | |

Totals: PASS 60, PASS WITH GAPS 9 (G-03, G-04, G-06, G-07, G-19, G-31, G-39, G-62, G-70), FAIL 5 (G-11, G-12, G-55, G-58, G-65).

# False Positive Closures

These are claims the report or the gap-closure matrix present as closed that the files do not support.

1. **G-11 (Open Question display, exit 3, resolution log).** The script the closure depends on is missing. `package_approval.py` has no exit 3 and no displayed-row check. The matrix row "Open Question display ... CLOSED" (`claude-parity-gap-closure-matrix.md:68`) is false. The report's verification (`claude-parity-remediation-report.md:102`) grepped the command text for `open_questions.py show` and did not check that the file exists or runs.
2. **G-58 (Claude shape checker accepts pending before the gate).** The checker exists and its test passes, but nothing on a runtime path calls it. The premise that the shared layout already accepts a blank plus pending is false (`scripts/ado_user_story_csv_layout.py:1176`).
3. **G-65 (reviewer guidance updated to GxP rows).** `.claude/scripts/gxp_reviewer_guidance.py` cannot import. It has no runtime caller.
4. **G-12 / G-62 (duplicate SOW instructions removed).** Removed from the command and the user-story skill. Still present in `business-analyst-agent.md:74` and `plan-act-validate-refine-loop.md:48`.
5. **G-55 (all behavior rows implemented).** Depends on the four items above.
6. **G-06 (GxP checker part of the gate).** Only the gate call is implemented. The checker part is not wired.
7. **G-03 (specialists load `acceptance_criteria_coverage`).** Only the author loads it. The extractor and compliance validator rely on the shared script.
8. **G-70 (`CLAUDE.md` is the Claude entry; no Cursor governance copy).** `.claude/README.md` still names the Cursor governance file as part of its load.
9. **Report's verification audit.** Its "Verification audit" section lists string presence and one test run. It never executes a referenced script or traces a command end to end, which is why items 1–4 passed.

# Partial Implementations

- **G-03** Acceptance-criteria coverage. The author loads the section; the extractor and validator do not name it. The enforcement lives in the shared validator.
- **G-04** Confirm steps. The improviser, expander, and references are in place. The settled-capture directories named in `config.yaml` do not exist, so the first source is inert. `expander.md:25` still cites a missing CRM cases file (conditional).
- **G-06** GxP. The gate is wired. The Claude checker and reviewer-guidance module are not on a runtime path.
- **G-07** Split directories. Config, commands, and scaffold are correct. Legacy keys `user_stories_dir: artifacts/user-stories/` and `user_stories_csv` remain (no consumer). `transcript-analyzer.md:24` writes a flat intake-notes path.
- **G-19** One-step case and no floor. Behavior is right on the command, test-agent, and author. `plan-as-input-protocol.md:24` keeps `e2e_below_floor` as a condition id, and `:51` names `min_steps_positive` as a slice condition for other commands.
- **G-31** Settled capture. Configured and documented; the directories are absent.
- **G-34** Rulebook template. The acceptance-criteria section matches. The `grouping:` stub in the template (lines 33–34) does not carry the locator statement that the live rulebook has.
- **G-39** Orchestrator and config are correct; the transcript run still reads contrary text in `business-analyst-agent.md:74`.
- **G-62** Same residual as G-12.
- **G-70** `CLAUDE.md` is the entry, but `.claude/README.md` still links the removed Cursor governance file.

# Missing Implementations

1. **`scripts/open_questions.py`** with `show`, `resolve`, and `audit` subcommands. Required by `commands/generate-user-stories-from-transcript.md:152`, `agents/orchestrator-agent.md:22`, `rules/09-agent-orchestration.md`, and `rules/10-audit-trail.md` (Open Question Resolution Log). No file, no test. Only a `.pyc` remains.
2. **Displayed-row gate in `scripts/package_approval.py`** (exit 3 when an open row was not shown). Not present. `main()` (lines 228–251) exits 0, 1, or 2 only.
3. **A runtime caller for the Claude GxP checker or the GxP reviewer section.** `.claude/scripts/*` has no caller on any command path. `gxp_reviewer_guidance.py` cannot import `open_questions`.
4. **Settled-capture input** for Finance and Operations and CRM (`artifacts/intake/.pipeline/fno-tour-pages/`, `crm-tour-pages/`). Configured, not produced. This is data, not code, so it is recorded as a gap rather than a failure of the skill.

# Contradictions

1. **SOW catalog.** `agents/business-analyst-agent.md:74` says extract the feature BPM file as "the only Feature catalog (not `SOW.json`…)" and in the same paragraph "transcript-story-extractor — one pass per `SOW.json` row", "map each User Story … `SOW.json`". Contradicts rule 32, the command (line 144), the orchestrator (line 104), and the config. `templates/plan-act-validate-refine-loop.md:48` says "map to `SOW.json`". Both are read as procedure on the transcript run.
2. **Two validators disagree on GxP blank.** The Claude checker (`.claude/scripts/claude_gxp_validation.py`) accepts a blank with `Pending question:`. The shared layout (`scripts/ado_user_story_csv_layout.py:1176`) rejects it. The runtime uses the shared one. The gate runs before the CSV, so the outcome is safe, but the two files state opposite rules.
3. **Two scope allowlists.** `.claude/scope.yaml` (read by the prompts, "honor `.claude/scope.yaml`") and `.claude/hooks/scope.json` (read by `scope-guard.mjs:51`). Same write globs; `scope.json` denies `.cursor/**` (lines 37, 59) where `scope.yaml` denies `.claude/**`. The enforcing copy carries the Cursor deny set.
4. **Open-question tooling.** Commands and rules require `scripts/open_questions.py`. The file does not exist. `scripts/package_approval.py` does not implement the exit-3 display rule the same documents describe. The documents describe behavior the runtime cannot produce.
5. **GxP retired text.** `.claude/scripts/validate-user-story-csv.py:6` documents a `Requires Validation` row, and `.claude/scripts/e2e_gxp_validation_run.py:133` says "expected to reject Requires Validation". Both are retired values; both scripts are unused.
6. **Retired floor language.** `templates/plan-as-input-protocol.md:51` names `min_steps_positive` as a slice condition for other commands. `templates/open-dq-register.schema.json:73` keeps `e2e_below_floor` in the enum. The Claude test-case command says that condition is not raised. Not an active runtime failure, but a second model is still written down.
7. **Cursor framing.** `.claude/README.md:1,3` is titled "Cursor drop-in (core)", refers to a `subagents/` folder that does not exist in `.claude/`, and links a removed Cursor governance file.
8. **Dangling references.** Seven agent banners and `agents/README.md` say "see `CLAUDE.md` section 3". `CLAUDE.md` has no numbered sections (headings are Execution, Gates, Hooks, Always-on rules).
9. **Config and pipeline lists.** `config.yaml` `pipeline.commands` lists six commands and omits `execute-test-steps-playwright`. `commands/README.md` and `PIPELINE.md` list seven.
10. **Legacy business-analyst text.** `agents/business-analyst-agent.md` describes "INVEST techno-functional story pack", "`/ingest-figma-sketch` + frontend-agent", and "former ux-agent". None of those commands or agents exist in this factory.
11. **Expander stale path.** `agents/playwright-step-expander.md:25` references `artifacts/intake/2026-10-27-playwright-crm-cases.md`, which is absent.
12. **Legitimate SOW use to confirm.** `/generate-html-for-user-stories` still takes `sow_json` (`config.yaml` `user_story_source_analysis`, command line 54, `templates/plan-as-input-protocol.md:16`, `skills/user-story-source-traceability/SKILL.md:19,56`, `EXECUTION-OPTIONS.md:12`). That is a different command from the transcript Feature catalog, so it is not a G-12 violation. It should be confirmed as intended, because rule 32's "don't load SOW.json" is written for the transcript command only.

# Dead Assets

Unreferenced outside their own file (checked by grep across `.claude/`, `CLAUDE.md`, `scripts/*.py`):

- **Agents:** `agents/bdd-scenario-expander.md`, `agents/tc-completeness-validator.md`, `agents/work-item-reference-matcher.md`. No command, primary, or specialist names them.
- **Retired agent kept as tombstone:** `agents/msd-test-case-business-process-author.md`. Intentional per the report; dead in practice.
- **Rules:** `rules/23-test-generation.md` (Java and JUnit instructions; the checkout has no Java tree, per CLAUDE.md) and `rules/heartstream-csv-governance.md` (not `alwaysApply`, not imported, not named by a command).
- **Skills loaded only by description:** `skills/rule-13-business-analysis-invest/`, `skills/rule-17-test-results-logging/`, `skills/rule-31-untrusted-intake/`. No repo reference; the `.md` rule files are the counterparts the report describes.
- **Templates named only in `templates/README.md`:** `bdd-test-case-template.md`, `ooda-self-heal-loop.md`, `test-matrix-template.md`, `test-package-review-template.md`, `ado-user-story-rows-json-template.md`. (`workshop-prerequisite-knowledge-base-template.md` is referenced by the command and is not dead.)
- **`.claude/scripts/` (no command invokes any of it):** `validate-user-story-csv.py`, `ado_user_story_csv.py`, `claude_gxp_validation.py`, `gxp_reviewer_guidance.py`, `e2e_gxp_validation_run.py`. The only consumers are each other and the Claude unit test. The Claude unit test passes.
- **Bytecode:** `.claude/scripts/__pycache__/claude_gxp_validation.cpython-313.pyc`; `scripts/__pycache__/open_questions.cpython-313.pyc` (source missing); `scripts/__pycache__/test_open_questions.cpython-313.pyc` (test source missing).
- **Duplicate governance:** `.claude/hooks/scope.json` duplicates `.claude/scope.yaml` and has drifted (see Contradictions 3).
- **Unused config keys:** `user_stories_dir`, `user_stories_csv`, `invest_scorecard_csv`, `e2e_test_results`, `application_summary_html`, and `pipeline.commands` have no consumer in `.claude/` or `scripts/`.

Stale Cursor references: `.claude/README.md` and `.claude/hooks/scope.json` (`.cursor/**`). The hooks README mentions Cursor on purpose, to say the Claude guards are not replaced.

Failing shared test, not part of the Claude scope: `python scripts/test_clarification_priority.py` exits 1 because a fixture `artifacts/intake/.pipeline/2026-10-19-pass-v2-ws-ce-05-notes.json` is missing. This affects the operator question ordering that the orchestrator uses, so it should be fixed or the fixture restored.

# Final Verdict

**FAIL.**

The factory is not at parity with the source analysis on the terms the report sets. Five findings fail: G-11 (the Open Question display, resolution, and audit path depends on a missing script, and the approval gate does not enforce the display), G-12 (SOW catalog instructions still contradict the transcript contract in two files the run reads), G-55 (the meta closure, which depends on the others), G-58 (the Claude GxP checker is not on any runtime path, and the report's premise about the shared layout is wrong), and G-65 (the GxP reviewer-guidance module cannot import and has no caller).

Nine findings pass with gaps, and sixty pass. The GxP gate, the story-level test-case model, the acceptance-criteria contract, the link and push rules, the split directories, the Playwright confirm-step path, the hook guards, and the classifier wording are implemented and wired.

To reach PASS, at minimum:

1. Add `scripts/open_questions.py` (`show`, `resolve`, `audit`) with tests, and make `scripts/package_approval.py` exit 3 when an open row was not displayed. Or remove those requirements from the command, orchestrator, rules 09 and 10, and the report, and state that the display is not enforced.
2. Remove the per-row `SOW.json` instructions from `agents/business-analyst-agent.md:74` and `templates/plan-act-validate-refine-loop.md:48`.
3. Either wire `.claude/scripts/claude_gxp_validation.py` into the runtime path or delete it. Fix or delete `gxp_reviewer_guidance.py` and `e2e_gxp_validation_run.py`. Correct the report's claim about the shared layout (`ado_user_story_csv_layout.py:1176` rejects blank pending).
4. Reconcile `.claude/hooks/scope.json` with `.claude/scope.yaml`, or generate one from the other. Remove the `.cursor/**` denies.
5. Fix the dead link in `.claude/README.md`, the "section 3" references, the stale `pipeline.commands` list, and the legacy config keys. Retire or delete the dead assets listed above.
6. Correct the gap-closure matrix (G-11, G-12, G-55, G-58, G-65) and the report's verification audit so they state what was executed, not only what was grepped.
7. Restore the missing fixture for `scripts/test_clarification_priority.py`, or mark it as a known environment failure.
8. After 1–3, run `/generate-user-stories-from-transcript` once on a fixture and `/generate-test-cases-from-user-stories` once on a fixture, and record the outputs. Neither has been run in this audit.
