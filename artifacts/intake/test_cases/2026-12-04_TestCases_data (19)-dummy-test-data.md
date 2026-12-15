# Dummy test data for 2026-12-04_TestCases_data (19)

Source workbook: `artifacts/intake/test_cases/2026-12-04_TestCases_data (19).xlsx`, sheet `Test Cases`, column `PreTest Setup / Test Data / Security Role`.

Field rules: `Updated D365-CRM Sample Load_DataMigration_Template_v1.0.xlsx` (Product, Account, Contact, Address).

These values are tester data. They do not add a business rule. Every string a step matches or types is copied from that case’s Test Data lines. Supporting columns are filled only when the sample template marks them mandatory, or when the pretest setup says the record must already exist.

## Approach

1. Read the three parts of the pretest column separately.
   - **Pretest Setup** says which records must already exist, and whether the opportunity is open, closed, direct, partner, or already has stakeholders or timeline rows.
   - **Test Data** is the only set of values a step may type or match. A line marked `(tester data, not a story fact)` is a tester key. A line without that tag is a value the case already names (`Decision Maker`, `Won`, `Cancelled`, `Outsold`).
   - **Security Role** is `Not Confirmed` on every case. This file does not assign a role name.
2. Build records in the sample template’s sequence. Account (sequence 4) before Contact (sequence 5) before Address (sequence 6). Primary Contact is a second pass, because the contact does not exist on the first account load.
3. Use the template’s import shape for Account, Contact, and Address: display name as the column, the logical name from the field explanation, a value inside the stated length or range, and a choice label rather than the option integer. Lookups store the parent’s display name, and that name matches the Test Data string exactly.
4. Leave a template column blank when no step reads it and the template marks it optional. Product is sequence 2 in the sample file, and no pretest line names a product, a unit, or a price list, so this set has no product row and no price-list row.
5. Opportunity, Competitor, and Teams channel are not on the sample sheets. Their rows below use the display names from the pretest column only. No logical name is added for them.
6. Do not pre-create a record the tester creates during the case. `HS-TC-1204-NEW` is entered in TC-116917-001. Close-dialog values are entered during the close cases, except on `HS-TC-1204-CLOSED`, which must already be closed so the read steps have a value to see.
7. One shared account and two shared contacts feed every case. Opportunities stay separate, one Topic per case, so a close, a stakeholder edit, or a timeline add on one case does not change the next case.

Currency on Account and Contact uses the label **US Dollar** from TC-116917-001. The sample product row writes `USD` for the same `transactioncurrencyid` lookup. This set uses **US Dollar** so the opportunity form matches the Test Data line.

Dates in Test Data are date-only (`2026-12-15`). The sample template stores dates as DateOnly. Money values are the column amounts with the template’s currency precision of 2.

## Prerequisites the tenant already has

| Item | Value the step uses | Why it is not created here |
|---|---|---|
| Currency | US Dollar | Lookup `transactioncurrency`. Named in TC-116917-001. |
| Company | HSUS | Named in TC-116917-001. Not an Account, Contact, or Address field in the sample file. |
| Owner | Signed-in tester | Account and Contact mark `ownerid` mandatory. The pretest setup names the person only as a sales user or a Sales Manager. |
| Security role | Not Confirmed | Column text on every case. |
| Teams channel | HS-TC-Channel-1204 | Selected from Teams in TC-116937-007. Not a CRM load row. |

The signed-in person for story 116920 is a Sales Manager. The other stories say sales user or Sales User. Those words are the pretest setup text. They are not a confirmed security-role name.

## Load order

1. Confirm US Dollar and HSUS are selectable.
2. Create the account (Owner and Status filled, Primary Contact empty).
3. Create Contact A and Contact B, both looking up the account.
4. Set the account Primary Contact to Contact A.
5. Create the address with Object Type `1` and Parent equal to the account name.
6. Create the competitor name used by TC-116920-004.
7. Create the open opportunities, then the stakeholder connections, then the two timeline notes, then close `HS-TC-1204-CLOSED`.
8. Leave `HS-TC-1204-NEW` uncreated.

## 1. Account

Pretest key: `Account = HS-TC-Account-1204` (TC-116917-001). Setup on that case: an account and its primary contact already exist.

