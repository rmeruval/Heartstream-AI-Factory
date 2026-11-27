# Clarification and coverage

## Questions

### DQ-MSDTC-OPT-001

Question: Consultant stories, clarification notes, a workshop knowledge base, a transcript, an SDD, an FDD, and an ADO discussion were not attached. Which of those sources should be added before another generation pass?

Response: 

Status: open

Test cases: 110464 AC1.1 — Inquiry details are saved, 110464 AC2.1 — Mandatory fields are checked before qualification, 110464 AC3.1 — Authorized user views saved inquiry information, 110465 AC1.1 — A source is selected from the agreed list, 110465 AC2.1 — Qualification waits for a source, 110465 AC3.1 — Leads are filtered and reported by source, 110466 AC1.1 — Qualification criteria are visible, 110466 AC2.1 — Qualification is blocked when criteria are missing, 110466 AC3.1 — Qualified lead creates or links sales records, 110467 AC1.1 — Lead is assigned to the district manager, 110468 AC1.1 — Eligible partners are reviewed, 110468 AC2.1 — District manager selects a partner, 110468 AC3.1 — Chosen partner stays visible, 110469 AC1.1 — Only approved partner assignments are sent, 110469 AC2.1 — Handoff fields transfer once, 110469 AC3.1 — A successful ZINFI send is logged, 110469 AC3.2 — A failed ZINFI send is logged, 110470 AC1.1 — ZINFI status maps to a D365 status, 110470 AC2.1 — Update shows source and last-sync time, 110470 AC3.1 — Failed or unmatched update is logged, 110471 AC1.1 — Lead receives a score from approved criteria, 110471 AC2.1 — Score of 70 or higher is Sales Ready, 110471 AC2.2 — Score from 40 through 69 is Nurture, 110471 AC2.3 — Score below 40 is Low Priority, 110471 AC3.1 — Score recalculates when relevant data changes, 110471 AC3.2 — User can see the main scoring factors, 110472 AC1.1 — Sequence template includes the approved step types, 110472 AC2.1 — Sequence steps have owners and due dates, 110472 AC3.1 — Response pauses or stops the sequence, 110473 AC1.1 — User views and edits only allowed leads, 110473 AC2.1 — Account and operations roles keep broader access, 110473 AC3.1 — Unauthorized lead access is denied, 110474 AC1.1 — Eligible direct lead qualifies into an opportunity, 110474 AC2.1 — Quotation is created and tracked, 110474 AC3.1 — Order is initiated, 110475 AC1.1 — Corporate account manager owns and classifies the lead, 110475 AC2.1 — District managers and partners have clear responsibilities, 110475 AC3.1 — Notes, activities, and ownership changes stay visible, 110476 AC1.1 — Disqualification reason is selected, 110476 AC2.1 — Disqualification requires a reason, 110476 AC3.1 — Disqualified leads are reported by reason, owner, source, and region, 110477 AC1.1 — Authorized user reactivates a disqualified lead, 110477 AC2.1 — Previous status, reason, notes, and activities remain, 110478 AC1.1 — Matching details raise a warning, 110478 AC2.1 — User reviews the possible match before saving, 110478 AC3.1 — User continues when the lead is unique, 110479 AC1.1 — Team members add and update shared notes and activities, 110479 AC2.1 — Only one forecast owner is identified, 110479 AC3.1 — Ownership transfer keeps the collaboration history, 119416 AC1.1 — Lead is assigned to the corporate account manager

### DQ-MSDTC-EX-110464

Question: User story 110464, Capture Complete Lead Inquiry Details for Consistent Qualification, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 110464 AC1.1 — Inquiry details are saved, 110464 AC2.1 — Mandatory fields are checked before qualification, 110464 AC3.1 — Authorized user views saved inquiry information

### DQ-MSDTC-EX-110467

Question: User story 110467, Assign Leads to the Correct District Manager by Geography and Coverage, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 110467 AC1.1 — Lead is assigned to the district manager

### DQ-MSDTC-EX-110468

Question: User story 110468, Select and Assign the Best-Fit Distributor Partner to Each Lead, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 110468 AC1.1 — Eligible partners are reviewed, 110468 AC2.1 — District manager selects a partner, 110468 AC3.1 — Chosen partner stays visible

### DQ-MSDTC-EX-110474

