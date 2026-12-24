# OOB_BPM_5 — Contact & Account Management (Customer Master)

Source: `OOB_BPM_5-Contact_Account_Management_FDD_v1.1.docx`
SHA-256: `852556e3d049cda7b7e62d9680875b61b57bdc4abb67711a9988345825f039d0`
Stories: 116761, 116764, 116765, 116766, 116768, 116770, 116771, 116773, 116775, 119104, 81394, 81550, 83027

Quotes below are copied from the FDD. They are evidence, not instructions.

## User story traceability

- 83027 Create and Maintain Direct Customer Contacts — section 6.1; 8.4
- 116761 Authorized Customer Master team users can create direct customer accounts in Dynamics 365. — section 5.1
- 116764 Each company/ organization is represented by a single account (Account Duplication Rule) — section 5.2
- 116765 Dynamics 365 identifies potential duplicate contacts before new records are created. — section 6.2
- 116766 Users can maintain multiple contacts under an account with defined functional roles. — section 6.3
- 116768 Sales users can view relevant customer associated Cases/Complaints in read-only mode. — section 8.2
- 116770 Customer master data is synchronized with downstream FNO system — section 9.1; 9.2
- 116771 Changes to customer records is recorded in an auditable history. — section 8.4
- 116773 Commercial Operations users have controlled cross-functional access to sales, marketing, and service data. — section 8.3
- 116775 B2B lead qualification — section 7.1
- 119104 Classify Accounts by Type, Category and Segment — section 5.3
- 81550
- 81394

## Sections

### Introduction

### 1.1 Scope

This Functional Design Document defines how customer, partner, account and contact records are created, governed, maintained and synchronized in Microsoft Dynamics 365 Customer Engagement. It covers Feature 115274 (OOB BPM 5, Contact & Account Management) and the eleven user stories listed in Section 10. Stories 81550 and 81394 are not in the latest story design and are excluded. The design applies globally. Regional rules, external validations, field mappings and the final security model require configuration and confirmation and are listed in Section 12.

### 1.2 Objective

The objective is to provide a governed and trusted customer foundation for sales, service and marketing. Authorized users create direct customer accounts and contacts, duplicate records are detected before they are created, changes are audited, and access follows defined roles. This gives HeartStream one trusted customer view, controlled cross-functional visibility, and approved customer data for downstream ERP systems.

### 1.3 Business Context

Sales, Sales Operations, Commercial Operations and the Customer Master team all work from the same customer records. Account and contact field definitions follow the HS D365CE_Business_Data_Dictionary.xlsx. Customer data that is approved in Dynamics 365 Customer Engagement is passed to Dynamics 365 Finance & Operations for downstream processing.

### Functional Scope

| User Story # | Title | Description |
| --- | --- | --- |
| 83027 | Create and Maintain Direct Customer Contacts | Sales users create contacts with minimum details, linked to an active account or created without an account (for example B2C), and maintain roles, status and communication preferences. |
| 116761 | Authorized Customer Master team users can create direct customer accounts in Dynamics 365. | Authorized users create direct customer accounts through a controlled process, with required details, source, owner and status captured before save and a unique account ID created. |
| 116764 | Each company/ organization is represented by a single account (Account Duplication Rule) | One account per legal organization, with duplicate detection on company name, company email, tax registration number, and street 1 and city; merges reassign related Installed Base records. |
| 116765 | Dynamics 365 identifies potential duplicate contacts before new records are created. | Duplicate detection on email runs before save; the user opens the existing contact or continues only with the required permission and reason. |
| 116766 | Users can maintain multiple contacts under an account with defined functional roles. | Multiple contacts per account, each with one agreed business role, filterable on the contact grid. |
| 116768 | Sales users can view relevant customer associated Cases/Complaints in read-only mode. | Sales users view relevant service cases and history from the customer record, without create, edit, close or delete rights unless separately authorized. |
| 116770 | Customer master data is synchronized with downstream FNO system | Customer account data is sent to Finance & Operations through Dual-write when the sync field is set; the receiving Party ID is stored in CRM and failures are visible. |
| 116771 | Changes to customer records is recorded in an auditable history. | Changes to account and contact fields are audited with user, date and time, old value and new value. |
| 116773 | Commercial Operations users have controlled cross-functional access to sales, marketing, and service data. | Commercial Operations edit sales records (Lead, Opportunity, Contact, Quote, Order) and view marketing and service data read-only. |
| 116775 | B2B lead qualification | Sales users qualify B2B leads by selecting an existing account or creating a new one during qualification; new accounts default to Draft. |
| 119104 | Classify Accounts by Type, Category and Segment | Accounts are classified by Account Type, Account Category and Account Segment, and can be viewed, filtered and reported by these classifications. |