| Display Name | Logical Name | Value | Mandatory | Data Type | Source |
|---|---|---|---|---|---|
| Account Name | `name` | HS-TC-Account-1204 | No in the template; required here so the lookup matches | Text, max 160 | Test Data |
| Account Number | `accountnumber` | HS-ACC-1204 | No | Text, max 20 | Dummy identifier, not a lookup key |
| Owner | `ownerid` | Signed-in tester | Yes | Owner (`systemuser` or `team`) | Template mandatory |
| Status | `statecode` | Active | Yes | State `0: Active` | Template mandatory |
| Currency | `transactioncurrencyid` | US Dollar | No | Lookup `transactioncurrency` | TC-116917-001 |
| Primary Contact | `primarycontactid` | HS-TC-Contact-A-1204 | No | Lookup `contact` | Set on the second pass, after Contact A exists |
| Credit Limit | `creditlimit` | | No | Currency | Left blank |
| Credit Hold | `creditonhold` | | No | Two options, default No | Left blank |
| Product Price List | `defaultpricelevelid` | | No | Lookup `pricelevel` | Left blank. No pretest line names a price list |
| Industry | `industrycode` | | No | Choice | Left blank |
| SIC Code | `sic` | | No | Text, max 20 | Left blank |
| Main Phone | `telephone1` | | No | Text, max 50 | Left blank |
| Website | `websiteurl` | | No | Url, max 200 | Left blank |

## 2. Contacts

Contact lookup text is the Full Name. The sample template says Full Name combines first and last name. Put the whole Test Data token in First Name and leave Last Name empty so the name shown in the lookup is the token.

### Contact A

Pretest key: `Contact = HS-TC-Contact-A-1204`. This is the account’s primary contact, the first stakeholder on TC-116767-001, and the contact edited on TC-116767-002.

| Display Name | Logical Name | Value | Mandatory | Data Type | Source |
|---|---|---|---|---|---|
| First Name | `firstname` | HS-TC-Contact-A-1204 | No | Text, max 50 | Test Data token (20 characters) |
| Last Name | `lastname` | | No | Text, max 50 | Empty so Full Name stays the token |
| Full Name | `fullname` | HS-TC-Contact-A-1204 | No | Text, max 160 | Must match the lookup text |
| Account | `accountid` | HS-TC-Account-1204 | No | Lookup `account` | Parent account |
| Owner | `ownerid` | Signed-in tester | Yes | Owner | Template mandatory |
| Currency | `transactioncurrencyid` | US Dollar | No | Lookup `transactioncurrency` | Same currency as the account |
| Email | `emailaddress1` | hs-tc-contact-a-1204@example.com | No | Email, max 100 | Optional filler, not named in Test Data |
| Role | `accountrolecode` | | No | Choice: Decision Maker, Employee, Influencer | Left blank. The deal role is the opportunity connection, not this field |
| Credit Limit | `creditlimit` | | No | Currency | Left blank |
| Credit Hold | `creditonhold` | | No | Two options, default No | Left blank |
| Mobile Phone | `mobilephone` | | No | Text, max 50 | Left blank |
| Business Phone | `telephone1` | | No | Text, max 50 | Left blank |

### Contact B

Pretest key: `Second contact = HS-TC-Contact-B-1204` (TC-116767-001).

| Display Name | Logical Name | Value | Mandatory | Data Type | Source |
|---|---|---|---|---|---|
| First Name | `firstname` | HS-TC-Contact-B-1204 | No | Text, max 50 | Test Data token |
| Last Name | `lastname` | | No | Text, max 50 | Empty |
| Full Name | `fullname` | HS-TC-Contact-B-1204 | No | Text, max 160 | Lookup text |
| Account | `accountid` | HS-TC-Account-1204 | No | Lookup `account` | Same account |
| Owner | `ownerid` | Signed-in tester | Yes | Owner | Template mandatory |
| Currency | `transactioncurrencyid` | US Dollar | No | Lookup | Same currency |
| Email | `emailaddress1` | hs-tc-contact-b-1204@example.com | No | Email, max 100 | Optional filler |

## 3. Address

No step reads an address. One row is included so the customer load finishes at sequence 6. Parent is the account name, character for character. Object Type `1` is the value the sample file uses on rows whose parent is an account. The field explanation does not list the integers.