Question: User story 110474, Inside Sales users able to manage Eligible Direct-Sales Leads Through Opportunity, Quotation, and Order Initiation, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 110474 AC1.1 — Eligible direct lead qualifies into an opportunity, 110474 AC2.1 — Quotation is created and tracked, 110474 AC3.1 — Order is initiated

### DQ-MSDTC-EX-110475

Question: User story 110475, Manage, Assign, and Collaborate on Complex Enterprise, Multi-Site, and Global Leads, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 110475 AC1.1 — Corporate account manager owns and classifies the lead, 110475 AC2.1 — District managers and partners have clear responsibilities, 110475 AC3.1 — Notes, activities, and ownership changes stay visible

### DQ-MSDTC-EX-110477

Question: User story 110477, Reactivate Disqualified Leads and Return Them to Nurture, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 110477 AC1.1 — Authorized user reactivates a disqualified lead, 110477 AC2.1 — Previous status, reason, notes, and activities remain

### DQ-MSDTC-EX-119416

Question: User story 119416, Assign large enterprise leads to the corporate account managers, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 119416 AC1.1 — Lead is assigned to the corporate account manager

### DQ-TC-APPROVAL-001

Question: Approve test-case package for ADO push?

110464 AC1.1: User Story 110464
110464 AC2.1: User Story 110464
110464 AC3.1: User Story 110464
110465 AC1.1: User Story 110465
110465 AC2.1: User Story 110465
110465 AC3.1: User Story 110465
110466 AC1.1: User Story 110466
110466 AC2.1: User Story 110466
110466 AC3.1: User Story 110466
110467 AC1.1: User Story 110467
110468 AC1.1: User Story 110468
110468 AC2.1: User Story 110468
110468 AC3.1: User Story 110468
110469 AC1.1: User Story 110469
110469 AC2.1: User Story 110469
110469 AC3.1: User Story 110469
110469 AC3.2: User Story 110469
110470 AC1.1: User Story 110470
110470 AC2.1: User Story 110470
110470 AC3.1: User Story 110470
110471 AC1.1: User Story 110471
110471 AC2.1: User Story 110471
110471 AC2.2: User Story 110471
110471 AC2.3: User Story 110471
110471 AC3.1: User Story 110471
110471 AC3.2: User Story 110471
110472 AC1.1: User Story 110472
110472 AC2.1: User Story 110472
110472 AC3.1: User Story 110472
110473 AC1.1: User Story 110473
110473 AC2.1: User Story 110473
110473 AC3.1: User Story 110473
110474 AC1.1: User Story 110474
110474 AC2.1: User Story 110474
110474 AC3.1: User Story 110474
110475 AC1.1: User Story 110475
110475 AC2.1: User Story 110475
110475 AC3.1: User Story 110475
110476 AC1.1: User Story 110476
110476 AC2.1: User Story 110476
110476 AC3.1: User Story 110476
110477 AC1.1: User Story 110477
110477 AC2.1: User Story 110477
110478 AC1.1: User Story 110478
110478 AC2.1: User Story 110478
110478 AC3.1: User Story 110478
110479 AC1.1: User Story 110479
110479 AC2.1: User Story 110479
110479 AC3.1: User Story 110479
119416 AC1.1: User Story 119416

- Approve
- Reject
- Review First

Response: 

Status: open

Test cases: (none yet)

## Coverage

