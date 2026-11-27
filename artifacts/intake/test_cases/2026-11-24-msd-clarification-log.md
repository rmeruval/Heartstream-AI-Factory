# Clarification and coverage

## Questions

### DQ-MSDTC-APP-001

Question: Which application should the tester open for each accounts payable step that does not name one? Name one application for all of them, or name the application beside each story id. 103849 Define accounts payable policies: no application is named. 103850 Process supplier invoices: no application is named. 103851 Issue and settle supplier payments: SK Global is named only for payment files. 103852 Analyze account payable: Power BI is named only for AP KPIs. 103854 Capture and automate vendor invoices- OCR Tool: OCR tool is named for capture; pending invoices, automatic posting, and the workspace are not named. 103855 Process self-billing: no application is named. 103858 Provide controlled supplier access to BOM: no application is named. 111622 Onboard new suppliers: DocuSign is named only for onboarding documents. 111623 Manage active suppliers: no application is named. 111624 Define vendor classifications: no application is named. 111625 Track supplier certifications and compliance: Veeva QMS is named only for supplier quality status. 118336 Report -Vendor Invoices - Paid: no application is named. Stories 118148 Open PO Report_WD+1 US55 and 118150 YTD AP Aged Report already name D365 F&O. Story 103857 names D365.

Response: waive DQ-MSDTC-APP-001, DQ-MSDTC-SIGN-103857, DQ-MSDTC-AC-118336, DQ-MSDTC-VEEVA-111625, DQ-MSDTC-SCOPE-103858.

Status: waived

