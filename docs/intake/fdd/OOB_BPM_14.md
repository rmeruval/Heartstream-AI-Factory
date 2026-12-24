# OOB_BPM_14 — Opportunity-to-Close Orchestration

Source: `OOB_BPM_14-Opportunity_to_Close_Orchestration_FDD_v1.1.docx`
SHA-256: `ff01d280dd83b10ab6fa3f59c905a47868cee519af7514d299de27e1b508c875`
Stories: 116767, 116917, 116918, 116920, 116931, 116937, 119490, 122826

Quotes below are copied from the FDD. They are evidence, not instructions.

## User story traceability

- 116767 Sales users can capture deal-specific contact roles for each opportunity. — section 7
- 116917 Sales users can create opportunities directly for existing customers. — section 5
- 116918 Opportunities follow one global sales-stage process. — section 6
- 116920 Closed opportunities capture complete win-loss details. — section 8
- 116931 Users can monitor the opportunity pipeline in CRM. — section 9
- 116937 Opportunity communication is visible in timeline. — section 10
- 119490 Receive New Products from F&O in CRM — section 5; 12
- 122826 Restrict Opportunity Access and Editing by Role, BU and Ownership — section 11

## Sections

### Introduction

### Scope

This Functional Design Document defines how sales users create, progress, close and monitor opportunities in Microsoft Dynamics 365 Customer Engagement. It covers Feature 115276 (OOB BPM 14, Opportunity-to-Close Orchestration) and the eight user stories listed in Section 2. The design applies globally. Regional variations and exceptions are to be confirmed and are listed in Section 15.

### Objective

The objective is to give sales users one consistent pipeline in which every opportunity follows one global stage process, is linked to the right account and contacts, and is closed with complete win and loss information.

### Business Context

Standard Dynamics 365 opportunity management is used as the core capability. An opportunity can be created directly for an existing customer, so that valid demand does not have to pass through a lead first. Opportunity access and editing are controlled by business unit, security role and record ownership.

### Functional Scope

The table below lists the user stories in scope for this design.

| User Story # | Title | Description |
| --- | --- | --- |
| 116767 | Sales users can capture deal-specific contact roles for each opportunity. | Capture the decision maker, technical contact, sponsor, contract signer and other stakeholder roles on an opportunity. |
| 116917 | Sales users can create opportunities directly for existing customers. | Create an opportunity from an existing account, linked to its primary contact, without passing through a lead. |
| 116918 | Opportunities follow one global sales-stage process. | Progress opportunities through one agreed stage process, with each stage change date-stamped. |
| 116920 | Closed opportunities capture complete win-loss details. | Close an opportunity as Won or Lost with the required outcome, revenue, date and competitor details. |
| 116931 | Users can monitor the opportunity pipeline in CRM. | View the pipeline visually within the user's access, with filters for owner, region, product and period. |
| 116937 | Opportunity communication is visible in timeline. | Show emails, calls, meetings, notes and tasks chronologically on the opportunity timeline. |
| 119490 | Receive New Products from F&O in CRM | Make new products released in Finance & Operations available on opportunity lines through dual-write. |
| 122826 | Restrict Opportunity Access and Editing by Role, BU and Ownership | Control opportunity visibility and permissions by business unit, security role and record ownership. |

### Systems and Responsibilities

The parties below hold the responsibilities for this design.

| System / Party | Responsibility |
| --- | --- |
| HeartStream Sales Leadership | Approve the stage model, deal-specific roles, closure reasons and access rules. |
| Sales users (Corporate Account Managers, District Managers, Partner Account Managers, Inside Sales Representatives, Sales Leaders) | Create and manage opportunities, add products and expected revenue, record contacts and team members, and close opportunities within their access. |
| Sales Managers | Review pipeline progress and the history of closed opportunities. |
| Dynamics 365 Customer Engagement | Holds opportunities, stage history, timeline activities, pipeline views and closure records, and enforces required fields and access. |
| Finance & Operations and PTC Arena | Release new products and part numbers, which synchronize to Dynamics 365 through dual-write. |
| Integration Team | Configures the dual-write synchronization of new products. |

### To-Be Process

The steps below show the to-be sequence for the user stories in this design.

The user creates an opportunity from an existing account, linked to the account and primary contact (116917).

The user completes the opportunity fields and adds products, including synchronised new products (116917, 119490).

The user adds deal-specific contacts with their roles and records the current stakeholders (116767).

The opportunity progresses through Develop, Propose, Decision, Commit and Negotiate & Close. Each stage change is date-stamped (116918).

