# User Story Excel to user-story test case extraction

Intake-safety exit 0. Runtime contract is `docs/intake/msd-test-case-rulebook.yaml`. The bootstrap execution-plan workbook was not opened.

## Metadata

| Field | Value |
| --- | --- |
| User Story Excel | `67 - Lead Scoring & Qualification Business Process User Stories.csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-23 |

## Source stories

| Locator | ID | Title | Area Path | Cases | Confidence |
| --- | --- | --- | --- | --- | --- |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-2 | 110464 | Capture Complete Lead Inquiry Details for Consistent Qualification | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-3 | 110465 | Configure Standardized Lead Sources for Tracking and Reporting | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-4 | 110466 | Qualify Leads Using Mandatory Budget, Timeline, Buyer, Quantity, and Purchase-Intent Criteria | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-5 | 110467 | Assign Leads to the Correct District Manager by Geography and Coverage | Day 2\CRM\Lead to Opportunity\Sales | 1 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-6 | 110468 | Select and Assign the Best-Fit Distributor Partner to Each Lead | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-7 | 110469 | Send Assigned Partner Leads and Handoff Details from Dynamics 365 to ZINFI | Day 2\ISV\Zinfi | 4 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-8 | 110470 | Sync Partner Lead Status, Conversion, Loss, and Win/Loss Updates from ZINFI to Dynamics 365 | Day 2\ISV\Zinfi | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-9 | 110471 | Score and Prioritize Leads Using Configurable Business Criteria | Day 2\CRM\Lead to Opportunity\Sales | 6 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-10 | 110472 | Configure Lead Follow-Up Sequences for Emails, Calls, Meetings, Tasks, Waits, and Responses | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-11 | 110473 | Restrict Lead Access and Editing by Region, Role, and Authorization | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-12 | 110474 | Inside Sales users able to manage Eligible Direct-Sales Leads Through Opportunity, Quotation, and Order Initiation | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-13 | 110475 | Manage, Assign, and Collaborate on Complex Enterprise, Multi-Site, and Global Leads | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-14 | 110476 | Configure Standardized Lead Disqualification Reasons for Consistent Reporting | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-15 | 110477 | Reactivate Disqualified Leads and Return Them to Nurture | Day 2\CRM\Lead to Opportunity\Sales | 2 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-16 | 110478 | Detect and Review Duplicate Leads Using email, phone number Information | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-17 | 110479 | Enable Team Collaboration on Opportunities While Retaining One Forecast Owner | Day 2\CRM\Lead to Opportunity\Sales | 3 | explicit |
| 67 - Lead Scoring & Qualification Business Process User Stories.csv#row-18 | 119416 | Assign large enterprise leads to the corporate account managers | Day 2\CRM\Lead to Opportunity\Sales | 1 | explicit |

Numbered acceptance criteria were inside one HTML cell. Each stated number is one criterion. No criterion was added.

## Supplemental inputs

No consultant workbook, clarification file, workshop knowledge base, transcript, SDD, FDD, or ADO discussion was attached. Secondary text was not used. Recorded as non-blocking `DQ-MSDTC-OPT-001`.

## Cases

| Scenario | Test case | Path | Criterion |
| --- | --- | --- | --- | --- |
| 1 | 110464 AC1.1 — Inquiry details are saved | Happy | Required inquiry details can be entered and saved. |
| 1 | 110464 AC2.1 — Mandatory fields are checked before qualification | Happy | Mandatory fields are checked before qualification. |
| 1 | 110464 AC3.1 — Authorized user views saved inquiry information | Happy | Authorized users can view the saved information. |
| 2 | 110465 AC1.1 — A source is selected from the agreed list | Happy | Users select a source from an agreed list. |
| 2 | 110465 AC2.1 — Qualification waits for a source | Conditional | A source is required before the lead is qualified. |
| 2 | 110465 AC3.1 — Leads are filtered and reported by source | Happy | Leads can be filtered and reported by source. |
| 3 | 110466 AC1.1 — Qualification criteria are visible | Happy | Qualification criteria are visible on the lead. |
| 3 | 110466 AC2.1 — Qualification is blocked when criteria are missing | Negative | Qualification is blocked when required criteria are missing. |
| 3 | 110466 AC3.1 — Qualified lead creates or links sales records | Happy | A qualified lead creates or links the relevant sales records. |
| 4 | 110467 AC1.1 — Lead is assigned to the district manager | Happy | Inside sales team assigns leads to District manager basis geography and coverage rules. |
| 5 | 110468 AC1.1 — Eligible partners are reviewed | Happy | Eligible partners can be reviewed against agreed selection factors. |
| 5 | 110468 AC2.1 — District manager selects a partner | Happy | The district manager can select a partner. |
| 5 | 110468 AC3.1 — Chosen partner stays visible | Happy | The chosen partner remains visible on the lead. |
| 6 | 110469 AC1.1 — Only approved partner assignments are sent | Conditional | Only approved partner assignments are sent to ZINFI. |
| 6 | 110469 AC2.1 — Handoff fields transfer once | Happy | The agreed lead and handoff fields are transferred once. |
| 6 | 110469 AC3.1 — A successful ZINFI send is logged | Happy | Success and failure are logged. |
| 6 | 110469 AC3.2 — A failed ZINFI send is logged | Negative | Success and failure are logged. |
| 7 | 110470 AC1.1 — ZINFI status maps to a D365 status | Happy | Agreed ZINFI statuses map to D365 statuses. |
| 7 | 110470 AC2.1 — Update shows source and last-sync time | Happy | Updates show the source and last-sync time. |
| 7 | 110470 AC3.1 — Failed or unmatched update is logged | Negative | Failed or unmatched updates are logged for review. |
| 8 | 110471 AC1.1 — Lead receives a score from approved criteria | Happy | Each lead receives a score from the approved criteria and weights. |
| 8 | 110471 AC2.1 — Score of 70 or higher is Sales Ready | Conditional | Scores place leads into Sales Ready (70+), Nurture (40–69), or Low Priority (below 40). |
| 8 | 110471 AC2.2 — Score from 40 through 69 is Nurture | Conditional | Scores place leads into Sales Ready (70+), Nurture (40–69), or Low Priority (below 40). |
| 8 | 110471 AC2.3 — Score below 40 is Low Priority | Conditional | Scores place leads into Sales Ready (70+), Nurture (40–69), or Low Priority (below 40). |
| 8 | 110471 AC3.1 — Score recalculates when relevant data changes | Conditional | The score recalculates when relevant data changes and users can see the main factors. |
| 8 | 110471 AC3.2 — User can see the main scoring factors | Happy | The score recalculates when relevant data changes and users can see the main factors. |
| 9 | 110472 AC1.1 — Sequence template includes the approved step types | Happy | Approved sequence templates can include emails, calls, meetings, tasks, and waits. |
| 9 | 110472 AC2.1 — Sequence steps have owners and due dates | Happy | Steps are created with owners and due dates. |
| 9 | 110472 AC3.1 — Response pauses or stops the sequence | Conditional | A response, qualification, disqualification, or opt-out pauses or stops the sequence as defined. |
| 10 | 110473 AC1.1 — User views and edits only allowed leads | Conditional | Users can view and edit only the leads allowed by their role and region. |
| 10 | 110473 AC2.1 — Account and operations roles keep broader access | Happy | Authorized account and operations roles retain broader access. |
| 10 | 110473 AC3.1 — Unauthorized lead access is denied | Negative | Unauthorized access is denied. |
| 11 | 110474 AC1.1 — Eligible direct lead qualifies into an opportunity | Happy | An eligible direct lead can be qualified into an opportunity by Inside sales user. |
| 11 | 110474 AC2.1 — Quotation is created and tracked | Happy | A quotation can be created and tracked from the opportunity. |
| 11 | 110474 AC3.1 — Order is initiated | Happy | Order can be initiated. |
| 12 | 110475 AC1.1 — Corporate account manager owns and classifies the lead | Happy | A corporate account manager can own and classify complex leads. |
| 12 | 110475 AC2.1 — District managers and partners have clear responsibilities | Happy | District managers and partners can be assigned with clear responsibilities. |
| 12 | 110475 AC3.1 — Notes, activities, and ownership changes stay visible | Happy | Notes, activities, and ownership changes are visible to the authorized team. |
| 13 | 110476 AC1.1 — Disqualification reason is selected | Happy | Users select a reason from the approved list. |
| 13 | 110476 AC2.1 — Disqualification requires a reason | Conditional | A reason is required when a lead is disqualified. |
| 13 | 110476 AC3.1 — Disqualified leads are reported by reason, owner, source, and region | Happy | Disqualified leads can be reported by reason, owner, source, and region. |
| 14 | 110477 AC1.1 — Authorized user reactivates a disqualified lead | Happy | An authorized user can reactivate a disqualified lead. |
| 14 | 110477 AC2.1 — Previous status, reason, notes, and activities remain | Happy | Previous status, reason, notes, and activities are retained. |
| 15 | 110478 AC1.1 — Matching details raise a warning | Conditional | A warning appears when email, phone, contact, customer details match an existing record. |
| 15 | 110478 AC2.1 — User reviews the possible match before saving | Happy | Users can review the possible match before saving. |
| 15 | 110478 AC3.1 — User continues when the lead is unique | Conditional | Users can continue when the lead is genuinely unique. |
| 16 | 110479 AC1.1 — Team members add and update shared notes and activities | Happy | Authorized opportunity team members can add and update shared notes and activities. |
| 16 | 110479 AC2.1 — Only one forecast owner is identified | Conditional | Only one person is identified as the forecast owner. |
| 16 | 110479 AC3.1 — Ownership transfer keeps the collaboration history | Happy | Ownership transfer preserves the collaboration history. |
| 17 | 119416 AC1.1 — Lead is assigned to the corporate account manager | Happy | Inside sales team assigns leads to corporate account manager |

## Precondition alignment

PreTest Setup holds the signed-in Sales Hub session and a record the criterion already assumes. Sign-in is not repeated as a step. Navigation that is the action under test stays a step. Sitemap names used for CRM leads come from the Sales Hub lead, opportunity, quote, sequence, assign, disqualify, reactivate, and duplicate-detection observations. ZINFI has no recorded sitemap control, so those steps use the story words.

## Application

CRM area-path stories cite CRM. The two ZINFI stories cite Dynamics 365 and ZINFI. No story was left without a cited application.

## Workflow status

`workflow_status: BLOCKED`

blocking_row_count: 1

open_blocking_ids: DQ-TC-APPROVAL-001

gate_reason: open_blocking

Shape status is PASS. The Azure DevOps push waits for Approve or waive.

Action Required:
Answer or waive DQ-TC-APPROVAL-001.