Test cases: 103849 AC1.1 — Vendor setup is configured per legal entity, 103849 AC2.1 — Invoice matching policy is defined with tolerances, 103849 AC3.1 — AP parameters enforce mandatory invoice fields, 103849 AC4.1 — AP policies are documented and aligned to SOX, 103849 AC5.1 — Heartstream AP lead signs off the setup, 103850 AC1.1 — PO and non-PO invoices are posted with dimensions, 103850 AC2.1 — Invoice approval routes by amount and cost center, 103850 AC3.1 — Duplicate invoice numbers are blocked, 103850 AC4.1 — Credit and debit memos link to original invoices, 103850 AC5.1 — GR/IR is reported and reconciled, 103850 AC6.1 — Booking corrections use controlled journals, 103851 AC1.1 — Payment proposals are reviewed before approval, 103851 AC2.1 — Regular, manual, and rush payments are approved, 103851 AC3.1 — Down payments settle against the final invoice, 103851 AC4.1 — Open invoices settle automatically, 103851 AC4.2 — Partial settlements are supported, 103851 AC5.1 — Payment files are generated through SK Global, 103851 AC6.1 — Payments reverse with an audit trail, 103852 AC1.1 — Aging, open transactions, and payment history are available, 103852 AC2.1 — Vendor debit balances are followed up, 103852 AC3.1 — Vendor inquiries are answered from transaction views, 103852 AC4.1 — AP subledger reconciles to the control account, 103852 AC5.1 — AP KPIs are available in Power BI, 103854 AC1.1 — Email and PDF invoices become pending invoices, 103854 AC2.1 — Captured header and line data is validated, 103854 AC2.2 — Capture exceptions are routed to AP, 103854 AC3.1 — Invoices inside tolerance post without touch, 103854 AC4.1 — Mismatches are held and can be resolved, 103854 AC5.1 — Automation rate and exceptions can be reported, 103855 AC1.1 — Self-billing is supported for the agreed events, 103855 AC2.1 — Self-billing invoices generate from the event, 103855 AC3.1 — Self-billing documents are sent to the vendor, 103855 AC4.1 — Self-billing postings settle the vendor balance, 103855 AC5.1 — Self-billing vendors are flagged on the master, 103857 AC1.1 — Agreements are sent for eSignature via DocuSign, 103857 AC2.1 — Signed documents are linked on the D365 vendor, 103857 AC3.1 — Onboarding status shows sent, signed, or declined, 103857 AC4.1 — Payment activation waits for signed documents, 103857 AC5.1 — Integration errors are logged and alerted, 103858 AC1.1 — Contract manufacturers see only assigned BOMs, 103858 AC2.1 — A BOM export is generated for one supplier, 103858 AC3.1 — Supplier access is removed when the relationship ends, 103858 AC4.1 — Access and export activity is logged, 103858 AC5.1 — Ownership is confirmed before build, 111622 AC1.1 — Vendor requests collect mandatory master data, 111622 AC2.1 — A duplicate check runs before creation, 111622 AC3.1 — Bank details are approved before payment, 111622 AC4.1 — The vendor is assigned to a group and legal entity, 111622 AC5.1 — Onboarding documents from DocuSign are attached, 111623 AC1.1 — Master-data changes go through approval, 111623 AC2.1 — Emergency changes get a later review, 111623 AC3.1 — Vendors can be blocked or unblocked with a reason, 111623 AC4.1 — A deletion mark can be removed, 111623 AC5.1 — Changes keep before and after values, 111624 AC1.1 — Vendor groups and classifications are defined, 111624 AC2.1 — Each group maps to a profile and payment terms, 111624 AC3.1 — Procurement categories are linked to vendors, 111624 AC4.1 — Classification is mandatory when a vendor is created, 111624 AC5.1 — Reports filter by classification, 111625 AC1.1 — The approved supplier list is kept by category, 111625 AC2.1 — Orders to non-approved vendors are blocked, 111625 AC2.2 — Orders to non-approved vendors are warned, 111625 AC3.1 — Certifications store an expiry and an alert, 111625 AC4.1 — Veeva quality status is considered as agreed, 111625 AC5.1 — Approved-supplier changes are logged, 118148 AC1.1 — Open PO report layout follows the HS format, 118148 AC2.1 — Open PO report shows the stated line details, 118148 AC3.1 — Open PO report shows receipt, remainder, and accrual, 118148 AC4.1 — Open PO report shows accrue or non-accrue, 118148 AC5.1 — Open PO report filters include company US55, 118148 AC6.1 — Open PO report totals match D365 F&O transactions, 118148 AC7.1 — Open PO output meets the HS-approved requirements, 118150 AC1.1 — YTD AP aged layout follows the HS format, 118150 AC2.1 — YTD AP aged report shows document details, 118150 AC3.1 — YTD AP aged report shows the stated aging buckets, 118150 AC4.1 — YTD AP aged report breaks out vendor, GL, and document type, 118150 AC5.1 — YTD AP aged report filters by entity, vendor, period, and currency, 118150 AC6.1 — YTD AP aged totals match the AP control account, 118150 AC7.1 — YTD AP aged output meets the HS-approved requirements

### DQ-MSDTC-SIGN-103857

Question: User story 103857, Integrate vendor agreements with Adobe sign, names Adobe Sign in the title and description and names DocuSign in acceptance criterion 1. Which product should the test cases use to send vendor agreements, NDAs, MSAs, and tax forms?

Response: waive DQ-MSDTC-APP-001, DQ-MSDTC-SIGN-103857, DQ-MSDTC-AC-118336, DQ-MSDTC-VEEVA-111625, DQ-MSDTC-SCOPE-103858.

Status: waived

Test cases: 103857 AC1.1 — Agreements are sent for eSignature via DocuSign, 103857 AC2.1 — Signed documents are linked on the D365 vendor, 103857 AC3.1 — Onboarding status shows sent, signed, or declined, 103857 AC4.1 — Payment activation waits for signed documents, 103857 AC5.1 — Integration errors are logged and alerted

### DQ-MSDTC-AC-118336

Question: User story 118336, Report -Vendor Invoices - Paid, has acceptance criteria TBD. What observable results should the test cases check?