| User story | Acceptance criterion | Path | Test case |
| --- | --- | --- | --- |
| 110464 | AC1 | Happy | 110464 AC1.1 — Inquiry details are saved |
| 110464 | AC2 | Happy | 110464 AC2.1 — Mandatory fields are checked before qualification |
| 110464 | AC3 | Happy | 110464 AC3.1 — Authorized user views saved inquiry information |
| 110465 | AC1 | Happy | 110465 AC1.1 — A source is selected from the agreed list |
| 110465 | AC2 | Conditional | 110465 AC2.1 — Qualification waits for a source |
| 110465 | AC3 | Happy | 110465 AC3.1 — Leads are filtered and reported by source |
| 110466 | AC1 | Happy | 110466 AC1.1 — Qualification criteria are visible |
| 110466 | AC2 | Negative | 110466 AC2.1 — Qualification is blocked when criteria are missing |
| 110466 | AC3 | Happy | 110466 AC3.1 — Qualified lead creates or links sales records |
| 110467 | AC1 | Happy | 110467 AC1.1 — Lead is assigned to the district manager |
| 110468 | AC1 | Happy | 110468 AC1.1 — Eligible partners are reviewed |
| 110468 | AC2 | Happy | 110468 AC2.1 — District manager selects a partner |
| 110468 | AC3 | Happy | 110468 AC3.1 — Chosen partner stays visible |
| 110469 | AC1 | Conditional | 110469 AC1.1 — Only approved partner assignments are sent |
| 110469 | AC2 | Happy | 110469 AC2.1 — Handoff fields transfer once |
| 110469 | AC3 | Happy | 110469 AC3.1 — A successful ZINFI send is logged |
| 110469 | AC3 | Negative | 110469 AC3.2 — A failed ZINFI send is logged |
| 110470 | AC1 | Happy | 110470 AC1.1 — ZINFI status maps to a D365 status |
| 110470 | AC2 | Happy | 110470 AC2.1 — Update shows source and last-sync time |
| 110470 | AC3 | Negative | 110470 AC3.1 — Failed or unmatched update is logged |
| 110471 | AC1 | Happy | 110471 AC1.1 — Lead receives a score from approved criteria |
| 110471 | AC2 | Conditional | 110471 AC2.1 — Score of 70 or higher is Sales Ready |
| 110471 | AC2 | Conditional | 110471 AC2.2 — Score from 40 through 69 is Nurture |
| 110471 | AC2 | Conditional | 110471 AC2.3 — Score below 40 is Low Priority |
| 110471 | AC3 | Conditional | 110471 AC3.1 — Score recalculates when relevant data changes |
| 110471 | AC3 | Happy | 110471 AC3.2 — User can see the main scoring factors |
| 110472 | AC1 | Happy | 110472 AC1.1 — Sequence template includes the approved step types |
| 110472 | AC2 | Happy | 110472 AC2.1 — Sequence steps have owners and due dates |
| 110472 | AC3 | Conditional | 110472 AC3.1 — Response pauses or stops the sequence |
| 110473 | AC1 | Conditional | 110473 AC1.1 — User views and edits only allowed leads |
| 110473 | AC2 | Happy | 110473 AC2.1 — Account and operations roles keep broader access |
| 110473 | AC3 | Negative | 110473 AC3.1 — Unauthorized lead access is denied |
| 110474 | AC1 | Happy | 110474 AC1.1 — Eligible direct lead qualifies into an opportunity |
| 110474 | AC2 | Happy | 110474 AC2.1 — Quotation is created and tracked |
| 110474 | AC3 | Happy | 110474 AC3.1 — Order is initiated |
| 110475 | AC1 | Happy | 110475 AC1.1 — Corporate account manager owns and classifies the lead |
| 110475 | AC2 | Happy | 110475 AC2.1 — District managers and partners have clear responsibilities |
| 110475 | AC3 | Happy | 110475 AC3.1 — Notes, activities, and ownership changes stay visible |
| 110476 | AC1 | Happy | 110476 AC1.1 — Disqualification reason is selected |
| 110476 | AC2 | Conditional | 110476 AC2.1 — Disqualification requires a reason |
| 110476 | AC3 | Happy | 110476 AC3.1 — Disqualified leads are reported by reason, owner, source, and region |
| 110477 | AC1 | Happy | 110477 AC1.1 — Authorized user reactivates a disqualified lead |
| 110477 | AC2 | Happy | 110477 AC2.1 — Previous status, reason, notes, and activities remain |
| 110478 | AC1 | Conditional | 110478 AC1.1 — Matching details raise a warning |
| 110478 | AC2 | Happy | 110478 AC2.1 — User reviews the possible match before saving |
| 110478 | AC3 | Conditional | 110478 AC3.1 — User continues when the lead is unique |
| 110479 | AC1 | Happy | 110479 AC1.1 — Team members add and update shared notes and activities |
| 110479 | AC2 | Conditional | 110479 AC2.1 — Only one forecast owner is identified |
| 110479 | AC3 | Happy | 110479 AC3.1 — Ownership transfer keeps the collaboration history |
| 119416 | AC1 | Happy | 119416 AC1.1 — Lead is assigned to the corporate account manager |