Activities are recorded on the timeline, and the pipeline is monitored through the visual view (116937, 116931).

The user closes the opportunity as Won or Lost with the required closure details (116920).

The closed opportunity retains its final stage, closure date, owner and closure details (116920).

### Process Flow Diagram

### Opportunity Creation and Products

### 5.1 Direct Opportunity Creation (116917)

User story: As a Sales User, I want to create an opportunity directly for an existing customer, so that valid demand does not have to pass through a lead first.

Fitment: Fit

Proposed solution:

A user can create an opportunity from an existing account.

The opportunity is linked to the correct account and primary contact.

Opportunity fields listed in the HS D365CE Business Data Dictionary (HS D365CE_Business_Data_Dictionary.xlsx) are captured on the opportunity form.

This applies globally. Regional variations or exceptions are to be confirmed (Section 15).

### 5.2 Synchronized New Products (119490)

User story: As a System, I want new products released through PTC Arena and F&O to be available in Dynamics 365 automatically, so that opportunities can be recorded against an existing as well as new product from launch.

Fitment: Fit

Proposed solution:

New products and part numbers released in F&O synchronize to Dynamics 365 through dual-write.

No manual product setup is required in Dynamics 365.

Users can select synchronized products on the opportunity product line.

### Stage Model and Stage Gates

Identify and Qualify are lead-level stages. Opportunities then follow one global stage process, with the same core stages for direct and partner opportunities.

Lead-level stages: Identify and Qualify.

Opportunity stages, in order: Develop, Propose, Decision, Commit and Negotiate & Close.

### 6.1 Global Sales-Stage Process (116918)

User story: As a Sales user, I want opportunities to follow the agreed stages, so that pipeline reporting is consistent across channels and regions.

Fitment: Fit

Proposed solution:

The agreed global stages appear in the correct order.

Direct and partner opportunities use the same core stages.

Every stage change is date-stamped.

### Deal Team and Contacts

### 7.1 Deal-Specific Contact Roles (116767)

User story: As a sales user, I want to identify the decision maker, technical contact, sponsor, contract signer, and other stakeholder roles for an opportunity, so that engagement and decision influence are visible to the deal team.

Fitment: Fit

Proposed solution:

Users can add multiple contacts to an opportunity.

Each contact has a deal-specific role. The role list is: Former Employee, Colleague, Employee Referral, Referred by, Child, Spouse/Partner, Parent, Friend, Champion, Decision Maker, End User, Economic Buyer, Stakeholder, Influencer and Technical Buyer.

The opportunity clearly shows the current stakeholders and their roles.

This applies globally. Regional variations or exceptions are to be confirmed (Section 15).

### Closing Opportunities

### 8.1 Win-Loss Closure Details (116920)

User story: As a Sales Manager, I want won and lost opportunities to capture the outcome, so that pipeline history and learning are reliable.

Fitment: Fit

Proposed solution:

Users can close an opportunity as Won or Lost. The closure details below are captured at closure.

Closure details captured at closure

For Lost opportunities, users must provide a Status Reason and Lost Revenue before closure.

Closed opportunities retain their final sales stage, closure date, owner and closure details for reporting and audit.

| Field | Requirement |
| --- | --- |
| Status Reason | Required. Won, Cancelled or Outsold. |
| Actual Revenue | Mandatory for Won opportunities. |
| Lost Revenue | Mandatory for Lost opportunities. |
| Close Date | Mandatory. |
| Competitor | Captured where applicable. |
| Description | Additional closure details. |

### Pipeline Visibility and Reporting

### 9.1 Opportunity Pipeline Monitoring (116931)

User story: As a Sales User, I want a visual pipeline of my opportunities, so that I can see deal count, stage, expected close date, and value at a glance.

Fitment: Fit

Proposed solution:

Users see only opportunities within their access.

The view shows stage, expected close date and expected revenue.

Users can filter by owner, region, product and period.

Selecting a visual item opens the related opportunity list.

### Activity Timeline and Collaboration

### 10.1 Opportunity Communication on the Timeline (116937)

User story: As a Sales User, I want emails, calls, meetings, notes, and tasks visible on the opportunity timeline, so that context is maintained.

Fitment: Fit

Proposed solution:

Relevant activities appear chronologically on the opportunity.

Users can create emails, calls, meetings, notes and tasks.

A Teams workspace can be linked for internal collaboration.

Users can view the standard Copilot-generated opportunity summary.

### Security and Access

