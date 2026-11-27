# MSD test-case extraction — AP Setup and Mgt — 2026-11-26

25 cases, one positive case per user story, plus an exception case only where the story or a stored clarification states a distinct constraint. Application / ISV for DQ-TC-APP-001 through DQ-TC-APP-007 is the operator sentence `Finance and Operations is the application for all these`. Stories that already named an integration keep that name beside Finance and Operations so the F&O sitemap can supply the navigation steps. Cited products that are not on the sitemap stay in Comments on the last step.

Waived rows store no rule: DQ-TC-GAP-007, DQ-TC-GAP-013, DQ-TC-GAP-014, DQ-TC-GAP-016, DQ-TC-GAP-018. AdobeSign governs eSignature for vendor agreements on 103857 (CQ-014 / BR-014). The acceptance criterion still names DocuSign, and both are quoted on TC07-P01. 111622 keeps DocuSign. 118336 acceptance criterion text is the word TBD.

| behavior_id | statement | source | confidence |
|-------------|-----------|--------|------------|
| TC-TC01-P01 | Legal-entity AP setup includes vendor groups, posting profiles, terms, cash discounts, methods of payment, matching policy, and mandatory fields Name and Order of precedence. | AP Setup and Mgt.csv#row-2; CQ-001; BR-001 | explicit |
| TC-TC02-P01 | PO and non-PO invoices, workflow routing, memos, GR/IR, and corrections are in the happy path. | AP Setup and Mgt.csv#row-3 | explicit |
| TC-TC02-N01 | A rejected invoice returns to the originator/submitter. | CQ-002; BR-002 | explicit |
| TC-TC02-N02 | A duplicate invoice number shows that the invoice number already exists. | AP Setup and Mgt.csv#row-3; CQ-003; BR-003 | explicit |
| TC-TC03-P01 | Supplier payments, including reversal, run in Finance and Operations with SK Global named in the source. | AP Setup and Mgt.csv#row-4 | explicit |
| TC-TC04-P01 | Accounts payable analysis uses Finance and Operations with Power BI named in the source. | AP Setup and Mgt.csv#row-5 | explicit |
| TC-TC05-P01 | OCR capture posts when 2-way/3-way matching passes. | AP Setup and Mgt.csv#row-6; CQ-004; BR-004 | explicit |
| TC-TC05-N01 | Mismatches are held. | AP Setup and Mgt.csv#row-6 | explicit |
| TC-TC06-P01 | Self-billing is exercised in Finance and Operations. Self-billing is not on the sitemap. | AP Setup and Mgt.csv#row-7; DQ-TC-APP-003 | explicit |
| TC-TC07-P01 | Vendor-agreement eSignature is governed by AdobeSign. The criterion text also says DocuSign. Data elements are Vendor ID, Vendor name, legal entity, Agreement ID, Signer name, and Document type. | AP Setup and Mgt.csv#row-8; CQ-005; CQ-006; CQ-014; BR-005; BR-006; BR-014 | explicit |
| TC-TC07-N01 | An unsigned agreement cannot be activated for payment. | AP Setup and Mgt.csv#row-8 | explicit |
| TC-TC07-N02 | Integration errors are logged and alerted. Sync-failure handling was waived and is not stated. | AP Setup and Mgt.csv#row-8 | explicit |
| TC-TC08-P01 | Controlled BOM access is stated, and the source State is Removed. | AP Setup and Mgt.csv#row-9; CQ-007; CQ-008; CQ-009; BR-007; BR-008; BR-009 | explicit |
| TC-TC08-N01 | Access is revoked when the supplier relationship ends. | AP Setup and Mgt.csv#row-9 | explicit |
| TC-TC09-P01 | A new supplier is created with bank, assignment, and DocuSign documents. | AP Setup and Mgt.csv#row-10 | explicit |
| TC-TC09-N01 | A rejected request does not create the vendor. | CQ-010; BR-010 | explicit |
| TC-TC09-N02 | A duplicate vendor is notified that the vendor already exists and the record is not created. | CQ-011; BR-011 | explicit |
| TC-TC10-P01 | Active-supplier changes, hold, and unmark are logged. Roles were waived and are not named. | AP Setup and Mgt.csv#row-11; DQ-TC-APP-005 | explicit |
| TC-TC10-N01 | A rejected change is not applied and existing data remains. | CQ-012; BR-012 | explicit |
| TC-TC11-P01 | Vendor classifications are defined in Finance and Operations. | AP Setup and Mgt.csv#row-12; DQ-TC-APP-006 | explicit |
| TC-TC12-P01 | Certifications and the approved supplier list are tracked with Veeva QMS named in the source. | AP Setup and Mgt.csv#row-13 | explicit |
| TC-TC12-N01 | A purchase order to a vendor that is not approved for the item is blocked. | CQ-013; BR-013 | explicit |
| TC-TC13-P01 | The Open PO report criteria are quoted. The report page is not on the sitemap. | AP Setup and Mgt.csv#row-14 | explicit |
| TC-TC14-P01 | The year-to-date aged report criteria are quoted. HS aging buckets are not on the vendor aging report. Roles were waived. | AP Setup and Mgt.csv#row-15 | explicit |
| TC-TC15-P01 | The paid vendor invoice report criterion text is TBD. Report content is not invented. | AP Setup and Mgt.csv#row-16; DQ-TC-APP-007 | explicit |
