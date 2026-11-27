# Agent Audit — test-agent — execute-playwright-steps

| Field | Value |
|-------|-------|
| **Date** | 2026-10-28 |
| **Mode** | `execute-playwright-steps` (author + pending execute) |
| **Iteration** | 1 of 3 |

## What

Playwright steps for 27 MSD register cases. Public file: `artifacts/intake/2026-10-28-playwright-execution-steps.md`.

## Summary

| Metric | Count |
|--------|------:|
| Test cases | 27 |
| Grounded (CRM sitemap) | 1 (TC06-P01) |
| Open DQ | 26 |

## Grounded case

**TC06-P01** — Sales Hub **Accounts** (All Accounts, **B2B Default Customer**), **Installed Bases**, **Orders** (**My Orders** grid columns per sitemap skill).

## Open DQ drivers

Customer Insights, Customer Insights Journeys, eDMR, MediaValet, Amazon, TrustArc, and unmapped Dynamics marketing library paths (no sitemap in skill).

## Validation

- Intake safety on steps markdown: PASS
- Step validator: PASS (authoring)
- Execution answer: **Yes** (2026-10-28)

## Execution outcome

| Case | Status |
|------|--------|
| TC06-P01 | **Fail** (Installed Bases sitemap not available; Accounts + Orders checks passed) |
| Open DQ (26) | Not Run |

Results: `artifacts/intake/2026-10-28-playwright-execution-results.md`
