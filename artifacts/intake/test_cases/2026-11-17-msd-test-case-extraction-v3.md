<<<<<<< HEAD
# MSD test-case extraction — BPM 5 Contact & Account Management

**Command:** `/generate-test-cases-from-user-stories`  
**Source:** `OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv`  
**Date:** 2026-11-17  
**Stories:** 16 | **Cases:** 28 (16 positive, 12 negative / control)

## Intake

| Check | Result |
|-------|--------|
| Output-path gate | CLEAR |
| Intake-safety | exit 0 CLEAN |
| Validator | PASS (critical 0, `--no-require-register`) |

## Application / ISV

Stories cite Dynamics 365 and CRM. Cases use **Sales Hub** for sales master-data scenarios and **Customer Service Hub** for read-only service history (story 116768). Downstream ERP synchronization (116770) records a Playwright gap for ERP integration. Audit History is mapped on the Sales Hub account and contact forms. TC12-P01 still records that audit retention and access policy was left unexplored.

## Playwright (PS)

PS steps ground on `.cursor/skills/crm-sitemap-map/SKILL.md` (Accounts, Contacts, Leads, Opportunities, Orders, Quotes, Parties, Cases lists, and the Audit History tab on the account and contact forms). One navigation band per positive case after BS steps. TC01-P01 and TC12-P01 open that tab and read its columns.

## Provenance

Each case `source_locator` ties to `…#row-N` on the CSV. Exception cases use `…#ac-control-NN`. Story ADO ids from the source CSV `ID` column are resolved via `artifacts/intake/user_stories/2026-11-17-bpm5-ado-push-result-v3.json` for link/approval.

## Open items

- `DQ-TC-APPROVAL-001`: package approval before ADO push (opened by `test_case_approval.py`).
=======
v2 write. Operator answer: waive the DQ, write new v2. The 2026-11-17 workbook was not overwritten.

# User Story Excel → user-story test case extraction

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `67 - Lead Scoring & Qualification Business Process User Stories.csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-17 |

## Source stories (from user-story-excel-analyzer)

`extract-stories` wrote 17 User Story rows, 17 groups. `grouping_key` is the row locator. Business Process is the story title. No Feature title was present on the CSV.

| Locator | ID on the CSV | Title | Area Path | Confidence |
|---------|---------------|-------|-----------|------------|
| row-2 | 110464 | Capture Complete Lead Inquiry Details for Consistent Qualification | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-3 | 110465 | Configure Standardized Lead Sources for Tracking and Reporting | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-4 | 110466 | Qualify Leads Using Mandatory Budget, Timeline, Buyer, Quantity, and Purchase-Intent Criteria | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-5 | 110467 | Assign Leads to the Correct District Manager by Geography and Coverage | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-6 | 110468 | Select and Assign the Best-Fit Distributor Partner to Each Lead | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-7 | 110469 | Send Assigned Partner Leads and Handoff Details from Dynamics 365 to ZINFI | Day 2\ISV\Zinfi | explicit |
| row-8 | 110470 | Sync Partner Lead Status, Conversion, Loss, and Win/Loss Updates from ZINFI to Dynamics 365 | Day 2\ISV\Zinfi | explicit |
| row-9 | 110471 | Score and Prioritize Leads Using Configurable Business Criteria | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-10 | 110472 | Configure Lead Follow-Up Sequences for Emails, Calls, Meetings, Tasks, Waits, and Responses | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-11 | 110473 | Restrict Lead Access and Editing by Region, Role, and Authorization | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-12 | 110474 | Inside Sales users able to manage Eligible Direct-Sales Leads Through Opportunity, Quotation, and Order Initiation | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-13 | 110475 | Manage, Assign, and Collaborate on Complex Enterprise, Multi-Site, and Global Leads | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-14 | 110476 | Configure Standardized Lead Disqualification Reasons for Consistent Reporting | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-15 | 110477 | Reactivate Disqualified Leads and Return Them to Nurture | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-16 | 110478 | Detect and Review Duplicate Leads Using email, phone number Information | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-17 | 110479 | Enable Team Collaboration on Opportunities While Retaining One Forecast Owner | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| row-18 | 119416 | Assign large enterprise leads to the corporate account managers | Day 2\CRM\Lead to Opportunity\Sales | explicit |

Locator prefix: `67 - Lead Scoring & Qualification Business Process User Stories.csv#`.

