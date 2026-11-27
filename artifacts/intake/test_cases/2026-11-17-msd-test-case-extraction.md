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
| TC01-P01, TC01-N01 | Lead form was left unexplored. |
| TC02-P01, TC02-N01 | Lead source was left unexplored. |
| TC03-P01, TC03-N01 | Qualification was left unexplored. |
| TC04-P01 | Assign was left unexplored. |
| TC05-P01 | Partner selection was left unexplored. |
| TC06-P01, TC06-N01, TC06-N02, TC07-P01, TC07-N01 | Sitemap not available for Dynamics 365. Sitemap not available for ZINFI. |
| TC08-P01 | Approved criteria and weights was left unexplored. Sales Ready band was left unexplored. Nurture band was left unexplored. Low Priority band was left unexplored. |
| TC09-P01, TC09-N01 | Sitemap not available for Sequences. |
| TC10-P01, TC10-N01 | Region and role access was left unexplored. |
| TC11-P01 | Qualify was left unexplored. Quotation from the opportunity was left unexplored. Order initiation was left unexplored. |
| TC12-P01 | Lead classification was left unexplored. Partner assignment was left unexplored. Note entry was left unexplored. Ownership change history was left unexplored. |
| TC13-P01 | Disqualification reason list was left unexplored. Source was left unexplored. Region was left unexplored. |
| TC13-N01 | Disqualification reason list was left unexplored. |
| TC14-P01 | Reactivate was left unexplored. |
| TC15-P01 | Duplicate detection was left unexplored. Duplicate warning was left unexplored. |
| TC15-N01 | Duplicate warning was left unexplored. |
| TC16-P01, TC16-N01 | Forecast owner was left unexplored. |
| TC17-P01 | Assign was left unexplored. |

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