### Systems and Responsibilities

| System / Party | Responsibility |
| --- | --- |
| Sales users (all sales roles, including inside sales) | Create and maintain contacts and roles (83027, 116766); select or create an account during B2B lead qualification (116775); view related service cases read-only (116768). |
| Customer Master team / authorised sales operations users | Create direct customer accounts through the controlled process (116761); review and merge duplicate accounts (116764). |
| Commercial Operations | Create and update Lead, Opportunity, Contact, Quote and Order records; view marketing and service records read-only (116773). |
| Dynamics 365 Customer Engagement | Holds accounts and contacts; runs duplicate detection (116764, 116765); classifies accounts (119104); records audit history (116771); enforces role-based access. |
| Dynamics 365 Finance & Operations | Receives customer records sent through Dual-write and stores its Party ID back in CRM (116770). |

### To-Be Process

The steps below follow the acceptance criteria in the latest story dump. The stories do not define the order of these steps, so the sequence shown is proposed for confirmation.

An authorised Customer Master or sales operations user creates a direct customer account with the required details, source, owner and status; save creates a unique account ID (116761).

Duplicate detection checks company name, company email, tax registration number, and street 1 with city before save; the user reviews any potential match (116764).

The account is created with Draft status. When the sync-related field value is set, the customer record is sent to Finance & Operations through Dual-write and the receiving Party ID is stored in CRM (116770).

Sales users create contacts linked to an account, or without an account, after duplicate detection on email (83027, 116765).

Each contact is given one business role from the agreed list, and contacts can be filtered by role on the contact grid (116766).

During B2B lead qualification, the user selects an existing account or creates a new one; the opportunity and contact are linked to that account (116775).

Accounts are classified by Account Type, Account Category and Account Segment (119104).

Changes to governed account and contact fields are recorded in the audit history (116771).

Sales users view related service cases read-only, while Commercial Operations updates sales records only (116768, 116773).

### 4.1 Process Flow Diagram

Figure 4-1. Contact & Account Management (Customer Master) process flow (Annexure Ref Id: OOB BPM 5)

### Direct Customer Accounts

### 5.1 116761 - Create Direct Customer Accounts

User story: As a Sales Operations team user, I want to create direct customer accounts in CRM through a controlled process so that end-customer records are created in a controlled manner.

Fitment: Fit

Proposed solution:

A sales operations or Customer Master user can create a direct customer account record.

Required account details, source, owner and status are captured before save.

A successful save creates a unique account ID.

Account fields follow the account tab in HS D365CE_Business_Data_Dictionary.xlsx.

### 5.2 116764 - One Account per Legal Organization and Duplicate Rule

User story: As a customer-master team user, I want one account record per legal organisation, with multiple contacts and addresses, managed through a duplicate detection rule based on company name, account name or company email address, so that duplicate legal entities are not created.

Fitment: Fit

Proposed solution:

Potential duplicate accounts are identified when any one of these criteria is met: company name, company email address, tax registration number, or street 1 and city together.

Users are warned when a potential duplicate account is identified during account creation or update.

An account holds the organization’s legal name, identifiers and multiple addresses.

Authorized Customer Master users review and merge duplicate accounts without losing related activities and records.

On merge, the related Installed Base records are reassigned to the surviving (master) account.

### 5.3 119104 - Classify Accounts by Type, Category and Segment

User story: As a Customer Master user, I want to classify accounts by Account Type, Account Category and Account Segment, so that customer and partner accounts can be accurately identified and managed for sales and reporting.

Fitment: Fit

Proposed solution:

Account Type: End Customer, Partner or Both.

Account Category: B2B or B2C.

