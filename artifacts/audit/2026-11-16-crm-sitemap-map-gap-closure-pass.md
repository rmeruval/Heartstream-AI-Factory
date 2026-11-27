# CRM sitemap gap-closure pass — 2026-11-16

## What

Second signed-in browser tour of HeartStream workshop CRM (`heartstreamworkshop.crm.dynamics.com`) to close rows in `artifacts/intake/2026-11-16-crm-sitemap-gaps.xlsx`, update `.cursor/skills/crm-sitemap-map/SKILL.md`, and sync `artifacts/intake/mapping-gaps.xlsx` CRM sitemap rows.

## Why

Playwright step authoring needs observed view names, column headers, row counts, and create paths. Gap list from the 2026-11-16 CRM sitemap pass needed verification or blocker documentation.

## How

- Loaded skill and gap workbook; toured Sales Hub (`ee7be923-bc99-f111-b8da-7ced8d70f0f9`) and Customer Service Hub (`a9bea9a8-a199-f111-b8da-7ced8d70f0f9`) via sitemap and direct `pagetype=entitylist` URLs.
- Operator policy: **New**, **New Case**, **Save** allowed; prefix **HS-MAP-20261116** — this pass created no durable dummies (no save attempted except where prior pass already documented Product Categories Dual Write).
- Updated SKILL main sections for Contacts, Leads, Opportunities, Knowledge Articles, Facilities/Equipment; appended **Gap-closure pass 2026-11-16** under **Opened 2026-11-16**.
- Rewrote gap workbook (intake + repo root copy) with 11 remaining rows; removed 7 closed rows from `mapping-gaps.xlsx` CRM sitemap entries.

## Validation

| Check | Result |
|-------|--------|
| Sales Hub Contacts columns + counts | PASS — My Active 0; All Contacts 170 |
| Sales Hub Leads columns + All Leads count | PASS — Read Only Grid; All Leads 21 |
| Sales Hub Opportunities row counts | PASS — My Open 0; All Opportunities 24 |
| CS Knowledge Articles All Articles | PASS — view switches; Rows 31 |
| Facilities/Equipment row count | PASS — Rows 0 |
| Price List Items New path | FAIL — no grid New; global quick create excludes PLI |
| Product Categories save | FAIL — Dual Write (prior pass; not re-saved) |
| Customer Insights in Published Apps | FAIL — absent (24 apps) |
| Dummy HS-MAP cleanup this pass | N/A — no creates |

## Workflow status

COMPLETE

## Manual Effort Summary

One browser gap-closure tour; no human gates.

## Workflow Metrics Summary

See `artifacts/metrics/` if hook-closed for this command thread.

## Open Items

Remaining gaps: Sales Research Agent (canvas only), Price List Items, Product Categories, Forecasts, Personal settings, Help and Support (Sales + CS), Social Profiles, Email templates, Knowledge Search, Customer Insights.

## Next command

None required for sitemap mapping; use updated SKILL for `/generate-test-cases-from-user-stories` PS step naming where CRM grids are in scope.