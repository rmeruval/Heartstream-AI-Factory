# User Story Excel to user-story test case extraction

> From `/generate-test-cases-from-user-stories`. Intake-safety exit 0. MSD rulebook only.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-19 |
| Public workbook | `artifacts/intake/test_cases/2026-11-19-C&AM-test-cases.xlsx` |

## Source stories

| Locator | ID | Title | Area Path | Confidence |
|---------|----|-------|-----------|------------|
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-2 | 83027 | Create and Maintain Direct Customer Contacts Linked to Approved Accounts | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-3 | 116761 | Authorized Customer Master users can create direct customer accounts in Dynamics 365. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-4 | 116762 | Sales users can prepare pricing and quotations before full customer onboarding is completed. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-5 | 116763 | Mandatory customer validations are completed before an order is placed. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-6 | 116764 | Each legal organization is represented by a single account wherever possible. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-7 | 116765 | Dynamics 365 identifies potential duplicate accounts and contacts before new records are created. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-8 | 116766 | Users can maintain multiple contacts under an account with defined functional roles. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-9 | 116767 | Sales users can capture deal-specific contact roles for each opportunity. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-10 | 116768 | Sales users can view relevant customer service history in read-only mode. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-11 | 116769 | Sales users validate the lead and select an approved customer account before qualification. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-12 | 116770 | Approved customer master data is synchronized with downstream ERP and order systems. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-13 | 116771 | Changes to governed customer master data are recorded in an auditable history. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-14 | 116772 | Customer onboarding requirements are applied according to customer type and region. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-15 | 116773 | Commercial Operations users have controlled cross-functional access to sales, marketing, and service data. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-16 | 116774 | Sales users can request customer account creation from the lead record. | Day 2\CRM\Lead to Opportunity\Sales | explicit |
| OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-17 | 116775 | Sales users can qualify a lead only after selecting an approved customer account. | Day 2\CRM\Lead to Opportunity\Sales | explicit |

## Supplemental inputs

| Source type | Path | Used | Post-workshop clarification? |
|-------------|------|------|------------------------------|
| Primary User Story CSV | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv | Yes | No |
| Consultant story excel | not supplied | No | No |
| Clarification file(s) | not supplied | No | No |
| Workshop prerequisite KB | not supplied | No | No |
| Transcript | not supplied | No | No |

Application / ISV is CRM. The Area Path on every row is `Day 2\CRM\Lead to Opportunity\Sales`. Several stories also name Dynamics 365 or CRM. Playwright steps use `.cursor/skills/crm-sitemap-map/SKILL.md` and `.cursor/skills/ps-step-improviser/SKILL.md`. Feature title was blank on the extracted stories, so the approval question lists the User Story id only. Story ids were matched by title to `artifacts/intake/user_stories/2026-11-17-bpm5-ado-push-result-v3.json`.

## Story plan

| Scenario | User Story | Positive | Exception |
|----------|------------|----------|-----------|
| 1 | 83027 | TC01-P01 | TC01-N01, TC01-N02, TC01-N03 |
| 2 | 116761 | TC02-P01 | TC02-N01 |
| 3 | 116762 | TC03-P01 | TC03-N01 |
| 4 | 116763 | TC04-P01 | TC04-N01, TC04-N02, TC04-N03 |
| 5 | 116764 | TC05-P01 | TC05-N01 |
| 6 | 116765 | TC06-P01 | TC06-N01, TC06-N02 |
| 7 | 116766 | TC07-P01 | (none) |
| 8 | 116767 | TC08-P01 | (none) |
| 9 | 116768 | TC09-P01 | TC09-N01 |
| 10 | 116769 | TC10-P01 | TC10-N01, TC10-N02 |
| 11 | 116770 | TC11-P01 | TC11-N01 |
| 12 | 116771 | TC12-P01 | TC12-N01 |
| 13 | 116772 | TC13-P01 | TC13-N01 |
| 14 | 116773 | TC14-P01 | TC14-N01 |
| 15 | 116774 | TC15-P01 | TC15-N01 |
| 16 | 116775 | TC16-P01 | TC16-N01, TC16-N02 |

## Playwright gaps

A full TS sequence leaves the gap unset. TC12-P01 has no gap: account and contact Audit History columns are recorded. Every other case records one observation in Comments on its last step.

On 2026-11-19 the signed-in Sales Hub showed New Contact and New Account. TC01-P01 now reads Company, First Name, Last Name, Job Title, Preferred Method of Contact, Address 1: Street 1, Business Phone, Mobile Phone, and Email. TC02-P01 now clicks New and reads the New Account fields, including Relationship Type. TC02-N01 no longer says Accounts has no New. TC03-P01 reads Relationship Type, whose options include Prospect. Azure DevOps Test Cases 2544–2580 were not updated.