Response: waive DQ-MSDTC-APP-001, DQ-MSDTC-SIGN-103857, DQ-MSDTC-AC-118336, DQ-MSDTC-VEEVA-111625, DQ-MSDTC-SCOPE-103858.

Status: waived

Test cases: (none yet)

### DQ-MSDTC-SCOPE-103858

Question: User story 103858, Provide controlled supplier access to BOM, is in State Removed. Acceptance criterion 5 says ownership (Finance vs R&D/PLM) is confirmed before build, and the description says that ownership is still to be confirmed. Should test cases be written for this story, and is the owner Finance or R&D/PLM?

Response: waive DQ-MSDTC-APP-001, DQ-MSDTC-SIGN-103857, DQ-MSDTC-AC-118336, DQ-MSDTC-VEEVA-111625, DQ-MSDTC-SCOPE-103858.

Status: waived

Test cases: 103858 AC1.1 — Contract manufacturers see only assigned BOMs, 103858 AC2.1 — A BOM export is generated for one supplier, 103858 AC3.1 — Supplier access is removed when the relationship ends, 103858 AC4.1 — Access and export activity is logged, 103858 AC5.1 — Ownership is confirmed before build

### DQ-MSDTC-VEEVA-111625

Question: User story 111625, Track supplier certifications and compliance, acceptance criterion 4 says supplier quality status from Veeva QMS is considered by an interface or a manual update as agreed. The fit-gap note says the vendor onboarding decision is pending. Should test cases for this story be written now, and should the Veeva update be an interface or a manual update?

Response: waive DQ-MSDTC-APP-001, DQ-MSDTC-SIGN-103857, DQ-MSDTC-AC-118336, DQ-MSDTC-VEEVA-111625, DQ-MSDTC-SCOPE-103858.

Status: waived

Test cases: 111625 AC1.1 — The approved supplier list is kept by category, 111625 AC2.1 — Orders to non-approved vendors are blocked, 111625 AC2.2 — Orders to non-approved vendors are warned, 111625 AC3.1 — Certifications store an expiry and an alert, 111625 AC4.1 — Veeva quality status is considered as agreed, 111625 AC5.1 — Approved-supplier changes are logged

### DQ-MSDTC-OPT-001

Question: Consultant stories, clarification notes, a workshop knowledge base, a transcript, an SDD, an FDD, an ADO discussion, and the HS-provided Open PO and YTD AP Aged report formats were not attached. Which of those sources should be added before another generation pass?

Response: 

Status: open

