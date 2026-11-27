# Claude parity independent audit: rerun

Date: 2026-11-15. Compares against `artifacts/evaluation/claude-parity-independent-audit.md` (2026-11-14, verdict FAIL). Changes are described in `artifacts/evaluation/claude-parity-remediation-delta-report.md`.

Scope of this rerun: the five previous FAIL findings, and every finding whose evidence changed in this remediation. The other 65 findings keep their 2026-11-14 verdict. Their files were not edited in this delta, and I did not re-verify them line by line.

## Re-audited findings

| ID | Previous | Now | Evidence |
|---|---|---|---|
| G-11 Open Question display | FAIL | **PASS** | `scripts/open_questions.py` exists with `show`, `resolve`, `audit`; `package_approval.py` returns 3 before writing anything when a row was not displayed; command and orchestrator text match the script's arguments; `scripts/test_open_questions.py` OK; E2E steps 4–11 pass (`artifacts/evaluation` delta report, section "E2E") |
| G-12 SOW catalog | FAIL | **PASS** | Business-analyst agent, plan-act template, extractor, workshop validator, command ledger line, mapping skill, and writer wording changed to the feature BPM file. Grep of transcript-path files returns only negations. Config `feature_source: feature_bpm`, `sow_json: null` under `work_item_mapping` |
| G-55 Meta closure | FAIL | **PASS WITH GAPS** | The five FAILs are closed, but eight findings remain PASS WITH GAPS (see list below). Not marked CLOSED |
| G-58 GxP checker runtime | FAIL | **CLOSED** (stricter Claude contract approved; see `final-parity-hardening-review.md`) | Commands now call `.claude/scripts/ado_user_story_csv.py write` and `.claude/scripts/validate-user-story-csv.py --register <run register>`. Runtime checks: pending without gate row → exit 1; retired value → exit 1; E2E writer and validator exit 0. Gap: the source report says the checker should accept a blank with a pending reason before the gate. It does so only when the gate has opened the row. Shared layout still rejects blank, so the two validators differ on purpose |
| G-65 GxP reviewer guidance | FAIL | **PASS** | Import resolves; command invokes the script after `package_approval.py`; fixture runs exit 0 with the expected section or "No open GxP validation rows." |

## Impacted findings (evidence changed)

| ID | Previous | Now | Why |
|---|---|---|---|
| G-06 GxP gate and checker | PASS WITH GAPS | **PASS** | Checker wired into the command; pending check added; reviewer section called |
| G-25 Approval question lists ids and Feature | PASS | PASS | The question now also carries a table of every register row. The id and Feature lines are unchanged |
| G-39 Missing slide 2 table, config and orchestrator | PASS WITH GAPS | **PASS** | Residual SOW instructions in business analyst and plan-act template removed |
| G-62 Orchestrator stop, `feature_source` | PASS WITH GAPS | **PASS** | Same residual, removed |

## Totals

Across all 74 findings:

| Verdict | 2026-11-14 | Now |
|---|---|---|
| PASS | 60 | **66** |
| PASS WITH GAPS | 9 | **8** |
| FAIL | 5 | **0** |

Movements: FAIL → PASS: G-11, G-12, G-65. FAIL → PASS WITH GAPS: G-55, G-58. PASS WITH GAPS → PASS: G-06, G-39, G-62.

### The eight PASS WITH GAPS

1. **G-03** Acceptance-criteria coverage. Only the user-story author names the rulebook section; the extractor and compliance validator rely on the shared validator.
2. **G-04** Confirm steps. The settled-capture directories named in `config.yaml` do not exist, so the improviser's first source is inert on this checkout. `expander.md` cites a missing CRM cases file (conditional).
3. **G-07** Split directories. Legacy config keys still point at `artifacts/user-stories/` (unused). `transcript-analyzer.md` writes a flat intake-notes path.
4. **G-19** One-step case and no floor. Behavior is right. The protocol still names `e2e_below_floor` (kept as a condition id) and `min_steps_positive` (slice condition for other commands). `open-dq-register.schema.json` keeps the enum value.
5. **G-31** Settled capture. Configured; directories absent.
6. **G-55** Meta closure (see above).
7. **G-58** GxP checker (see above).
8. **G-70** Cursor governance. `.claude/README.md` still titled "Cursor drop-in" and links a removed Cursor governance file.

## Known issues outside the five FAILs (not closed here)

- **Scope allowlists drift.** `.claude/hooks/scope.json`, read by `scope-guard.mjs`, denies `.cursor/**`; `.claude/scope.yaml` denies `.claude/**`. Same write globs. Not changed in this delta.
- **Shared register discovery.** `scripts/validate-msd-test-case-xlsx.py` and `scripts/validate-user-story-csv.py` read every earlier run's register when `--register` is not given. The Claude commands now scope the check. The shared defaults are unchanged and affect Cursor.
- **`scripts/package_approval.py` is shared.** The display gate now applies to Cursor runs too. This is intended, but the Cursor documentation should be checked against it.
- **Pre-existing unit-test failures** (not caused by this delta): `test_business_reconciliation.py` and `test_clarification_priority.py` (missing fixtures); `test_push_user_stories_to_ado.py` (`compact_features` missing and reconcile decisions); `test_map_user_stories_to_work_items.py` (legacy mapper). `test_case_approval.py` and `test_execution_approval.py` are CLI scripts named like tests.
- **Test-case approval and push not verified end to end.** The link gate was verified. Approval and the Azure DevOps push were not run; the push would create work items and was not authorized.
- **Settled captures** are absent, so the Finance and Operations and CRM confirm-step sources are not exercised on real data.

## Final verdict

**PASS WITH GAPS.**

All five previous FAIL findings are closed with executable evidence. No finding is FAIL. Eight findings remain PASS WITH GAPS, and the gaps above are not closed. The verdict is not PASS because the shared scope and register defaults, the settled-capture inputs, and the GxP contract question (G-58) are still open.
