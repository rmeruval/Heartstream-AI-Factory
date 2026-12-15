# Dummy test data for US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2

Source: `US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2.xlsx`, sheet `Test Cases`.

A column is included only when the sample load template marks it mandatory for that entity, or when a test case requires that value. Optional template columns (credit limit, industry, price list, currency, address, product) are not filled. No case requires them.

Account and Contact mandatory columns are taken from `Updated D365-CRM Sample Load_DataMigration_Template_v1.0.xlsx`.

- Account, required to create: Owner (`ownerid`), Status (`statecode`).
- Contact, required to create: Owner (`ownerid`).

The account name is not mandatory on the template. It is included because TC-83027-001 names the record the tester must select. First Name and Last Name are not mandatory on the template. They are included because the cases require them, either as values to type or as the name used to reopen the record.

Security role text on every case is Not Confirmed (Q-83027-01). No role record is created. The signed-in person is the Owner, because Owner is mandatory and the case does not name a user.

## Records to create before execution

Create the account first. Contact Owner is the signed-in tester. Do not set Role, Email, or Phone on these existing contacts. The cases that change those fields set them during the test.

### Account used by the create cases

Used by TC-83027-001, TC-83027-003, TC-83027-004, TC-83027-005, TC-83027-007, TC-83027-009, TC-83027-010, TC-83027-017, and TC-83027-021.

The name uses an en dash, U+2013, as written in TC-83027-001. The search text in that case is `QA Test Account`.

| Display Name | Logical Name | Value | Why this field |
|---|---|---|---|
| Account Name | `name` | QA Test Account – Active | TC-83027-001 requires this record |
| Status | `statecode` | Active | Required to create the account, and the case requires Active |
| Owner | `ownerid` | Signed-in tester | Required to create the account |

### Inactive account

Used by TC-83027-018. That case is Blocked - Pending Clarification (Q-83027-08). The case requires an account with Status = Inactive and does not give it a name. The name below is the search text for that record.

| Display Name | Logical Name | Value | Why this field |
|---|---|---|---|
| Account Name | `name` | QA Test Account – Inactive | The case requires an inactive account the tester can search for |
| Status | `statecode` | Inactive | Required to create the account, and the case requires Inactive |
| Owner | `ownerid` | Signed-in tester | Required to create the account |

### Contacts that must already exist

These are the cases whose setup says an existing contact is available. Each row is a separate contact so a deactivate or a duplicate check does not change the other cases.

| Case | First Name | Last Name | Owner | Also required by the case |
|---|---|---|---|---|
| TC-83027-012, TC-83027-013, TC-83027-015, TC-83027-016 | QA83027 | Existing | Signed-in tester | An existing editable contact. TC-83027-013 and TC-83027-016 are blocked |
| TC-83027-014 | QA83027 | TC014 | Signed-in tester | Status = Active. The contact sheet does not list Status. The case requires the record to be Active before Deactivate |
| TC-83027-022 | QA83027 | TC022 | Signed-in tester | An existing contact as the duplicate baseline. The case is blocked. Matched fields are Not Confirmed, so no email or phone is stored |

Logical names for the name columns: First Name `firstname`, Last Name `lastname`, Owner `ownerid`.

## Values the tester enters during the case

These contacts are not created in advance. The case creates them. Where the case says email or phone, one email is enough. Phone is left blank on those rows.

Country/Region is not on the Contact field sheet. The value to select is USA, the sample value on the Address sheet's Country/Region field. No contact logical name is added for it.