Test cases: 103849 AC1.1 — Vendor setup is configured per legal entity, 103849 AC2.1 — Invoice matching policy is defined with tolerances, 103849 AC3.1 — AP parameters enforce mandatory invoice fields, 103849 AC4.1 — AP policies are documented and aligned to SOX, 103849 AC5.1 — Heartstream AP lead signs off the setup, 103850 AC1.1 — PO and non-PO invoices are posted with dimensions, 103850 AC2.1 — Invoice approval routes by amount and cost center, 103850 AC3.1 — Duplicate invoice numbers are blocked, 103850 AC4.1 — Credit and debit memos link to original invoices, 103850 AC5.1 — GR/IR is reported and reconciled, 103850 AC6.1 — Booking corrections use controlled journals, 103851 AC1.1 — Payment proposals are reviewed before approval, 103851 AC2.1 — Regular, manual, and rush payments are approved, 103851 AC3.1 — Down payments settle against the final invoice, 103851 AC4.1 — Open invoices settle automatically, 103851 AC4.2 — Partial settlements are supported, 103851 AC5.1 — Payment files are generated through SK Global, 103851 AC6.1 — Payments reverse with an audit trail, 103852 AC1.1 — Aging, open transactions, and payment history are available, 103852 AC2.1 — Vendor debit balances are followed up, 103852 AC3.1 — Vendor inquiries are answered from transaction views, 103852 AC4.1 — AP subledger reconciles to the control account, 103852 AC5.1 — AP KPIs are available in Power BI, 103854 AC1.1 — Email and PDF invoices become pending invoices, 103854 AC2.1 — Captured header and line data is validated, 103854 AC2.2 — Capture exceptions are routed to AP, 103854 AC3.1 — Invoices inside tolerance post without touch, 103854 AC4.1 — Mismatches are held and can be resolved, 103854 AC5.1 — Automation rate and exceptions can be reported, 103855 AC1.1 — Self-billing is supported for the agreed events, 103855 AC2.1 — Self-billing invoices generate from the event, 103855 AC3.1 — Self-billing documents are sent to the vendor, 103855 AC4.1 — Self-billing postings settle the vendor balance, 103855 AC5.1 — Self-billing vendors are flagged on the master, 103857 AC1.1 — Agreements are sent for eSignature via DocuSign, 103857 AC2.1 — Signed documents are linked on the D365 vendor, 103857 AC3.1 — Onboarding status shows sent, signed, or declined, 103857 AC4.1 — Payment activation waits for signed documents, 103857 AC5.1 — Integration errors are logged and alerted, 103858 AC1.1 — Contract manufacturers see only assigned BOMs, 103858 AC2.1 — A BOM export is generated for one supplier, 103858 AC3.1 — Supplier access is removed when the relationship ends, 103858 AC4.1 — Access and export activity is logged, 103858 AC5.1 — Ownership is confirmed before build, 111622 AC1.1 — Vendor requests collect mandatory master data, 111622 AC2.1 — A duplicate check runs before creation, 111622 AC3.1 — Bank details are approved before payment, 111622 AC4.1 — The vendor is assigned to a group and legal entity, 111622 AC5.1 — Onboarding documents from DocuSign are attached, 111623 AC1.1 — Master-data changes go through approval, 111623 AC2.1 — Emergency changes get a later review, 111623 AC3.1 — Vendors can be blocked or unblocked with a reason, 111623 AC4.1 — A deletion mark can be removed, 111623 AC5.1 — Changes keep before and after values, 111624 AC1.1 — Vendor groups and classifications are defined, 111624 AC2.1 — Each group maps to a profile and payment terms, 111624 AC3.1 — Procurement categories are linked to vendors, 111624 AC4.1 — Classification is mandatory when a vendor is created, 111624 AC5.1 — Reports filter by classification, 111625 AC1.1 — The approved supplier list is kept by category, 111625 AC2.1 — Orders to non-approved vendors are blocked, 111625 AC2.2 — Orders to non-approved vendors are warned, 111625 AC3.1 — Certifications store an expiry and an alert, 111625 AC4.1 — Veeva quality status is considered as agreed, 111625 AC5.1 — Approved-supplier changes are logged, 118148 AC1.1 — Open PO report layout follows the HS format, 118148 AC2.1 — Open PO report shows the stated line details, 118148 AC3.1 — Open PO report shows receipt, remainder, and accrual, 118148 AC4.1 — Open PO report shows accrue or non-accrue, 118148 AC5.1 — Open PO report filters include company US55, 118148 AC6.1 — Open PO report totals match D365 F&O transactions, 118148 AC7.1 — Open PO output meets the HS-approved requirements, 118150 AC1.1 — YTD AP aged layout follows the HS format, 118150 AC2.1 — YTD AP aged report shows document details, 118150 AC3.1 — YTD AP aged report shows the stated aging buckets, 118150 AC4.1 — YTD AP aged report breaks out vendor, GL, and document type, 118150 AC5.1 — YTD AP aged report filters by entity, vendor, period, and currency, 118150 AC6.1 — YTD AP aged totals match the AP control account, 118150 AC7.1 — YTD AP aged output meets the HS-approved requirements

### DQ-MSDTC-EX-103849

