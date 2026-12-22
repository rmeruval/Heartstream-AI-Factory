# User Story Excel → user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Scan the User Story Excel before use (rule 31). Load `docs/intake/msd-test-case-rulebook.yaml` only — never the bootstrap execution-plan workbook.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `US-103823_Monitor financial performance.xlsx` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-12-22 |
| Intake safety | Converted CSV scanned CLEAN. FNO SDD extract flagged lines skipped; redacted extract used. |
| Worksheet name | Sheet1 |
| Area Path | blank |
| nearest_feature_title | blank |
| Application profile | Operator answered FNO. Finance / Finance and Operations. |
| Design index | FNO SDD matched: `artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt`. FDD unmatched (GAP-002). |
| Requirement layer | `generation-gate` CLEAR |
| Cases authored | 8 |
| Blocked shells | 8 |
| Partial cases | 1 (`TC-103823-007`) |
| N/A cases | 1 (`TC-103823-008`) |
| Recipe matches | 0 |
| Confidence | medium |

## Source stories (from user-story-excel-analyzer)

| Locator | Work Item Type | Title | Feature / Area Path | AC bullets | Confidence |
|---------|----------------|-------|---------------------|------------|------------|
| US-103823_Monitor financial performance.xlsx#row-2 | User Story | Monitor financial performance | Area Path blank; nearest_feature_title blank | 5 | explicit |

`extract-stories` returned 1 story and 1 group. Story id `103823`. `grouping_key` is the story locator. `business_process` is the story title. Description: Management reporting of cost and revenue after allocation.

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | US-103823_Monitor financial performance.xlsx | row-2 | No |
| Consultant story excel | none supplied | | |
| Clarification file(s) | `2026-12-22-cursor-clarification-register.json` (empty) | | |
| Workshop prerequisite KB | none supplied | | |
| Transcript | none supplied | | |
| SDD | `artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt` | 15.2.3, 15.1.3, 15.1.4, section 2.2, section 14, section 15 introduction | No |
| FDD | none attached (GAP-002) | | |
| Plan | `2026-12-22-msd-test-case-plan.json` | seven planned AC cases; N/A case 008 added for uncited SDD rules | No |
| Gap register | `2026-12-22-cursor-gap-register.json` | GAP-001 waived; GAP-002 open non-blocking | GAP-001 waived |
| Derived rules | `2026-12-22-cursor-derived-business-rules.json` | BR-001 through BR-035 not applied; none states a management-reporting outcome | |

## Story plan (user-story author)

| Scenario ID | User story locator | Story class | Title | Acceptance criteria covered | Positive case | Gap IDs | Consultant traceability |
|-------------|--------------------|-------------|-------|-----------------------------|---------------|---------|-------------------------|
| 1 | US-103823_Monitor financial performance.xlsx#row-2 | Report | Monitor financial performance | AC-103823-01 through AC-103823-05 | TC-103823-001, TC-103823-002, TC-103823-004, TC-103823-005, TC-103823-006, TC-103823-007 | GAP-001, GAP-002, GAP-103823-BUDGET, GAP-103823-KPI, GAP-103823-NEG, GAP-103823-EDGE | US, AC, SDD where cited. No OOB. No STD. |

## Cases authored

All eight cases are blocked shells. No FNO recipe trigger matched. The confirmed Finance page for each action is not recorded, so Step 1 keeps the story sentence. Each blocked expected result is a distinct sentence that starts with `To be confirmed`. Execution Status is `Blocked - Pending Clarification`. Financial reporting, Power BI, management P&L, and KPI navigation were not improvised. Security Role is Not Confirmed, Q-103823-01. Application / ISV is Finance and Operations. Area Path is blank. Test Data lists records only. No dummy value was written. TC-103823-008 cites SDD-derived rules that this story does not state.