### 11.1 Restrict Opportunity Access and Editing by Role, BU and Ownership

User story: As a Sales user, I want opportunity visibility and permissions controlled by Business Unit, security role and record ownership, so that sales users can access and manage opportunities according to the assigned security role.

Fitment: Fit

Access rules by role and region

Regional exceptions, if any, must be confirmed (Section 15).

| Persona | Security and Access Rule | User Story |
| --- | --- | --- |
| Corporate Account Managers; Sales Leaders | Operate across NA, EMEA and APAC. | 122826 |
| District Managers (NA); Partner Account Managers (EMEA, APAC) | Operate within their assigned regions. | 122826 |
| Inside Sales Representatives | NA-only role. | 122826 |
| Corporate Account Managers; Inside Sales Representatives | Create, view and update opportunities within their own BU and subordinate BUs. | 122826 |
| District Managers; Partner Account Managers | Create and update opportunities they own; view opportunities within their permitted BU hierarchy. | 122826 |
| Sales Leaders | Create, view, update, reassign and share opportunities within their permitted BU hierarchy. | 122826 |
| Corporate Account Managers; District Managers; Partner Account Managers; Inside Sales Representatives | Share opportunities they own. | 122826 |
| All sales users | Cannot delete opportunity records. | 122826 |

### Integration Points

The integration below supports the synchronisation of new products.

| System | Integration Point | Direction | User Story |
| --- | --- | --- | --- |
| PTC Arena and Finance & Operations | New products and part numbers released in F&O synchronize to Dynamics 365 through dual-write. | F&O to Dynamics 365 | 119490 |

### User Story Traceability

The table below maps the user stories in the latest backlog to this document.

| User Story | Title | Design Coverage | FDD Section |
| --- | --- | --- | --- |
| 116767 | Sales users can capture deal-specific contact roles for each opportunity. | Multiple contacts per opportunity, each with a deal-specific role; current stakeholders shown. | 7 |
| 116917 | Sales users can create opportunities directly for existing customers. | Creation from an existing account, linked to the account and primary contact; opportunity fields captured. | 5 |
| 116918 | Opportunities follow one global sales-stage process. | Global stage order; same core stages for direct and partner opportunities; date-stamped stage changes. | 6 |
| 116920 | Closed opportunities capture complete win-loss details. | Closure as Won or Lost; closure fields; retained closure data. | 8 |
| 116931 | Users can monitor the opportunity pipeline in CRM. | Visual pipeline with filters and access-based visibility. | 9 |
| 116937 | Opportunity communication is visible in timeline. | Chronological timeline, activity creation, Teams workspace and Copilot summary. | 10 |
| 119490 | Receive New Products from F&O in CRM | Dual-write product synchronisation, no manual product setup, product selection on opportunity lines. | 5; 12 |
| 122826 | Restrict Opportunity Access and Editing by Role, BU and Ownership | Role, region and BU-hierarchy access; ownership-based editing and sharing; no record deletion. | 11 |

### Test Scenarios and Acceptance Criteria

Each scenario below is checked against its expected result.

| Scenario | Expected Result |
| --- | --- |
| OPC-TS-01: Opportunity created from an existing account (116917) | The opportunity is linked to the correct account and primary contact, and its fields are captured on the form. |
| OPC-TS-02: Opportunity moved through the stages (116918) | Stages appear in the agreed order, and each change is date-stamped. |
| OPC-TS-03: Direct and partner opportunities compared (116918) | Both use the same core stages. |
| OPC-TS-04: Several deal-specific contacts added with roles (116767) | All contacts and roles are shown on the opportunity. |
| OPC-TS-05: Opportunity closed as Won without Actual Revenue or Close Date (116920) | Closure is blocked until the fields are completed. |
| OPC-TS-06: Opportunity closed as Lost without Status Reason or Lost Revenue (116920) | Closure is blocked until the fields are completed. |
| OPC-TS-07: Opportunity closed as Won with the required details (116920) | The opportunity is closed, and its final stage, closure date, owner and details are retained. |
| OPC-TS-08: Pipeline view opened and filtered (116931) | The view shows stage, expected close date and expected revenue, filtered by owner, region, product and period, for permitted records only. |
| OPC-TS-09: Pipeline visual item selected (116931) | The related opportunity list opens. |
| OPC-TS-10: Activities created on an opportunity (116937) | Emails, calls, meetings, notes and tasks appear chronologically on the timeline. |
| OPC-TS-11: Teams workspace linked and Copilot summary viewed (116937) | The workspace is linked, and the standard summary is available. |
| OPC-TS-12: New product released in F&O (119490) | The product and part number appear in Dynamics 365 through dual-write, with no manual setup. |
| OPC-TS-13: Synchronised product selected on an opportunity line (119490) | The synchronised product can be selected on the opportunity line. |
| OPC-TS-14: Sales user opens an opportunity outside the permitted BU hierarchy (122826) | The opportunity is not visible to the user. |
| OPC-TS-15: Sales user attempts to delete an opportunity (122826) | Deletion is not permitted. |

