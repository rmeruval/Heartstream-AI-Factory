# MSD test-case extraction — US-103823 Monitor financial performance

| Field | Value |
|-------|-------|
| Date | 2026-12-23 |
| Command | /generate-test-cases-from-user-stories |
| Input | sources/workbooks/US-103823_Monitor financial performance.xlsx |
| Stories | 1 |
| Workflow status | BLOCKED |

## What

- Intake-safety on the working CSV exited 0.
- `extract-stories` wrote one User Story, id 103823, title Monitor financial performance.
- Area Path is blank. Application profile resolve exited 2 with `missing_application`.
- Design-document resolve left the story unmatched because no application was cited.
- Requirement layer `prepare` and `generation-gate` exited 2. Open withholding gaps: GAP-001, GAP-002, GAP-003.
- requirement-gap-analyzer confirmed the three evidence quotes as verbatim.
- No case JSON and no public workbook were written.

## Source

- Locator: `US-103823_Monitor financial performance.xlsx#row-2`
- Description: Management reporting of cost and revenue after allocation
- Acceptance criteria: five cited items on that row

## Open gaps

| Gap | Kind | Blocking | Evidence |
|-----|------|----------|----------|
| GAP-001 | unsettled_scope | true | Actual vs prior period (and budget when the Budgeting feature is in scope) comparisons are available. |
| GAP-002 | missing_security | true | Reports are available in Financial reporting and Power BI with role-based access. |
| GAP-003 | example_only_list | true | Key KPIs (e.g., gross margin %, subscription vs device revenue) are agreed with Heartstream Finance and included. |

## Behavior provenance

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| US-103823 | Monitor financial performance | sources/workbooks/US-103823_Monitor financial performance.xlsx | row-2 | explicit |