| Test Case ID | Title | Path | AC | Blocked | Partial | Step Action kept from the story |
|--------------|-------|------|----|---------|---------|----------------------------------|
| TC-103823-001 | 103823-AC1 — Verify: Allocated revenue, cost, and margin appear by product, market, channel, and legal entity | Happy | AC-103823-01 | Yes | No | Management P&L reports show revenue, cost and margin after allocations by product, market, channel (direct/indirect/D2C) and legal entity. |
| TC-103823-002 | 103823-AC2 — Verify: Actual amounts compare with the prior period | Happy | AC-103823-02 | Yes | No | Actual vs prior period comparisons are available. |
| TC-103823-003 | 103823-AC2 — Verify: Budget comparison stays unsettled until Budgeting scope is confirmed | Conditional | AC-103823-02 | Yes | No | Actual vs budget comparisons are available when the Budgeting feature is in scope. |
| TC-103823-004 | 103823-AC3 — Verify: Reports can be opened in Financial reporting with role-based access | Happy | AC-103823-03 | Yes | No | Reports are available in Financial reporting with role-based access. |
| TC-103823-005 | 103823-AC3 — Verify: Reports can be opened in Power BI with role-based access | Happy | AC-103823-03 | Yes | No | Reports are available in Power BI with role-based access. |
| TC-103823-006 | 103823-AC4 — Verify: Closed-period reports refresh and show the period status used | Happy | AC-103823-04 | Yes | No | Reports refresh after each period close and show the period status used. |
| TC-103823-007 | 103823-AC5 — Verify: Stated KPI examples remain visible while the agreed list is unsettled | Happy | AC-103823-05 | Yes | Yes | Key KPIs, including gross margin % and subscription vs device revenue, are agreed with Heartstream Finance and included. |
| TC-103823-008 | 103823-N/A — Verify: SDD rules not stated by this story stay untested | N/A | none | Yes | No | Keep SDD rules that this story does not state out of the reporting outcomes. |

## Scenarios

| Scenario ID | User story title | Story locator | Positive Case | Exception Case | Notes |
|-------------|------------------|---------------|---------------|----------------|-------|
| 1 | Monitor financial performance | US-103823_Monitor financial performance.xlsx#row-2 | TC-103823-001, TC-103823-002, TC-103823-004, TC-103823-005, TC-103823-006, TC-103823-007 | TC-103823-003 | Budget branch is a blocked shell because Budgeting in-scope is unsettled. TC-103823-008 is N/A for SDD rules this story does not state. No cited failure path. |

## Source differences recorded

| ID | Higher source | Lower source | Resolution |
|----|---------------|--------------|------------|
| DIFF-001 | AC-103823-01 | SDD 15.2.3 Department and Cost Center | Story dimensions win. |
| DIFF-002 | AC-103823-03 | SDD 15.1.3 Power BI assumed, confirm in workshop | Story states Power BI. Case kept. |
| DIFF-003 | AC-103823-02 | SDD 15.2.3 prior-year columns | Story prior period wins. |
| DIFF-004 | AC-103823-02 | SDD section 14 in scope vs section 15 introduction out of scope | No side picked. Budget case blocked. |

## Recipe review

Library selected: `d365-fno-oob-recipes` by Application / ISV fallback after blank Area Path. Matcher ran 1102 FNO recipes against each story sentence and each planned action. Matches: none.

Not used, as the plan recorded: OOB-GL-PERIOD-STATUS-717, OOB-GL-CLOSE-SCHEDULE-VIEW-703, OOB-GL-TRIALDETAIL-RUN-610, Budgeting register recipes. Sitemap labels Financial period close workspace, Trial balance, Financial reports / Electronic reporting (where licensed), and Financial reporting integration (where present) are not a confirmed page for these actions.

STD-FIN-POSTING, STD-FIN-WORKFLOW, and STD-FIN-REQUIRED were not applied.

## Precondition alignment

Aligner pass: `msd-test-case-precondition-aligner`, iteration 1. Application profile: Finance and Operations. Each case keeps `1) Pretest Setup`, `2) Test Data`, and `3) Security Role`. Part 1 is the signed-in Finance and Operations session. Feature enablement is recorded only as cited: none on the happy-path cases; Budgeting is not treated as enabled on TC-103823-003. Part 2 lists records only. No dummy tester value was written. Part 3 stays Not Confirmed, Q-103823-01. Steps keep the story sentence. Step Expected stays `To be confirmed.` No Finance Modules step was added. `fno-sitemap-map` records Financial reports / Electronic reporting (where licensed), Financial reporting integration (where present), Financial period close workspace, and Budgeting Power BI. Those labels are not a confirmed page for Financial reporting, Power BI, management P&L, KPI, prior-period comparison, or report refresh after period close. Coherence findings: none.