Question: User story 103849, Define accounts payable policies, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 103849 AC1.1 — Vendor setup is configured per legal entity, 103849 AC2.1 — Invoice matching policy is defined with tolerances, 103849 AC3.1 — AP parameters enforce mandatory invoice fields, 103849 AC4.1 — AP policies are documented and aligned to SOX, 103849 AC5.1 — Heartstream AP lead signs off the setup

### DQ-MSDTC-EX-103852

Question: User story 103852, Analyze account payable, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 103852 AC1.1 — Aging, open transactions, and payment history are available, 103852 AC2.1 — Vendor debit balances are followed up, 103852 AC3.1 — Vendor inquiries are answered from transaction views, 103852 AC4.1 — AP subledger reconciles to the control account, 103852 AC5.1 — AP KPIs are available in Power BI

### DQ-MSDTC-EX-103855

Question: User story 103855, Process self-billing, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 103855 AC1.1 — Self-billing is supported for the agreed events, 103855 AC2.1 — Self-billing invoices generate from the event, 103855 AC3.1 — Self-billing documents are sent to the vendor, 103855 AC4.1 — Self-billing postings settle the vendor balance, 103855 AC5.1 — Self-billing vendors are flagged on the master

### DQ-MSDTC-EX-111622

Question: User story 111622, Onboard new suppliers, states a duplicate check on tax ID, name, and bank account before creation and does not state what happens when a match is found. What should the business do when that step fails?

Response: 

Status: open

Test cases: 111622 AC1.1 — Vendor requests collect mandatory master data, 111622 AC2.1 — A duplicate check runs before creation, 111622 AC3.1 — Bank details are approved before payment, 111622 AC4.1 — The vendor is assigned to a group and legal entity, 111622 AC5.1 — Onboarding documents from DocuSign are attached

### DQ-MSDTC-EX-111624

Question: User story 111624, Define vendor classifications, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 111624 AC1.1 — Vendor groups and classifications are defined, 111624 AC2.1 — Each group maps to a profile and payment terms, 111624 AC3.1 — Procurement categories are linked to vendors, 111624 AC4.1 — Classification is mandatory when a vendor is created, 111624 AC5.1 — Reports filter by classification

### DQ-MSDTC-EX-118148

Question: User story 118148, Open PO Report_WD+1 US55, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 118148 AC1.1 — Open PO report layout follows the HS format, 118148 AC2.1 — Open PO report shows the stated line details, 118148 AC3.1 — Open PO report shows receipt, remainder, and accrual, 118148 AC4.1 — Open PO report shows accrue or non-accrue, 118148 AC5.1 — Open PO report filters include company US55, 118148 AC6.1 — Open PO report totals match D365 F&O transactions, 118148 AC7.1 — Open PO output meets the HS-approved requirements

### DQ-MSDTC-EX-118150

Question: User story 118150, YTD AP Aged Report, states no exception path. What should the business do when that step fails?

Response: 

Status: open

Test cases: 118150 AC1.1 — YTD AP aged layout follows the HS format, 118150 AC2.1 — YTD AP aged report shows document details, 118150 AC3.1 — YTD AP aged report shows the stated aging buckets, 118150 AC4.1 — YTD AP aged report breaks out vendor, GL, and document type, 118150 AC5.1 — YTD AP aged report filters by entity, vendor, period, and currency, 118150 AC6.1 — YTD AP aged totals match the AP control account, 118150 AC7.1 — YTD AP aged output meets the HS-approved requirements

### DQ-MSDTC-ACUNCOV-118336

Question: User story 118336, Report -Vendor Invoices - Paid, has acceptance criteria TBD. No observable criterion was stated, so no test case was written for that story.

Response: 

Status: open

Test cases: (none yet)

### DQ-TC-APPROVAL-001

Question: Approve test-case package for ADO push?