## Supplemental inputs

| Source type | Path | Used for (locators) | Post-workshop clarification? |
|-------------|------|---------------------|------------------------------|
| Primary User Story Excel | `67 - Lead Scoring & Qualification Business Process User Stories.csv` | all 17 stories | no |
| Consultant story excel | not supplied | | |
| Clarification file(s) | not supplied | | |
| Workshop prerequisite KB | not supplied | | |
| Transcript | not supplied | | |

Recorded as non-blocking `DQ-TC-OPT-001`.

## Story plan (user-story author)

One scenario per story. Positive case covers the happy-path acceptance criteria. An exception case is added only where that story states a constraint, negative, or boundary. CRM area-path stories use Application / ISV `CRM`. The two ZINFI stories use `Dynamics 365 / ZINFI`.

| Scenario | Positive | Exception | Notes |
|----------|----------|-----------|-------|
| 1 | TC01-P01 | TC01-N01 mandatory fields checked before qualification | |
| 2 | TC02-P01 | TC02-N01 source required before qualification | Sources cited: web, trade show, external referral, partner, district manager |
| 3 | TC03-P01 | TC03-N01 qualification blocked when criteria are missing | Criteria cited: budget, timeframe, buyer, quantity, purchase intent |
| 4 | TC04-P01 | none | `DQ-TC-EXC-05` |
| 5 | TC05-P01 | none | `DQ-TC-EXC-06` |
| 6 | TC06-P01 | TC06-N01 only approved assignments sent; TC06-N02 failure is logged | Success stays on the positive case |
| 7 | TC07-P01 | TC07-N01 failed or unmatched updates logged | |
| 8 | TC08-P01 | none | Bands 70+, 40–69, and below 40 stay on the positive case. `DQ-TC-EXC-09` |
| 9 | TC09-P01 | TC09-N01 response, qualification, disqualification, or opt-out pauses or stops the sequence | |
| 10 | TC10-P01 | TC10-N01 unauthorized access is denied | |
| 11 | TC11-P01 | none | `DQ-TC-EXC-12` |
| 12 | TC12-P01 | none | `DQ-TC-EXC-13` |
| 13 | TC13-P01 | TC13-N01 a reason is required when a lead is disqualified | Reasons cited: Lost, Cannot Contact, No Longer Interested, Canceled |
| 14 | TC14-P01 | none | `DQ-TC-EXC-15` |
| 15 | TC15-P01 | TC15-N01 continue when the lead is genuinely unique | |
| 16 | TC16-P01 | TC16-N01 only one forecast owner | |
| 17 | TC17-P01 | none | `DQ-TC-EXC-18` |

## Playwright gaps

CRM steps come from `.cursor/skills/crm-sitemap-map/SKILL.md` and confirm sentences from `.cursor/skills/ps-step-improviser/SKILL.md`. ZINFI has no sitemap entry.