| Test Case ID | Step 1 summary | Gap (if any) | Fix applied | Source locator |
|--------------|----------------|--------------|-------------|----------------|
| TC-103823-001 | Story sentence for allocated management P&L | oob_recipe_missing; page not confirmed; legal entity name unstated (GAP-103823-PRE-ENTITY) | Three pretest parts kept. Part 1: signed in to Finance and Operations. Part 2: posted cost and revenue after allocation; management P&L report content for a legal entity; product, market, and channel values including direct, indirect, and D2C. Part 3: Not Confirmed, Q-103823-01. Story sentence kept. No Modules step. | US-103823_Monitor financial performance.xlsx#row-2; AC-103823-01 |
| TC-103823-002 | Story sentence for prior-period comparison | oob_recipe_missing; page not confirmed; period names unstated (GAP-103823-PRE-PERIOD) | Three pretest parts kept. Part 2: posted actual cost and revenue after allocation for the current period and for the prior period. Story sentence kept. No comparison amount. | US-103823_Monitor financial performance.xlsx#row-2; AC-103823-02 |
| TC-103823-003 | Story sentence for budget comparison when Budgeting is in scope | budgeting_in_scope_unsettled; oob_recipe_missing | Three pretest parts kept. Part 1 records that Budgeting in-scope is not settled. Part 2: Not stated in the source. No budget record or figure. Story sentence kept. | US-103823_Monitor financial performance.xlsx#row-2; AC-103823-02 |
| TC-103823-004 | Story sentence for Financial reporting | oob_recipe_missing; page not confirmed | Three pretest parts kept. Part 2: management reports named by this story. Sitemap Financial reporting labels were not used as navigation. Story sentence kept. | US-103823_Monitor financial performance.xlsx#row-2; AC-103823-03 |
| TC-103823-005 | Story sentence for Power BI | oob_recipe_missing; page not confirmed | Three pretest parts kept. Part 2: management reports named by this story. Budgeting Power BI and Fixed asset Analytics were not used as navigation. Story sentence kept. | US-103823_Monitor financial performance.xlsx#row-2; AC-103823-03 |
| TC-103823-006 | Story sentence for refresh after period close | oob_recipe_missing; page not confirmed; period and period-status values unstated (GAP-103823-PRE-PERIOD) | Three pretest parts kept. Part 2: a financial period that has been closed; the period status used for that close; management reports for that period. No period-status value invented. Financial period close workspace was not used as the action page. Story sentence kept. | US-103823_Monitor financial performance.xlsx#row-2; AC-103823-04 |
| TC-103823-007 | Story sentence for stated KPI examples | agreed_kpi_list_unsettled; oob_recipe_missing | Three pretest parts kept. Part 2: management reports that can show gross margin % and subscription vs device revenue. No additional KPI invented. Partial blocked shell kept. Story sentence kept. | US-103823_Monitor financial performance.xlsx#row-2; AC-103823-05 |
| TC-103823-008 | Keep unstated SDD rules out of reporting outcomes | SDD rules not stated by this story | Three pretest parts kept. Requirement Not Supported by Supplied Source. Blocked shell. | artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt |

## Provenance table

| behavior_id | statement | source_path | source_locator | confidence |
|-------------|-----------|-------------|----------------|------------|
| US-103823 | Monitor financial performance | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2 | explicit |
| AC-103823-01 | Management P&L reports show revenue, cost and margin after allocations by product, market, channel (direct/indirect/D2C) and legal entity. | US-103823_Monitor financial performance.xlsx | AC-103823-01 | explicit |
| AC-103823-02 | Actual vs prior period (and budget when the Budgeting feature is in scope) comparisons are available. | US-103823_Monitor financial performance.xlsx | AC-103823-02 | explicit |
| AC-103823-03 | Reports are available in Financial reporting and Power BI with role-based access. | US-103823_Monitor financial performance.xlsx | AC-103823-03 | explicit |
| AC-103823-04 | Reports refresh after each period close and show the period status used. | US-103823_Monitor financial performance.xlsx | AC-103823-04 | explicit |
| AC-103823-05 | Key KPIs (e.g., gross margin %, subscription vs device revenue) are agreed with Heartstream Finance and included. | US-103823_Monitor financial performance.xlsx | AC-103823-05 | explicit |
| SDD-001-15.2.3 | P&L key dimensions Account, department, cost center; prior-year columns | artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt | 15.2.3 Profit and loss | explicit |
| SDD-001-15.1.3 | Financial reporting and Power BI roles; Power BI scope assumed | artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt | 15.1.3 Financial reporting and Power BI roles | explicit |
| SDD-001-15.1.4 | Report ownership, refresh frequency and reconciliation controls | artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt | 15.1.4 Ownership, refresh and reconciliation controls | explicit |
| TC-103823-001 | Allocated revenue, cost, and margin appear by product, market, channel, and legal entity | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-001 | explicit |
| TC-103823-002 | Actual amounts compare with the prior period | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-002 | explicit |
| TC-103823-003 | Budget comparison stays unsettled until Budgeting scope is confirmed | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-003 | explicit |
| TC-103823-004 | Reports can be opened in Financial reporting with role-based access | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-004 | explicit |
| TC-103823-005 | Reports can be opened in Power BI with role-based access | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-005 | explicit |
| TC-103823-006 | Closed-period reports refresh and show the period status used | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-006 | explicit |
| TC-103823-007 | Stated KPI examples remain visible while the agreed list is unsettled | US-103823_Monitor financial performance.xlsx | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-007 | explicit |
| TC-103823-008 | SDD rules not stated by this story stay untested | artifacts/intake/.pipeline/2026-12-22-fno-sdd.redacted.txt | US-103823_Monitor financial performance.xlsx#row-2#TC-103823-008 | derived |