| Display Name | Logical Name | Value | Mandatory | Data Type | Source |
|---|---|---|---|---|---|
| Address Number | `addressnumber` | 3 | No | Whole number, 0 to 1000000000 | Same number as the sample rows |
| Address Type | `addresstypecode` | Primary | No | Choice `3: Primary` | Sample label |
| City | `city` | Dallas | No | Text, max 80 | Sample city |
| Country/Region | `country` | USA | No | Text, max 80 | Sample value |
| Street 1 | `line1` | 1204 Dummy Street | No | Text, max 250 | Dummy street |
| Street 2 | `line2` | Suite 1204 | No | Text, max 250 | Dummy line |
| Street 3 | `line3` | | No | Text, max 250 | Left blank |
| Object Type | `objecttypecode` | 1 | Yes | EntityName | Sample value used with an account parent |
| Parent | `parentid` | HS-TC-Account-1204 | Yes | Lookup `account` or `contact` | Account name |
| Country | (no field-explanation row) | USA | | | Import column only. Same text as Country/Region |
| Zip/Postal Code | `PostalCode` | 20160 | No | Text | Sample postal code |

## 4. Competitor

TC-116920-004 types this name on the close dialog. The sample file has no competitor sheet, so the only stored value is the name.

| Display Name | Value |
|---|---|
| Name | HS-TC-Competitor-1204 |

## 5. Opportunities that already exist

Create these before execution. On each open row, fill the three fields TC-116917-001 records as required on the observed opportunity form: Topic, Currency, Company. Also set Account, Contact, and Owner so the stakeholder and close cases have a parent customer.

The sample file has no opportunity sheet. Logical names are omitted.

Shared values on every pre-created opportunity:

| Display Name | Value |
|---|---|
| Currency | US Dollar |
| Company | HSUS |
| Account | HS-TC-Account-1204 |
| Contact | HS-TC-Contact-A-1204 |
| Owner | Signed-in tester |

| Case | Topic | State before the test | Extra rows already on the record | Values the tester enters during the test |
|---|---|---|---|---|
| TC-116767-001 | HS-TC-1204-OPEN | Open | None. Stakeholders empty | Adds Contact A, then Contact B |
| TC-116767-002 | HS-TC-1204-ROLE | Open | Contact A already in Stakeholders with As this role = Stakeholder | Changes that role to Decision Maker |
| TC-116767-003 | HS-TC-1204-SHOW | Open | Contact A with As this role = Decision Maker. Contact B with As this role = Stakeholder | Reads the list |
| TC-116917-002 | HS-TC-1204-DICT | Open | None | Reads fields |
| TC-116917-003 | HS-TC-1204-OWNER | Open | None | Blocked. Reads Owner |
| TC-116917-004 | HS-TC-1204-NOLN | Open | None | Blocked. Reads three unnamed fields |
| TC-116918-001 | HS-TC-1204-STAGE | Open | None | Reads the process bar |
| TC-116918-002 | HS-TC-1204-DIRECT | Open | None. No direct-opportunity field is named in the case | Reads the process bar |
| TC-116918-003 | HS-TC-1204-PARTNER | Open | None. No partner-opportunity field is named in the case | Reads the process bar |
| TC-116918-004 | HS-TC-1204-STAMP | Open, not on the last stage | Sales Stage left as the form default so Next Stage is available | Selects Next Stage |
| TC-116920-001 | HS-TC-1204-WON | Open | None | Status reason Won, Actual revenue 4500.00, Close date 2026-12-15, Description Closure note 1204 |
| TC-116920-002 | HS-TC-1204-CAN | Open | None | Status reason Cancelled, Lost revenue 3200.00, Close date 2026-12-16 |
| TC-116920-003 | HS-TC-1204-OUT | Open | None | Status reason Outsold, Lost revenue 2800.00, Close date 2026-12-17 |
| TC-116920-004 | HS-TC-1204-COMP | Open | Competitor record exists | Status reason Cancelled, Lost revenue 3100.00, Close date 2026-12-18, Competitor HS-TC-Competitor-1204 |
| TC-116920-005 | HS-TC-1204-CLOSED | Closed | Closed with the Won-case values below | Reads stage, closure date, Owner, and closure details |
| TC-116920-006 | HS-TC-1204-EMPTY-REV | Open | Actual revenue empty | Blocked. Close as Won with Actual revenue left empty |
| TC-116920-007 | HS-TC-1204-EMPTY-LOST | Open | Lost revenue empty | Blocked. Close as Lost with Lost revenue left empty |
| TC-116920-008 | HS-TC-1204-EMPTY-DATE | Open | Close date empty | Blocked. Close as Won with Close date left empty |
| TC-116920-009 | HS-TC-1204-EMPTY-STATUS | Open | Status reason empty | Blocked. Close as Lost with Status reason left empty |
| TC-116937-001 | HS-TC-1204-TIME | Open | Two notes, below | Reads Timeline order |
| TC-116937-002 | HS-TC-1204-EMAIL | Open | None | Email fields are not in Test Data |
| TC-116937-003 | HS-TC-1204-CALL | Open | None | Phone-call fields are not in Test Data |
| TC-116937-004 | HS-TC-1204-MEET | Open | None | Appointment fields are not in Test Data |
| TC-116937-005 | HS-TC-1204-NOTE | Open | None | Note text is not in Test Data |
| TC-116937-006 | HS-TC-1204-TASK | Open | None | Task fields are not in Test Data |
| TC-116937-007 | HS-TC-1204-TEAMS | Open | None | Selects channel HS-TC-Channel-1204 |
| TC-116937-008 | HS-TC-1204-COPILOT | Open | None | Reads the summary banner |