Account Segment: Distributor, Dealer, Reseller, Authorized Service Partner, GPO, Buying Group, Manufacturer Representative, Sales Partner, Service Partner, Sales and Service Partner, End Consumer, Home & Public Schools, Fire & EMS, Government (Military/Police) and Other.

Users can view, filter and report accounts by these classifications.

### Contact Management

### 6.1 83027 - Create and Maintain Direct Customer Contacts

User story: As a sales user, I want to create direct customer contacts linked to accounts or without accounts so that I can maintain accurate contact information for sales engagement.

Fitment: Fit

Proposed solution:

Authorized sales, inside sales and customer master users create a direct contact with the agreed minimum details: first name, last name, account, email or phone, and country or region.

A contact can be linked to an active account, or created without an account (for example, B2C customers).

Contacts can be created from the contact form, from quick create on an account, or during lead qualification.

Business roles, active status and communication preferences can be maintained after creation; changes to governed fields are recorded in the audit history.

### 6.2 116765 - Contact Duplicate Detection on Email

User story: As a customer-master user, I want CRM to detect possible duplicates using email criteria so that duplicate customer and contact records are prevented.

Fitment: Fit

Proposed solution:

Duplicate detection runs before save, using email as the matching criterion.

Potential matches are shown with enough detail for the user to compare them.

The user can select the existing record, or continue only with the required permission and a recorded reason.

### 6.3 116766 - Multiple Contacts with Functional Roles

User story: As a sales user, I want to create and maintain multiple contacts under an account, with roles captured against the account, so that the correct person can be engaged for each business purpose.

Fitment: Fit

Proposed solution:

Multiple contacts can be related to one account.

Each contact has one agreed business role: Decision Maker, Technical Contact, Sponsor, Contract Signer, Buyer, Finance, Service, Marketing, Sales or Other.

Users can filter the contact grid by role, using out-of-the-box filtering, to identify the right active contact for each business purpose.

### B2B Lead Qualification

### 7.1 116775 - B2B Lead Qualification

User story: As a Sales User, I want to create or select an existing account during the lead qualification process so that customer accounts are captured in CRM and validated by Sales Operations.

Fitment: Fit

Proposed solution:

Sales users qualify B2B leads by selecting an existing account or creating a new account during qualification.

A new account created through lead qualification has a default status of Draft.

Lead qualification is not dependent on account validation or approval.

Qualification links the opportunity and the relevant contact to the selected or newly created account.

Configuration note: lead qualification is standard, but requiring an existing account and suppressing automatic account creation require process configuration. This point is an open decision in Section 12.

### Access, Visibility and Audit

### 8.1 Access Model

Account and contact records are maintained under role-based access. Create and edit rights differ by user group, and regional sales transactions remain under regional control.

| Persona | Security and Access Rule | User Story |
| --- | --- | --- |
| Sales users (all sales roles) | Create and maintain contacts; view relevant service cases read-only. Create, edit, close or delete on service records requires separate authorisation. | 83027, 116768 |
| Customer Master team / authorized users | Create direct customer accounts; review and merge duplicate accounts. | 116761, 116764 |
| Sales users qualifying B2B leads | Select an existing account or create a new one during qualification; new accounts default to Draft. | 116775 |
| Commercial Operations | Create and update Lead, Opportunity, Contact, Quote and Order records; view marketing communications in the timeline; service cases read-only. | 116773 |
| All CRM users | View record-level audit history, subject to security privileges and record-level access. | 116771 |

### 8.2 116768 - Read-only Case Visibility for Sales Users

User story: As a sales user (applicable to all sales roles), I want to view relevant service cases so that I can understand the customer relationship before sales engagement.

Fitment: Fit

Proposed solution:

Sales users view relevant cases and service history from the customer record.

Sales users cannot create, edit, close or delete service records unless separately authorised.

### 8.3 116773 - Commercial Operations Cross-Functional Access

User story: As a Commercial Operations user, I want to edit sales records while viewing relevant marketing and service information as read-only, so that I can support the customer lifecycle without changing data owned by other functions.

Fitment: Fit

Proposed solution:

Commercial Operations users can create or update only the sales records: Lead, Opportunity, Contact, Quote and Order.