| Case | First Name | Last Name | Account | Email | Business Phone | Mobile Phone | Country/Region | Entered later in the case |
|---|---|---|---|---|---|---|---|---|
| TC-83027-001 | QA83027 | TC001 | QA Test Account – Active | qa83027.tc001@example.com | | | USA | |
| TC-83027-002 | QA83027 | TC002 | blank | qa83027.tc002@example.com | | | USA | |
| TC-83027-003 | QA83027 | TC003 | QA Test Account – Active | qa83027.tc003@example.com | blank | blank | USA | |
| TC-83027-004 | QA83027 | TC004 | QA Test Account – Active | blank | 5550108304 | | USA | |
| TC-83027-005 | QA83027 | TC005 | QA Test Account – Active | blank | blank | blank | USA | Blocked (Q-83027-02) |
| TC-83027-007 | QA83027 | TC007 | originating account, not typed | qa83027.tc007@example.com | | | | Open QA Test Account – Active, then Quick Create |
| TC-83027-009 | QA83027 | TC009 | QA Test Account – Active | qa83027.tc009@example.com | | | USA | Inside Sales user. Exact role name is Not Confirmed |
| TC-83027-010 | QA83027 | TC010 | QA Test Account – Active | qa83027.tc010@example.com | | | USA | Blocked until Customer-Master is defined (Q-83027-01) |
| TC-83027-017 | QA83027 | TC017 | QA Test Account – Active | qa83027.tc017@example.com | | | USA | |
| TC-83027-018 | QA83027 | TC018 | QA Test Account – Inactive | qa83027.tc018@example.com | | | USA | Blocked (Q-83027-08). Used only if the inactive account can be selected |
| TC-83027-020 | QA83027 | TC020 | | qa83027.tc020@example.com | | | USA | Blocked (Q-83027-10). Leave Contact Type unset. Choice values are Not Confirmed |
| TC-83027-021 | QA83027 | TC021 | QA Test Account – Active | qa83027.tc021@example.com | | | USA | Blocked (Q-83027-11). Do not type Owner. The case reads whatever the form assigns |

### TC-83027-006 length values

Entered on a new contact during the case. No account and no country. The steps do not ask for them. Lengths are the maximums stated in the case: 50, 50, 100, 50, and 50.

| Field | Value | Length |
|---|---|---|
| First Name | `QA83027-TC006-FIRST-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA` | 50 |
| Last Name | `QA83027-TC006-LAST-BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB` | 50 |
| Email | `tc83027.006.cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc@example.com` | 100 |
| Mobile Phone | `11111111111111111111111111111111111111111111111111` | 50 |
| Business Phone | `22222222222222222222222222222222222222222222222222` | 50 |

### Values set on the existing contact during the case

| Case | Record | Field | Value | When |
|---|---|---|---|---|
| TC-83027-012 | QA83027 Existing | Role (`accountrolecode`) | Decision Maker, then Employee | After the record is open. Save after each change |
| TC-83027-013 | QA83027 Existing | Functional Role | Technical Contact | Blocked (Q-83027-06). The dictionary excerpt has no logical name for this field. Do not store the value unless the field is present |

TC-83027-015 requires a change to one communication preference. The case does not name the field or the new value, so no preference value is written.

### Lead used by TC-83027-008

The sample load file has no Lead sheet. These are the fields the Lead form marks required. The existing lead `Lead83027008` already has Topic and Last Name. Company (`msdyn_company`) is required and was blank. The lookup search returned Heartstream US (HSUS), the Company value earlier contact forms showed for that same lookup. Parent account `QA Test Account – Active` is already on the lead. First Name and Company Name are business-recommended on the form, and this case does not name them, so they stay blank. Field mapping after qualification remains Q-83027-03.

| Display Name | Logical Name | Value | Why this field |
|---|---|---|---|
| Topic | `subject` | QA Lead 83027008 | Required on the Lead form |
| Last Name | `lastname` | Lead83027008 | Required on the Lead form |
| Company | `msdyn_company` | Heartstream US | Required on the Lead form and was blank |

## Cases with no data row

| Case | Why no values are written |
|---|---|
| TC-83027-011 | Blocked. The unauthorised role is Not Confirmed (Q-83027-04). The pretest says no test data is confirmed |
| TC-83027-016 | Blocked. Governed fields are not named (Q-83027-07). The existing contact `QA83027 Existing` is the record to open once the field list exists |
| TC-83027-019 | Blocked. The pretest says no test data was supplied (Q-83027-09) |
| TC-83027-022 | Blocked. The baseline contact is `QA83027 TC022`. The fields a duplicate must match are Not Confirmed (Q-83027-12), so no second contact is written |