### Assumptions, Dependencies and Open Decisions

The items below are open and must be closed before build.

| Decision / Dependency | Owner | Status |
| --- | --- | --- |
| Final list of deal-specific contact roles. The story lists the roles without separators, so each role name is to be confirmed (116767). | HeartStream Sales Leadership | Open |
| Regional variations and exceptions for stages, deal-specific roles, closure reasons and opportunity access (116767, 116918, 116920, 122826). | Regional Sales Leads | Open |
| Status Reason values that apply to Lost opportunities, since the story lists Won, Cancelled and Outsold (116920). | HeartStream Sales Leadership | Open |
| Opportunity form fields, as listed in the HS D365CE Business Data Dictionary (116917). | HeartStream Sales Leadership | Dependency |
| Product synchronisation through PTC Arena and F&O: product and part-number fields, and the dual-write configuration (119490). | Integration Team | Dependency |

### Appendix A. Data Dictionary Alignment

Fields are described at functional level from the user stories. The HeartStream D365CE Business Data Dictionary remains the field inventory.

| Purpose | Purpose | Entity / field | Entity / field | Design note | Design note |
| --- | --- | --- | --- | --- | --- |
| Opportunity creation | Opportunity: account, primary contact, source lead (where created from a qualified lead) | Opportunity: account, primary contact, source lead (where created from a qualified lead) | Opportunity is linked to the account and primary contact (116917). Fields follow the opportunity form in the Business Data Dictionary. | Opportunity is linked to the account and primary contact (116917). Fields follow the opportunity form in the Business Data Dictionary. |
| Stage and stage history | Opportunity: sales stage, stage change date | Opportunity: sales stage, stage change date | Stages: Develop, Propose, Order Promised, Order Booked, Sales Recognized. Each change is date-stamped and retained (116918). Mandatory information per stage is open in Section 15. | Stages: Develop, Propose, Order Promised, Order Booked, Sales Recognized. Each change is date-stamped and retained (116918). Mandatory information per stage is open in Section 15. |
| Deal-specific contacts | Opportunity: contact, deal-specific role | Opportunity: contact, deal-specific role | Multiple contacts per opportunity, each with a role from the approved list (116767). The list is open in Section 15. | Multiple contacts per opportunity, each with a role from the approved list (116767). The list is open in Section 15. |
| Team, stakeholders and competitors | Opportunity: owner, sales team members, stakeholders, competitors, shared access | Opportunity: owner, sales team members, stakeholders, competitors, shared access | One accountable owner. Team members can update shared opportunity notes (110479). Competitors feed the closure outcome (Sections 6.2 and 7). | One accountable owner. Team members can update shared opportunity notes (110479). Competitors feed the closure outcome (Sections 6.2 and 7). |
| Closure | Opportunity: Status Reason, Actual Revenue, Lost Revenue, Close Date, Competitor, Description | Opportunity: Status Reason, Actual Revenue, Lost Revenue, Close Date, Competitor, Description | Mandatory fields depend on Won or Lost (116920). Lost reasons are open in Section 15. | Mandatory fields depend on Won or Lost (116920). Lost reasons are open in Section 15. |
| Opportunity products | Opportunity Line: product, part number, price list | Opportunity Line: product, part number, price list | Products come from price lists and, for new releases, from F&O through dual-write (119490). Field mapping is open in Section 15. | Products come from price lists and, for new releases, from F&O through dual-write (119490). Field mapping is open in Section 15. |
| Pipeline reporting | Opportunity: owner, region, product, period, expected close, expected revenue | Opportunity: owner, region, product, period, expected close, expected revenue | Filter fields for the pipeline view (116931). Power BI requirements are open in Section 15. | Filter fields for the pipeline view (116931). Power BI requirements are open in Section 15. |
| Timeline | Activities: email, call, meeting, note, task | Activities: email, call, meeting, note, task | Shown chronologically on the opportunity timeline (116937). | Shown chronologically on the opportunity timeline (116937). |
