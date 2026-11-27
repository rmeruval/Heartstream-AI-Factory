# Agent Audit - /generate-test-cases-from-user-stories - marketing v2

> Aligns with `docs/harness/progress.md`. No secrets, credentials, or PHI/PII.

| Field | Value |
|-------|-------|
| **Date** | 2026-10-22 |
| **Command / Agent** | `/generate-test-cases-from-user-stories` via orchestrator-agent, test-agent mode `from-user-story-excel` |
| **Iteration** | 2 of 3 (iteration 1 validator FAIL, 1 critical; iteration 2 PASS) |
| **Validation** | `validate-msd-test-case-xlsx.py` PASS, 0 critical. 69 cases, 224 steps, 6 scenarios. |

## What
Public output (v2):
- `artifacts/intake/2026-10-22-msd-e2e-test-cases-v2.xlsx`

Internal (v2):
- `artifacts/intake/2026-10-22-msd-source-stories-v2.json`
- `artifacts/intake/2026-10-22-msd-test-case-rows-v2.json`
- `artifacts/intake/2026-10-22-msd-test-case-extraction-v2.md`
- `artifacts/intake/2026-10-22-msd-test-case-validation-v2.json`
- `artifacts/intake/.pipeline/2026-10-22-msd-test-cases-working-v2.csv`
- `artifacts/intake/.pipeline/2026-10-22-v2-user-stories-intake-scan.csv`
- `artifacts/intake/.pipeline/2026-10-22-v2-stories-readable.txt`
- Authoring modules `2026-10-22-v2-author-common.py`, `-g1.py` to `-g6.py`, and `2026-10-22-v2-build-rows.py` under `artifacts/intake/.pipeline/`

No existing file was modified or overwritten.

## Why
Operator ran `/generate-test-cases-from-user-stories` on `artifacts/intake/2026-10-20-user-stories-from-transcript.xlsx`, asked for every process as v2, no reference to earlier author files, and no ADO push. The `-v2` suffix resolves the output-path gate as **new**.

## How
- Orchestrator routed to test-agent `from-user-story-excel`. Rulebook `docs/intake/msd-test-case-rulebook.yaml` and `docs/intake/user-story-csv-rulebook.yaml` loaded; execution-plan workbook not read.
- Intake-safety: xlsx converted to CSV, `scripts/intake-safety-scan.py` exit 0 (0 injection, 0 PII).
- Output-path gate on the five v2 paths: CLEAR.
- `msd_test_case_xlsx.py extract-stories`: 47 stories, 6 groups. Enrich skipped (no consultant, clarification, KB or transcript supplied).
- Business-process plan, case authoring and precondition alignment were done in one pass from the 47 stories. Every case is hand-authored in the v2 modules. No earlier author script, rows JSON or workbook was opened. Canonical catalog read for flow matching (see extraction notes).
- `msd_test_case_xlsx.py write` produced the workbook. Validator run with `--cases-json`.
- Reflect (iteration 2): TC03-N02 expected results overlapped TC03-P03. Reworded, PASS. Then wording-only edits so no step names its own Step Owner; PASS re-confirmed.
- `scripts/test_msd_test_case_xlsx_layout.py` PASS.
- ADO push step skipped by operator instruction.

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Inputs complete | PASS | 47 stories, header bind OK, locators present |
| Intake-safety | PASS (exit 0) | `.pipeline/2026-10-22-v2-user-stories-intake-scan.csv` |
| Output-path gate | CLEAR | five v2 paths |
| DoD: validator | PASS, 0 critical | `artifacts/intake/2026-10-22-msd-test-case-validation-v2.json` |
| Precondition coherence | PASS | inside validator |
| Distinct outcomes | PASS after iteration 2 | inside validator |
| Min steps for positive cases | PASS (smallest positive case has 3) | rows JSON |
| Generic denylist phrases | none found | scan of rows JSON |
| Step Owner named in own step | 0 | per-step scan |
| Status / Actual Result / Defect ID | Not Run / empty / empty | writer defaults |
| Scope allowlist | PASS | new files only under `artifacts/` |

## Behavior provenance
Per-case rows (69) are in `artifacts/intake/2026-10-22-msd-test-case-extraction-v2.md`, each with locator `2026-10-20-user-stories-from-transcript.xlsx#row-N` or `#row-N/AC-k`. Confidence: explicit unless listed as derived under `DQ-MSDTC-DERIVED`.

## Open items
- DQ-MSDTC-FLOW-01/02/03/05/06: canonical flow match is partial (FLOW-01) or absent. Scenarios 2 and 3 authored from the stories only because flows tie or none match.
- DQ-MSDTC-EXC-04: Scenario 4 has no exception case (no constraint evidence).
- ASSUMPTION-MSDTC-APP-G5, ASSUMPTION-MSDTC-APP-G6: `Microsoft Dynamics` used where the story cites no app. Pending approval, non-blocking.
- DQ-MSDTC-FUTURE-52, DQ-MSDTC-SEG-13, DQ-MSDTC-PERF-16, DQ-MSDTC-APPROVER-47, DQ-MSDTC-STOCK-53, DQ-MSDTC-OVERLAP-24-33, DQ-MSDTC-DERIVED: details in the extraction notes.
- Tooling defect: `strip_numbering_prefix` leaves a leading `- ` on `70 - ...` names. The v2 builder removes it. The rulebook and layout script were not changed.
- Priority is `High` on every case (rulebook default); no story states a severity, so there are 0 Critical steps.
- ADO push not run. `ADO_Token` was not touched.

## Next command
Review `artifacts/intake/2026-10-22-msd-e2e-test-cases-v2.xlsx`.

**Output path:** `artifacts/audit/2026-10-22-generate-test-cases-from-user-stories-marketing-v2.md`