| Test Case ID | Observation |
|--------------|-------------|
| TC01-P01 | New Contact has no field labeled Account; New Contact shows Address 1: Street 1 and has no visible country/region field; Contacts has no quick create on an account, opportunity, or lead; Contacts has no business role field |
| TC01-N01 | New Contact has no account field and has no save refusal for a missing account |
| TC01-N02 | Contacts has no duplicate dialog and has no open-existing-contact action |
| TC01-N03 | Contacts has no duplicate dialog and does not ask for a permission before another save |
| TC02-P01 | Account Summary has no source field; ZINFI is not on the sitemap |
| TC02-N01 | Accounts has no recorded refusal for an unauthorized user |
| TC03-P01 | Accounts has no Prospect view; Quotes has no Prospect status; Price Lists has no Prospect status |
| TC03-N01 | Orders has no prospect onboarding check; the quote command bar has no Create Order |
| TC04-P01 | Accounts has no legal, tax, or credit completion status; Orders has no legal, tax, or credit completion status |
| TC04-N01 | Orders has no missing-check hold |
| TC04-N02 | Orders has no failed-check message and has no action to resolve it |
| TC04-N03 | Orders has no expired-check hold |
| TC05-P01 | Accounts has no legal name field; Accounts has no Merge |
| TC05-N01 | Accounts has no duplicate warning before another legal entity record |
| TC06-P01 | Duplicate detection rules do not name address, website, or DBA; Accounts has no duplicate dialog; Contacts has no duplicate dialog |
| TC06-N01 | Duplicate records found has Merge, Ignore and save, and Cancel, and has no select-existing-record action |
| TC06-N02 | Ignore and save does not ask for a permission or a reason |
| TC07-P01 | Associated Contacts has no business role; Contacts has no business role |
| TC08-P01 | Opportunity Summary has a Contact field, not stakeholder roles for decision maker, sponsor, technical contact, or signer |
| TC09-P01 | Account Cases has no recorded case columns; Cases has no recorded field-security block |
| TC09-N01 | Cases has New Case and has no recorded block on edit, close, or delete |
| TC10-P01 | Qualify lead does not show a selected approved account; Lead qualified links a contact and an opportunity and does not show a link back to the originating lead |
| TC10-N01 | Qualify lead has Close and Qualify and has no block for incomplete lead information or a missing approved account |
| TC10-N02 | Duplicate records found lists lead columns only and does not list account and contact match sections before Qualify |
| TC11-P01 | Account Summary has no receiving system ID or synchronization status; no downstream ERP page is on the Sales Hub sitemap |
| TC11-N01 | Accounts has no failed-message log, retry, or synchronization status |
| TC12-N01 | Audit History has no retention period or access-policy setting |
| TC13-P01 | Account Summary has Relationship Type and has no customer type, partner type, region, document list, or government-customer exception |
| TC13-N01 | Accounts has no activation control and has no mandatory-item list |
| TC14-P01 | Check Access does not list a Commercial Operations role; Marketing Lists and Cases were not recorded as read-only |
| TC14-N01 | Cases has New Case; Marketing Lists has no recorded block on create, update, delete, or ownership change |
| TC15-P01 | The lead has no account-creation request; Task has Regarding and Owner and has no Customer Master team, request date, or requester |
| TC15-N01 | Activities has no duplicate-request flag; the lead has no account-creation request |
| TC16-P01 | Qualify lead shows No Account will be created upon qualification and does not show a selected approved account; the lead has no requester notification when the account is available |
| TC16-N01 | Qualify lead has no block for a missing active approved account |
| TC16-N02 | The lead has no notification for a rejected or returned account request |

## Provenance