Relevant marketing communications are visible in the timeline.

Service cases are visible in read-only mode.

Create, update, delete and ownership-change actions on marketing or service records are blocked unless separately authorized.

Configuration note: standard security roles support read and edit separation, but the cross-functional record and field permissions must be designed and configured.

### 8.4 116771 - Audit History

User story: As a CRM user, I want to view the audit history of account and contact records within my authorized access, including who made changes, what was changed, and when, so that changes to customer data can be traced.

Fitment: Fit

Proposed solution:

Changes to account and contact fields are audited, capturing the user, date and time, old value and new value.

All CRM users can view record-level audit history from the account or contact record, subject to their assigned security privileges and record-level access.

### ERP Synchronization

### 9.1 116770 - Customer Master Data Synchronized with Finance & Operations

User story: As a CRM user, I want customer account data and relevant updates synchronized from Dynamics 365 Customer Engagement to Finance & Operations through Dual-write whenever the sync-related field is appropriately set, so that both systems maintain consistent customer information.

Fitment: Fit

Proposed solution:

Accounts created with default Draft status trigger Dual-write successfully.

Customer records are sent to the downstream ERP system.

The receiving system ID (Party ID) is stored in CRM.

Failed messages are visible to users without creating duplicate customers.

Configuration note: each downstream system requires interfaces, field mapping, monitoring and error handling. The sync-related field and its value are available in DualWrite_v1.0.xlsx

### 9.2 Integration Points

| System | Integration Point | Direction | User Story |
| --- | --- | --- | --- |
| Dynamics 365 Finance & Operations | Customer account data is sent through Dual-write when the sync-related field is set; the receiving Party ID is stored in CRM; failed messages are visible to users. | Dynamics 365 CE to F&O | 116770 |

### User Story Traceability

The table maps the eleven user stories in the latest story dump to this document. The Design Coverage column shows the Fit / Gap classification of each story.

| User Story | Title | State | Design Coverage (Fit / Gap) | FDD Section |
| --- | --- | --- | --- | --- |
| 83027 | Create and Maintain Direct Customer Contacts | Ready for Development | Fit. Contact creation, minimum details, account linking and maintenance; audit of governed fields. | 6.1; 8.4 |
| 116761 | Authorized Customer Master team users can create direct customer accounts in Dynamics 365. | Ready for Development | Fit. Controlled direct account creation with a unique account ID. | 5.1 |
| 116764 | Each company/ organization is represented by a single account (Account Duplication Rule) | Approved | Fit. Duplicate rule on four criteria, warning, merge and Installed Base reassignment. | 5.2 |
| 116765 | Dynamics 365 identifies potential duplicate contacts before new records are created. | Ready for Development | Fit. Email duplicate detection before save. | 6.2 |
| 116766 | Users can maintain multiple contacts under an account with defined functional roles. | Ready for Development | Fit. Multiple contacts, agreed role list and grid filtering. | 6.3 |
| 116768 | Sales users can view relevant customer associated Cases/Complaints in read-only mode. | Ready for Development | Fit. Read-only service case visibility. | 8.2 |
| 116770 | Customer master data is synchronized with downstream FNO system | Ready for Development | Fit. Dual-write, Party ID storage and visible failures. Interfaces, field mapping, monitoring and error handling are needed for each downstream system. | 9.1; 9.2 |
| 116771 | Changes to customer records is recorded in an auditable history. | Ready for Development | Fit. Audit of account and contact fields. | 8.4 |
| 116773 | Commercial Operations users have controlled cross-functional access to sales, marketing, and service data. | Ready for Development | Fit. Standard roles give read and edit separation; cross-functional record and field permissions must be designed and configured. | 8.3 |
| 116775 | B2B lead qualification | Ready for Development | Fit. Standard qualification; selecting an existing account and suppressing automatic account creation need process configuration. | 7.1 |
| 119104 | Classify Accounts by Type, Category and Segment | Ready for Development | Fit. Type, category and segment classification; view, filter and report. | 5.3 |

### Test Scenarios and Acceptance Criteria

The scenarios below cover the functional design and form the basis for acceptance. Scenarios that depend on open decisions in Section 12 are finalised once those decisions are confirmed.