| Case | Gap |
|------|-----|
| TC01-P01, TC01-N01 | Lead form has no Budget, Purchase Timeframe, Purchase Process, Partner, Region, or Score field |
| TC02-P01, TC02-N01 | Lead Source has no district manager option |
| TC03-P01, TC03-N01 | Budget, Purchase Timeframe, and Purchase Process are on the opportunity form |
| TC04-P01 | Assign Lead is Assign to Me or User or team only |
| TC05-P01 | Lead form has no Partner field |
| TC06-P01, TC06-N01, TC06-N02, TC07-P01, TC07-N01 | ZINFI is not on the sitemap |
| TC08-P01 | Predictive lead scoring has no Sales Ready, Nurture, or Low Priority band |
| TC09-P01, TC09-N01 | Sequences is a connect dialog only |
| TC10-P01, TC10-N01 | Check Access has no Region field |
| TC11-P01 | Opportunity New Quote opens New Opportunity, and the quote command bar has no Create Order |
| TC12-P01 | Lead Type is Item based or Work based only, and the lead form has no Partner field |
| TC13-P01 | Disqualify is a submenu, and the Leads grid has no Source or Region column |
| TC13-N01 | Disqualify is a submenu of Lost, Cannot Contact, No Longer Interested, and Canceled |
| TC14-P01 | Reactivate Lead sets Status back to New |
| TC15-P01 | Duplicate records found is a save dialog, and the Duplicate detection switch is Off |
| TC15-N01 | Ignore and save continues without a merge |
| TC16-P01, TC16-N01 | Forecasts is a virtual configuration only |
| TC17-P01 | Assign Lead is Assign to Me or User or team only |

Quotes uses the recorded view **My Project Service Quotes**. Orders uses **My Orders**. Activities uses **My Activities**. Those views have no recorded alternate view with rows. Leads uses **All Leads** after **Read Only Grid**. Opportunities uses **All Opportunities**.

## Precondition alignment

Preconditions cite the story's existing lead, assignment, sequence, or opportunity. No uncited master-data status was added. Coherence check returned no findings before write.

## Provenance table

Each positive case copies that story's happy-path acceptance criteria into `BS` expected results. Exception cases use the constraint sentence from the same row. Source path for every case is the CSV above. Confidence is `explicit`.

## Open DQ

The JSON register is `artifacts/intake/test_cases/2026-11-17-msd-open-dq.json`.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-TC-EXC-05 | missing_exception_evidence | false | waived | Operator: waive DQ-TC-LINK-001, DQ-TC-EXC-05, DQ-TC-EXC-06, DQ-TC-EXC-09, DQ-TC-EXC-12, DQ-TC-EXC-13, DQ-TC-EXC-15, DQ-TC-EXC-18, DQ-TC-OPT-001 |
| DQ-TC-EXC-06 | missing_exception_evidence | false | waived | Same operator message |
| DQ-TC-EXC-09 | missing_exception_evidence | false | waived | Same operator message |
| DQ-TC-EXC-12 | missing_exception_evidence | false | waived | Same operator message |
| DQ-TC-EXC-13 | missing_exception_evidence | false | waived | Same operator message |
| DQ-TC-EXC-15 | missing_exception_evidence | false | waived | Same operator message |
| DQ-TC-EXC-18 | missing_exception_evidence | false | waived | Same operator message |
| DQ-TC-OPT-001 | missing_optional_input | false | waived | Same operator message |
| DQ-TC-LINK-001 | unresolved_ado_link | true | waived | Same operator message |
| DQ-TC-APPROVAL-001 | human_package_approval | true | open | Approve, Reject, or Review First |

## Workflow status

`workflow_status: BLOCKED`

`blocking_row_count: 1`

`open_blocking_ids: DQ-TC-APPROVAL-001`

`open_blocking_questions: Approve test-case package for ADO push? The cases are unresolved to a User Story id. Choose Approve, Reject, or Review First.`

`gate_reason: open_blocking`

```
Action Required:
Answer or waive the listed DQs.
```

`artifacts/intake/user_stories/2026-11-17-ado-push-result.json` is not on disk. The link script resolves User Story ids from that push result, not from the ID column on the CSV. The CSV ID column is 110464–110479 and 119416, in row order TC01 through TC17.

## Validation

- [x] `scripts/validate-msd-test-case-xlsx.py` records `workflow_status` BLOCKED
- [ ] `workflow_status` is `COMPLETE` only when the Open DQ gate exit is 0
- [x] No bootstrap execution-plan content copied into cells
- [x] Shape status PASS, critical 0
- [x] Open DQ gate exit 2
>>>>>>> 0be2376cf6b543ce52e06015d18043e3b140b71e