## Unmatched exceptions

No exception case was authored. The story states reporting outcomes and does not state the failure path. Cited standard Finance posting, workflow, and required-field behavior does not apply. Report Negative and Edge slots are recorded as requirement gaps.

## Open DQ

Extractor returns these rows. Status is not set here. The existing register JSON wins if a table disagrees.

| ID | Condition | Blocking | Question |
|----|-----------|----------|----------|
| DQ-TC-103823-KPI-001 | uncited_term | false | Which key KPIs has Heartstream Finance agreed to include on the management reports for story 103823? The criterion names examples only: gross margin %, subscription vs device revenue. |
| DQ-TC-103823-BUDGET-001 | requirement_gap | false | Is the Budgeting feature in scope for story 103823, so that actual vs budget comparisons are available? |
| DQ-TC-103823-OOB-001 | oob_recipe_missing | false | No FNO recipe matches viewing management P&L reports for story 103823 AC-103823-01. Which confirmed click path should the tester use? |
| DQ-TC-103823-OOB-002 | oob_recipe_missing | false | No FNO recipe matches comparing actual results with the prior period for story 103823 AC-103823-02. Which confirmed click path should the tester use? |
| DQ-TC-103823-OOB-003 | oob_recipe_missing | false | No FNO recipe matches comparing actual results with budget for story 103823 AC-103823-02. Which confirmed click path should the tester use if Budgeting is in scope? |
| DQ-TC-103823-OOB-004 | oob_recipe_missing | false | No FNO recipe matches opening Financial reporting for story 103823 AC-103823-03. Which confirmed click path should the tester use? |
| DQ-TC-103823-OOB-005 | oob_recipe_missing | false | No FNO recipe matches opening Power BI for story 103823 AC-103823-03. Which confirmed click path should the tester use? |
| DQ-TC-103823-OOB-006 | oob_recipe_missing | false | No FNO recipe matches refreshing reports after period close and showing the period status used for story 103823 AC-103823-04. Which confirmed click path should the tester use? |
| DQ-TC-103823-OOB-007 | oob_recipe_missing | false | No FNO recipe matches viewing key KPIs on the management reports for story 103823 AC-103823-05. Which confirmed click path should the tester use? |
| DQ-TC-103823-EXC-001 | missing_exception_evidence | false | Story 103823 states reporting outcomes and does not state what the tester sees when a management report cannot be opened, refreshed, or compared. What does the business do when that reporting step fails? |
| DQ-TC-103823-FDD-001 | missing_optional_input | false | GAP-002 remains open and non-blocking. No functional design document in inputs/design/FNO/FDD matches story 103823. |

## Observe

Iteration 1. Eight cases written. Eight blocked. One partial. One N/A. Zero recipe matches. Precondition aligner kept three pretest parts on every case. No invented roles, KPI names beyond the story examples, budget figures, dummy tester values, failure messages, or Financial reporting / Power BI / management P&L / KPI navigation.

JSON-level Observe after Act: acceptance coverage passed. Precondition coherence passed. TC-103823-007 Step Action was rewritten without `e.g.` so the sentence check passed. Each blocked expected result is a distinct sentence that starts with `To be confirmed`.

## Workflow status

Workbooks are written. `workflow_status` is BLOCKED on `DQ-TC-APPROVAL-001`. Shape PASS is not COMPLETE.

## Validation

- [x] `scripts/validate-msd-test-case-xlsx.py` shape PASS; `workflow_status` BLOCKED
- [x] Eight cases, public ids TC-103823-001 through TC-103823-008
- [x] No bootstrap execution-plan content copied into cells
- [x] No OOB or STD traceability rows
- [x] No dummy Test Data values
- [x] `validate-traceability` PASS, 8 cases
- [x] `verify-immutable` PASS
