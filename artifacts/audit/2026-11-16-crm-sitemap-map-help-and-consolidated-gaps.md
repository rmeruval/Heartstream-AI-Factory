# CRM Help pass and consolidated mapping gaps — 2026-11-16

## What

Browser follow-up on HeartStream CRM Help and Support and Personal settings areas; update `.cursor/skills/crm-sitemap-map/SKILL.md`; consolidate all mapping gaps into `artifacts/intake/mapping-gaps.xlsx`; retire separate `2026-11-16-crm-sitemap-gaps.xlsx` copies.

## Why

Playwright step naming needs observed Help area labels and whether in-app navigation works. One workbook is the single source of truth for F&O and CRM mapping gaps.

## How

- **Sales Hub** (`ee7be923-bc99-f111-b8da-7ced8d70f0f9`): **Help and Support** area sitemap **Resources**, **Help Center**, **Dynamics 365 Community**, **Submit an Idea**. **Help Center** opened new tab Microsoft Learn (`Dynamics 365 Sales documentation`). In-app pane stayed on prior content for **Resources**. **Personal settings** area: sitemap **Insights** (and siblings); **Insights** loaded **Manage insight cards** grid (title **Sales Insights settings - Assistant - Insight cards**).
- **Customer Service Hub** (`a9bea9a8-a199-f111-b8da-7ced8d70f0f9`): **Help and Support** area present; sitemap **Resources**, **Help Center**, **Community**, **Ideas**, **Support**, **Learning Path**, **Content Library** (labels differ from Sales Hub). Pane stayed **Tier 1 Dashboard** until external help (not fully toured).
- Updated SKILL **Personal settings**, **Help and Support**, and **Customer Service Hub — Help and Support** sections; gap-closure list adjusted to point at `mapping-gaps.xlsx` only.
- Ran `scripts/consolidate_mapping_gaps_2026_11_16.py`: merged F&O rows, dropped stale CRM rows superseded by 2026-11-16 mapping, deduped by module text, sorted F&O modules then CRM apps.
- Deleted `2026-11-16-crm-sitemap-gaps.xlsx` (repo root) and `artifacts/intake/2026-11-16-crm-sitemap-gaps.xlsx`.

## Validation

| Check | Result |
|-------|--------|
| Sales Help sitemap labels | PASS |
| Sales Help Center external tab | PASS — learn.microsoft.com sales docs |
| Sales Help in-app pane switch | PARTIAL — Resources did not replace pane in-tab |
| Sales Personal settings Insight cards | PASS — grid columns and commands recorded |
| CS Help area and sitemap | PASS — seven leaves; pane stuck on dashboard |
| Single workbook | PASS — `artifacts/intake/mapping-gaps.xlsx` only |

## Workflow status

COMPLETE

## Manual Effort Summary

One browser Help/Personal settings pass; no human gates.

## Workflow Metrics Summary

Not hook-closed for this ad-hoc task.

## Open Items

Eight CRM gap rows remain in `artifacts/intake/mapping-gaps.xlsx` (Research Agent, Price List Items, Product Categories, Forecasts, Social Profiles, Email templates, Knowledge Search, Customer Insights).

## Next command

None required; use updated SKILL and `artifacts/intake/mapping-gaps.xlsx` for PS step scope.