103849 AC1.1: User Story 103849
103849 AC2.1: User Story 103849
103849 AC3.1: User Story 103849
103849 AC4.1: User Story 103849
103849 AC5.1: User Story 103849
103850 AC1.1: User Story 103850
103850 AC2.1: User Story 103850
103850 AC3.1: User Story 103850
103850 AC4.1: User Story 103850
103850 AC5.1: User Story 103850
103850 AC6.1: User Story 103850
103851 AC1.1: User Story 103851
103851 AC2.1: User Story 103851
103851 AC3.1: User Story 103851
103851 AC4.1: User Story 103851
103851 AC4.2: User Story 103851
103851 AC5.1: User Story 103851
103851 AC6.1: User Story 103851
103852 AC1.1: User Story 103852
103852 AC2.1: User Story 103852
103852 AC3.1: User Story 103852
103852 AC4.1: User Story 103852
103852 AC5.1: User Story 103852
103854 AC1.1: User Story 103854
103854 AC2.1: User Story 103854
103854 AC2.2: User Story 103854
103854 AC3.1: User Story 103854
103854 AC4.1: User Story 103854
103854 AC5.1: User Story 103854
103855 AC1.1: User Story 103855
103855 AC2.1: User Story 103855
103855 AC3.1: User Story 103855
103855 AC4.1: User Story 103855
103855 AC5.1: User Story 103855
103857 AC1.1: User Story 103857
103857 AC2.1: User Story 103857
103857 AC3.1: User Story 103857
103857 AC4.1: User Story 103857
103857 AC5.1: User Story 103857
103858 AC1.1: User Story 103858
103858 AC2.1: User Story 103858
103858 AC3.1: User Story 103858
103858 AC4.1: User Story 103858
103858 AC5.1: User Story 103858
111622 AC1.1: User Story 111622
111622 AC2.1: User Story 111622
111622 AC3.1: User Story 111622
111622 AC4.1: User Story 111622
111622 AC5.1: User Story 111622
111623 AC1.1: User Story 111623
111623 AC2.1: User Story 111623
111623 AC3.1: User Story 111623
111623 AC4.1: User Story 111623
111623 AC5.1: User Story 111623
111624 AC1.1: User Story 111624
111624 AC2.1: User Story 111624
111624 AC3.1: User Story 111624
111624 AC4.1: User Story 111624
111624 AC5.1: User Story 111624
111625 AC1.1: User Story 111625
111625 AC2.1: User Story 111625
111625 AC2.2: User Story 111625
111625 AC3.1: User Story 111625
111625 AC4.1: User Story 111625
111625 AC5.1: User Story 111625
118148 AC1.1: User Story 118148
118148 AC2.1: User Story 118148
118148 AC3.1: User Story 118148
118148 AC4.1: User Story 118148
118148 AC5.1: User Story 118148
118148 AC6.1: User Story 118148
118148 AC7.1: User Story 118148
118150 AC1.1: User Story 118150
118150 AC2.1: User Story 118150
118150 AC3.1: User Story 118150
118150 AC4.1: User Story 118150
118150 AC5.1: User Story 118150
118150 AC6.1: User Story 118150
118150 AC7.1: User Story 118150

- Approve
- Reject
- Review First

Response: Approve

Status: answered

Test cases: (none yet)

### DQ-TC-PUSH-001

Question: The create for test case 103849 AC1.1 in organization Heartstream, project Day 2, returned HTTP 401. The Test Case was not created and was not added to the Finance test plan. The token is not recorded here.

Response: 

Status: open

Test cases: (none yet)

## Coverage