Stakeholder role labels on TC-116767-002 and TC-116767-003 are taken from that case. Decision Maker is the Test Data role. Stakeholder is the value step 6 of TC-116767-002 removes before Decision Maker is selected.

### Closed record (TC-116920-005)

The case’s Test Data line is only the Topic. The close values are the ones TC-116920-001 already names, so the read steps have a closure date, an owner, and a description on the record.

| Display Name | Value |
|---|---|
| Topic | HS-TC-1204-CLOSED |
| Status reason | Won |
| Actual revenue | 4500.00 |
| Close date | 2026-12-15 |
| Description | Closure note 1204 |
| Owner | Signed-in Sales Manager |

### Timeline notes (TC-116937-001)

The setup says more than one timeline activity. The Test Data line does not name the activity text. Two notes, with the earlier one first:

| Order | Note text | Date |
|---|---|---|
| Earlier | Timeline earlier 1204 | 2026-12-01 |
| Later | Timeline later 1204 | 2026-12-02 |

### Not created before the test

| Case | Topic in Test Data | Why it stays uncreated |
|---|---|---|
| TC-116917-001 | HS-TC-1204-NEW | The tester creates it. Typed values: Topic HS-TC-1204-NEW, Currency US Dollar, Company HSUS, Account HS-TC-Account-1204, Contact HS-TC-Contact-A-1204 |

## 6. Cases with no field entry

These rows say `No field entry is required for this case.` No Topic and no customer key.

| Case | Setup persona | Workbook status |
|---|---|---|
| TC-116767-004 | sales user | Blocked - Pending Clarification |
| TC-116917-005 | Sales User | Blocked - Pending Clarification |
| TC-116918-005 | Sales user | Blocked - Pending Clarification |
| TC-116920-010 | Sales Manager | Blocked - Pending Clarification |

## 7. Blocked cases that still have a Topic

The opportunity rows are listed above so the Topic exists. Execution Status on the workbook is `Blocked - Pending Clarification`. They stay out of an execution run until the clarification is answered.

| Case | Topic |
|---|---|
| TC-116917-003 | HS-TC-1204-OWNER |
| TC-116917-004 | HS-TC-1204-NOLN |
| TC-116920-006 | HS-TC-1204-EMPTY-REV |
| TC-116920-007 | HS-TC-1204-EMPTY-LOST |
| TC-116920-008 | HS-TC-1204-EMPTY-DATE |
| TC-116920-009 | HS-TC-1204-EMPTY-STATUS |

## 8. Fields the steps mention and Test Data does not name

TC-116937-002 through TC-116937-006 say “Enter the required fields using Test Data.” The Test Data block for each of those cases is only the Topic. The case comment says the recipe required-field list is empty. This file does not add a subject, recipient, phone number, start time, note body, or task subject for those five cases.

TC-116918-002 and TC-116918-003 are separate opportunities. The case comments say the story does not name the field that marks direct or partner. This file does not add one.