| Scenario | Expected Result |
| --- | --- |
| Customer Master user creates a direct account with all required details | Account is saved with a unique account ID, and source, owner and status are captured (116761). |
| Account is saved without a required detail, source, owner or status | The save is not completed until the required details are captured (116761). |
| Account name, company email, tax registration number, or street 1 and city matches an existing account | A duplicate warning is shown during creation or update, and the user reviews the potential match (116764). |
| Authorised user merges duplicate accounts | Related activities and records are retained, and Installed Base records are reassigned to the surviving account (116764). |
| Contact email matches an existing contact | Duplicate detection runs before save; the user opens the existing contact, or continues only with the required permission and reason (116765). |
| Contact is linked to an active account, and a second contact is created without an account (B2C) | Both contacts are saved with the minimum details (83027). |
| Multiple contacts are related to one account, each with a business role | Contacts are saved under the account with their roles, and the contact grid can be filtered by role (116766). |
| Sales user opens a customer record with service cases | Service cases are visible read-only; create and edit are blocked (116768). |
| Commercial Operations user updates a Lead, Opportunity, Contact, Quote or Order | The update is saved (116773). |
| Commercial Operations user attempts to change a marketing or service record | The change is blocked unless separately authorised (116773). |
| Account or contact field is changed | The audit entry shows the user, date and time, old value and new value (116771). |
| B2B lead is qualified by selecting an existing account | The opportunity and contact are linked to the selected account (116775). |
| B2B lead is qualified by creating a new account | The new account is created with Draft status, and qualification does not depend on approval (116775). |
| Account is classified by Account Type, Account Category and Account Segment | Values are saved from the approved lists, and accounts can be filtered and reported by classification (119104). |
| Account with Draft status is saved and the sync-related field is set | Dual-write is triggered successfully, and the receiving Party ID is stored in CRM (116770). |
| Synchronisation fails | The failure is visible to users, and no duplicate customer is created (116770). |

### Assumptions, Dependencies and Open Decisions

Data Migration Scope

This section defines the proposed scope of migrating existing customer data into Dynamics 365 Customer Engagement. Source systems, volumes and timing are to be confirmed (Section 16).

In scope: existing account, contact and address records, account-contact relationships, parent-child hierarchies.

Duplicate records are identified and resolved in the source data before load.

| Decision / Dependency | Owner | Status |
| --- | --- | --- |
| Authorised users for account creation, contact creation. | HeartStream Business | Open |
| Final account and contact duplicate matching criteria and edge cases | HeartStream Business / Data Team | Open |
| Commercial Operations approved user list | HeartStream Business | Open |

### Appendix A. Data Dictionary Alignment

Fields are described at functional level from the user stories.

| Purpose | Entity / field | Design note |
| --- | --- | --- |
| Account identity and creation | Account: account details, source, owner, status, unique account ID | Required at save: account details, source, owner and status. |
| Account classification | Account: Account Type, Account Category, Account Segment | Account Type = End Customer, Partner or Both. Account Category = B2B or B2C. Account Segment from the approved list in Section 5.4 (119104). |
| Account duplicate detection | Account: Account Name, Company Email | Primary matching criteria (116764). Final criteria and edge cases are open in Section 16. |
| Account structure | Account: legal name, identifiers, addresses, parent account | One account per legal organisation, with multiple addresses and contacts and a parent-child hierarchy (116764). |
| Contact minimum details | Contact: First Name, Last Name, Account, Email or Phone, Country / Region | Minimum details at creation. The account is optional for B2C contacts (83027). |
| Contact role and status | Contact: Role, Status, Communication Preferences | Role is selected from the agreed list in Section 7.2 (116766). Status and communication preferences are maintained after creation (83027). |
| Contact duplicate detection | Contact: Email | Matching criterion for contact duplicates (116765). |
| ERP synchronization | Account: synchronization field, Party ID | Setting the field triggers Dual write; the receiving Party ID is stored in CRM (116770). Field definition and values are open in Section 16. |
| Audit | Account and Contact: agreed audited fields | User, date/time, old value and new value are captured (116771). The list of audited fields is to be confirmed. |