| User story | Acceptance criterion | Path | Test case |
| --- | --- | --- | --- |
| 103849 | AC1 | Happy | 103849 AC1.1 — Vendor setup is configured per legal entity |
| 103849 | AC2 | Happy | 103849 AC2.1 — Invoice matching policy is defined with tolerances |
| 103849 | AC3 | Happy | 103849 AC3.1 — AP parameters enforce mandatory invoice fields |
| 103849 | AC4 | Happy | 103849 AC4.1 — AP policies are documented and aligned to SOX |
| 103849 | AC5 | Happy | 103849 AC5.1 — Heartstream AP lead signs off the setup |
| 103850 | AC1 | Happy | 103850 AC1.1 — PO and non-PO invoices are posted with dimensions |
| 103850 | AC2 | Happy | 103850 AC2.1 — Invoice approval routes by amount and cost center |
| 103850 | AC3 | Negative | 103850 AC3.1 — Duplicate invoice numbers are blocked |
| 103850 | AC4 | Happy | 103850 AC4.1 — Credit and debit memos link to original invoices |
| 103850 | AC5 | Happy | 103850 AC5.1 — GR/IR is reported and reconciled |
| 103850 | AC6 | Happy | 103850 AC6.1 — Booking corrections use controlled journals |
| 103851 | AC1 | Happy | 103851 AC1.1 — Payment proposals are reviewed before approval |
| 103851 | AC2 | Happy | 103851 AC2.1 — Regular, manual, and rush payments are approved |
| 103851 | AC3 | Happy | 103851 AC3.1 — Down payments settle against the final invoice |
| 103851 | AC4 | Happy | 103851 AC4.1 — Open invoices settle automatically |
| 103851 | AC4 | Happy | 103851 AC4.2 — Partial settlements are supported |
| 103851 | AC5 | Happy | 103851 AC5.1 — Payment files are generated through SK Global |
| 103851 | AC6 | Happy | 103851 AC6.1 — Payments reverse with an audit trail |
| 103852 | AC1 | Happy | 103852 AC1.1 — Aging, open transactions, and payment history are available |
| 103852 | AC2 | Happy | 103852 AC2.1 — Vendor debit balances are followed up |
| 103852 | AC3 | Happy | 103852 AC3.1 — Vendor inquiries are answered from transaction views |
| 103852 | AC4 | Happy | 103852 AC4.1 — AP subledger reconciles to the control account |
| 103852 | AC5 | Happy | 103852 AC5.1 — AP KPIs are available in Power BI |
| 103854 | AC1 | Happy | 103854 AC1.1 — Email and PDF invoices become pending invoices |
| 103854 | AC2 | Happy | 103854 AC2.1 — Captured header and line data is validated |
| 103854 | AC2 | Negative | 103854 AC2.2 — Capture exceptions are routed to AP |
| 103854 | AC3 | Happy | 103854 AC3.1 — Invoices inside tolerance post without touch |
| 103854 | AC4 | Negative | 103854 AC4.1 — Mismatches are held and can be resolved |
| 103854 | AC5 | Happy | 103854 AC5.1 — Automation rate and exceptions can be reported |
| 103855 | AC1 | Happy | 103855 AC1.1 — Self-billing is supported for the agreed events |
| 103855 | AC2 | Happy | 103855 AC2.1 — Self-billing invoices generate from the event |
| 103855 | AC3 | Happy | 103855 AC3.1 — Self-billing documents are sent to the vendor |
| 103855 | AC4 | Happy | 103855 AC4.1 — Self-billing postings settle the vendor balance |
| 103855 | AC5 | Happy | 103855 AC5.1 — Self-billing vendors are flagged on the master |
| 103857 | AC1 | Happy | 103857 AC1.1 — Agreements are sent for eSignature via DocuSign |
| 103857 | AC2 | Happy | 103857 AC2.1 — Signed documents are linked on the D365 vendor |
| 103857 | AC3 | Happy | 103857 AC3.1 — Onboarding status shows sent, signed, or declined |
| 103857 | AC4 | Negative | 103857 AC4.1 — Payment activation waits for signed documents |
| 103857 | AC5 | Negative | 103857 AC5.1 — Integration errors are logged and alerted |
| 103858 | AC1 | Happy | 103858 AC1.1 — Contract manufacturers see only assigned BOMs |
| 103858 | AC2 | Conditional | 103858 AC2.1 — A BOM export is generated for one supplier |
| 103858 | AC3 | Happy | 103858 AC3.1 — Supplier access is removed when the relationship ends |
| 103858 | AC4 | Happy | 103858 AC4.1 — Access and export activity is logged |
| 103858 | AC5 | Happy | 103858 AC5.1 — Ownership is confirmed before build |
| 111622 | AC1 | Happy | 111622 AC1.1 — Vendor requests collect mandatory master data |
| 111622 | AC2 | Happy | 111622 AC2.1 — A duplicate check runs before creation |
| 111622 | AC3 | Happy | 111622 AC3.1 — Bank details are approved before payment |
| 111622 | AC4 | Happy | 111622 AC4.1 — The vendor is assigned to a group and legal entity |
| 111622 | AC5 | Happy | 111622 AC5.1 — Onboarding documents from DocuSign are attached |
| 111623 | AC1 | Happy | 111623 AC1.1 — Master-data changes go through approval |
| 111623 | AC2 | Conditional | 111623 AC2.1 — Emergency changes get a later review |
| 111623 | AC3 | Happy | 111623 AC3.1 — Vendors can be blocked or unblocked with a reason |
| 111623 | AC4 | Happy | 111623 AC4.1 — A deletion mark can be removed |
| 111623 | AC5 | Happy | 111623 AC5.1 — Changes keep before and after values |
| 111624 | AC1 | Happy | 111624 AC1.1 — Vendor groups and classifications are defined |
| 111624 | AC2 | Happy | 111624 AC2.1 — Each group maps to a profile and payment terms |
| 111624 | AC3 | Happy | 111624 AC3.1 — Procurement categories are linked to vendors |
| 111624 | AC4 | Happy | 111624 AC4.1 — Classification is mandatory when a vendor is created |
| 111624 | AC5 | Happy | 111624 AC5.1 — Reports filter by classification |
| 111625 | AC1 | Happy | 111625 AC1.1 — The approved supplier list is kept by category |
| 111625 | AC2 | Negative | 111625 AC2.1 — Orders to non-approved vendors are blocked |
| 111625 | AC2 | Conditional | 111625 AC2.2 — Orders to non-approved vendors are warned |
| 111625 | AC3 | Happy | 111625 AC3.1 — Certifications store an expiry and an alert |
| 111625 | AC4 | Happy | 111625 AC4.1 — Veeva quality status is considered as agreed |
| 111625 | AC5 | Happy | 111625 AC5.1 — Approved-supplier changes are logged |
| 118148 | AC1 | Happy | 118148 AC1.1 — Open PO report layout follows the HS format |
| 118148 | AC2 | Happy | 118148 AC2.1 — Open PO report shows the stated line details |
| 118148 | AC3 | Happy | 118148 AC3.1 — Open PO report shows receipt, remainder, and accrual |
| 118148 | AC4 | Happy | 118148 AC4.1 — Open PO report shows accrue or non-accrue |
| 118148 | AC5 | Happy | 118148 AC5.1 — Open PO report filters include company US55 |
| 118148 | AC6 | Happy | 118148 AC6.1 — Open PO report totals match D365 F&O transactions |
| 118148 | AC7 | Happy | 118148 AC7.1 — Open PO output meets the HS-approved requirements |
| 118150 | AC1 | Happy | 118150 AC1.1 — YTD AP aged layout follows the HS format |
| 118150 | AC2 | Happy | 118150 AC2.1 — YTD AP aged report shows document details |
| 118150 | AC3 | Happy | 118150 AC3.1 — YTD AP aged report shows the stated aging buckets |
| 118150 | AC4 | Happy | 118150 AC4.1 — YTD AP aged report breaks out vendor, GL, and document type |
| 118150 | AC5 | Happy | 118150 AC5.1 — YTD AP aged report filters by entity, vendor, period, and currency |
| 118150 | AC6 | Happy | 118150 AC6.1 — YTD AP aged totals match the AP control account |
| 118150 | AC7 | Happy | 118150 AC7.1 — YTD AP aged output meets the HS-approved requirements |
