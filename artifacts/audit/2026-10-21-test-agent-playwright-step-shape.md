# Agent Audit — test-agent — Playwright record-level steps

> No secrets, credentials, or PHI/PII.

| Field | Value |
|-------|-------|
| **Date** | 2026-10-21 |
| **Command / Agent** | test-agent step-shape update |
| **Iteration** | 1 of 3 |
| **Validation** | PASS, critical 0 |

## What

- Stated the record-level open-and-confirm shape, and kept the actor in Step Owner, in the MSD rulebook, command, skill, test-agent, extractor, business-process author, rulebook template, and `msd-test-execution.md`.
- Wrote a new author file, rows JSON, and workbook. Left `artifacts/intake/.pipeline/2026-10-21-author-cases.py` and `artifacts/intake/2026-10-21-msd-e2e-test-cases.xlsx` unchanged.
- Did not push to Azure DevOps.

## Why

Playwright needs a step it can run on MSD365: open the cited app, open the area the story names for the cited record, and confirm the expected result. The actor stays in Step Owner. The operator asked for a new file rather than a rewrite of the existing workbook.

## How

Each of the 60 cases keeps its id, owner, application, test data, expected result, and preconditions. Only the detailed step text changed. A button is named only where the story already names it (the TrustArc opt-in click). Blank Test Data points at the record in Preconditions. A QR scan stays the cited condition. The browser action is open and confirm.

## Validation

| Check | Result | Evidence |
|-------|--------|----------|
| Author coherence and distinct outcome | Pass | `2026-10-21-author-cases-playwright.py` wrote 60 cases |
| Workbook validator | Pass | `artifacts/intake/2026-10-21-msd-test-case-validation-playwright.json`, critical 0 |
| ADO push | Skipped | Operator instruction |
| Earlier workbook | Unchanged | New paths use the `-playwright` suffix |

## Open Items

- Blank Test Data cannot be searched until a person supplies the record.
- Selectors are not in the workbook. A person checks them before an unattended spec.
- This run does not add a Playwright project, a login fixture, or specs.

## Next command

None. The new workbook is ready for review. Do not push it to Azure DevOps.