| behavior_id | statement | source_locator | confidence |
|-------------|-----------|----------------|------------|
| TC-TC01-P01 | A direct customer contact is created with the agreed minimum details and later maintained | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-2#AC1-AC4-AC5 | explicit |
| TC-TC01-N01 | A contact save is refused when no account is linked | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-2#AC2 | explicit |
| TC-TC01-N02 | Duplicate detection lets the user open the existing contact | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-2#AC3-open | explicit |
| TC-TC01-N03 | Duplicate detection continues only with the required permission | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-2#AC3-permission | explicit |
| TC-TC02-P01 | An authorized customer-master user creates a direct customer account without using ZINFI | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-3#AC1-AC2-AC3-save | explicit |
| TC-TC02-N01 | An unauthorized user cannot create the direct customer account | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-3#AC3-unauthorized | explicit |
| TC-TC03-P01 | Pricing and a quotation are prepared while the record remains in Prospect status | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-4#AC1-AC2 | explicit |
| TC-TC03-N01 | A prospect cannot place an order until mandatory onboarding checks are complete | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-4#AC3 | explicit |
| TC-TC04-P01 | Legal, tax, credit, and required customer checks show a clear completion status | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-5#AC1 | explicit |
| TC-TC04-N01 | An order cannot proceed while a mandatory check is missing | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-5#AC2-missing | explicit |
| TC-TC04-N02 | An order cannot proceed while a mandatory check has failed | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-5#AC2-failed | explicit |
| TC-TC04-N03 | An order cannot proceed while a mandatory check is expired | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-5#AC2-expired | explicit |
| TC-TC05-P01 | One account holds the legal organization, its contacts, and its addresses | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-6#AC1-AC3 | explicit |
| TC-TC05-N01 | Users are warned about a possible existing account before another legal entity is created | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-6#AC2 | explicit |
| TC-TC06-P01 | Potential duplicate accounts and contacts are shown with enough detail to compare | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-7#AC1-AC2 | explicit |
| TC-TC06-N01 | The user selects the existing record when a duplicate match is shown | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-7#AC3-select | explicit |
| TC-TC06-N02 | The user continues past a duplicate only with the required permission and reason | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-7#AC3-reason | explicit |
| TC-TC07-P01 | Several contacts on one account keep a business role and an active status | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-8#AC1-AC2-AC3 | explicit |
| TC-TC08-P01 | An opportunity shows its stakeholders and their deal-specific roles | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-9#AC1-AC2-AC3 | explicit |
| TC-TC09-P01 | Sales users view relevant cases and service history from the customer record | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-10#AC1-AC2 | explicit |
| TC-TC09-N01 | Sales users cannot create, edit, close, or delete service records unless separately authorized | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-10#AC3 | explicit |
| TC-TC10-P01 | Qualification uses the selected account and does not create a new account | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-11#AC3-AC4 | explicit |
| TC-TC10-N01 | Qualification is blocked until required lead information and an active approved account are present | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-11#AC1 | explicit |
| TC-TC10-N02 | Duplicate lead, account, and contact matches are reviewed before qualification continues | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-11#AC2 | explicit |
| TC-TC11-P01 | Approved customer records store the receiving system ID and synchronization status in CRM | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-12#AC1-AC2 | explicit |
| TC-TC11-N01 | A failed synchronization is logged and retried without a duplicate customer | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-12#AC3 | explicit |
| TC-TC12-P01 | Account and contact audit history shows who changed a field, when, and the old and new values | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-13#AC1-AC2 | explicit |
| TC-TC12-N01 | Audit retention and access follow the agreed governance policy | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-13#AC3 | explicit |
| TC-TC13-P01 | Onboarding documents and validations follow the selected customer or partner type and region | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-14#AC1-AC2 | explicit |
| TC-TC13-N01 | Activation is prevented until mandatory onboarding items are complete or an authorized exception is recorded | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-14#AC3 | explicit |
| TC-TC14-P01 | Commercial Operations can edit assigned sales records and only view marketing and service transactions | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-15#AC1-AC2 | explicit |
| TC-TC14-N01 | Marketing and service create, update, delete, and ownership change stay blocked unless separately authorized | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-15#AC3 | explicit |
| TC-TC15-P01 | An account-creation request from the lead is sent with the lead reference and visible status | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-16#AC1-AC2-AC3 | explicit |
| TC-TC15-N01 | A duplicate open account-creation request for the same lead is prevented or flagged | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-16#AC4 | explicit |
| TC-TC16-P01 | Qualification links the opportunity and contact to the approved account and notifies the requester | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-17#AC1-AC2-AC4-AC5-available | explicit |
| TC-TC16-N01 | Lead qualification is blocked until an active approved account is selected | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-17#AC3 | explicit |
| TC-TC16-N02 | The requester is notified when the account request is rejected or returned | OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv#row-17#AC5-rejected | explicit |

## Open DQ

| ID | Condition | Blocking | Status | Question |
|----|-----------|----------|--------|----------|
| DQ-TC-EXC-007 | missing_exception_evidence | false | open | User Story 116766 states no constraint. What does the business do when filtering or identifying the active contact fails? |
| DQ-TC-EXC-008 | missing_exception_evidence | false | open | User Story 116767 states no constraint. What does the business do when showing stakeholders fails? |
| DQ-TC-OPT-001 | missing_optional_input | false | open | No consultant workbook, clarification file, workshop knowledge base, or transcript was supplied. |
| DQ-TC-APPROVAL-001 | human_package_approval | true | waived | Operator message: "Waive". |

## Workflow status

`workflow_status: COMPLETE`

blocking_row_count: 0

open_blocking_ids: (none)

gate_reason: clear

`DQ-TC-APPROVAL-001` is waived. Operator message: "Waive". Shape status is PASS, critical 0. Open DQ gate exit is 0.

ADO Test Cases 2544–2580 were created in Heartstream_agile. User Story relations did not attach because 83027, 115274, and 116761–116775 are not readable in that project.

## Validation

- [x] `scripts/validate-msd-test-case-xlsx.py` records `workflow_status` COMPLETE
- [x] Shape PASS, critical 0
- [x] No bootstrap execution-plan content copied into cells

