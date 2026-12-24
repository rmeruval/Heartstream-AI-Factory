# OOB_BPM_7 — Case Work Management

Source: `FDD - OOB BPM 7 Case Work Management_V1.2.docx`
SHA-256: `3fd32376e9257b9e7e13c4560a736009f4c2c71e1742e2cd9c7180cc9c817ede`
Stories: 116548, 116550, 116551, 116552, 116553, 116554, 116555, 120924, 122856, 122857, 123231, 69181, 69182, 69185, 69196, 69211, 69213

Quotes below are copied from the FDD. They are evidence, not instructions.

## User story traceability

- 69181 Perform Technical Investigation on the Escalation cases — section 6
- 69182 Analyze Case findings and Evidence on the Case — section 6
- 69185 Determine Root cause assessment (Removed) — section 6 (note)
- 69196 Document Step-by-Step Resolution Procedure (Removed) — section 6 (note)
- 69211 Record Root cause and resolution on the case — section 6
- 69213 Case Resolution and Closure (Removed) — section 7 (note)
- 116548 Request FA Lab Support Through a Task — section 6; 9
- 116550 Capture Investigation Notes and Findings — section 6
- 116551 Duplicate Detection Rules for Cases — section 5
- 116552 Merge or Close Duplicate Cases — section 5
- 116553 Document Resolution When Closing a case — section 7
- 116554 Reopen Case for Unresolved Issue — section 7
- 116555 Case Closure by Owning Team/User — section 7; 8
- 120924 Collaborate with other Engineering Team Members (PSE) on the Case investigation — section 6
- 122856 Restrict Updates to Closed Cases — section 7; 8
- 122857 Synchronize Case Closure with B2B Portal — section 7; 9
- 123231 Sync CRM Case updates to B2B portal case [Integration] — section 7; 9

## Sections

### Introduction

### 1.1 Scope

This Functional Design Document defines the design for case work management in Dynamics 365 Customer Service under OOB BPM 7 (Feature 116503). It covers the handling of cases from creation through investigation, root cause and resolution, closure, locking and reopening, together with duplicate case management, FA Lab support, collaboration between engineers, closure by the case owner or case-owning team, and synchronization of case closure and updates with the B2B portal.

The design is limited to the 14 active user stories listed in Section 10 and the feature 116503 description. Stories 69185, 69196, and 69213 are in Removed state and are excluded. Steps that are not stated in those sources are not included.

### 1.2 Objective

The objective is to let case progress be driven by disposition outcomes with mandatory tasks per case type, priority and severity, while keeping PSE ownership, case closure controls and duplicate handling consistent with the stories.

### 1.3 Business Context

Case progress is driven by disposition outcomes with mandatory tasks per case type, priority and severity. PSEs collaborate with the FA Lab through tasks while retaining ownership. Duplicate cases are flagged for manual review, escalations can be closed and reopened by the PSE, and only the complaints team can close a formal complaint. Complaint cases move from Dynamics 365 to Veeva. (Source: feature 116503 description.)

### Functional Scope

Feature 116503: OOB BPM 7 - Case Work Management

| User Story # | Title | Description |
| --- | --- | --- |
| 69181 | Perform Technical Investigation on the Escalation cases | The PSE views the case type and issue description, moves the case to the Investigate stage with status reason Investigation, and records the technical investigation analysis, root cause and resolution description in the Root cause and Resolution tab. |
| 69182 | Analyze Case findings and Evidence on the Case | The Customer Service Representative views the issue description and attachments on the case and requests documents and evidence from the service partner through external communication (custom entity). |
| 69211 | Record Root cause and resolution on the case | The Customer Service Representative or PSE records the root cause and resolution description in free-text fields; they are synced on the case record and visible to the partner. |
| 116548 | Request FA Lab Support Through a Task | The PSE raises a task to the FA Lab team members from the case inside CRM and remains case owner while the task is open. |
| 116550 | Capture Investigation Notes and Findings | Users add investigation notes and findings to the case; the notes are visible on the case timeline to authorized internal users. |
| 116551 | Duplicate Detection Rules for Cases | On case creation the system flags potential duplicates using serial number, customer, case type, case sub type, status and service partner; users can filter the view by the same fields and a date range. |
| 116552 | Merge or Close Duplicate Cases | When prompted, the user confirms and merges the duplicate case into the selected primary case; the primary case keeps its history and the duplicate is set to Canceled/Merged. |
| 116553 | Document Resolution When Closing a case | When resolving or closing a case, the user selects the resolution type that matches the case status and enters resolution details; the status becomes Resolved or Cancelled. |
| 116554 | Reopen Case for Unresolved Issue | The customer service manager reopens a closed escalation when the same issue persists, and the case status moves to Active. |
| 116555 | Case Closure by Owning Team/User | A case can be closed only by the case owner or a member of the case-owning team. |
| 120924 | Collaborate with other Engineering Team Members (PSE) on the Case investigation | The PSE collaborates with other engineering team members by creating and assigning tasks; the task list shows on the case timeline and in a separate Tasks sub-grid. |
| 122856 | Restrict Updates to Closed Cases | A case is locked automatically when marked Resolved or Cancelled; case details cannot be modified, notes can still be added, and closed cases stay viewable by access permission. |

### Systems and Responsibilities

| System / Party | Responsibility |
| --- | --- |
| PSE (Product Support Engineer) | Technical investigation and analysis (69181); raise FA Lab tasks while keeping ownership (116548); create and assign collaboration tasks (120924); record root cause and resolution description (69181, 69211); close the case when owner or case-owning team member (116553, 116555). |
| Customer Service Representative / PSE | View issue description and attachments; request documents from the service partner (69182); record root cause and resolution description (69211); select resolution type and enter resolution details when closing (116553). |
| Customer Feedback / Complaints Team Member | Add investigation notes and findings (116550); flag and merge duplicate cases (116551, 116552). |
| Customer Service Manager | Reopen a closed escalation if the same issue persists; case status moves to Active (116554). |
| FA Lab | Provides failure analysis input through the task raised by the PSE (116548). |
| Engineering Team Members | Receive and work collaboration tasks assigned by the PSE (120924). |
| Service Partner | Receives case closure status, resolution type and resolution details through the B2B portal (122857); provides documents and evidence requested through external communication (69182). |
| Dynamics 365 Customer Service | Flags potential duplicates on creation (116551); merges duplicates (116552); locks the case on closure (122856); allows closure by the case owner or case-owning team (116555). |
| B2B portal | Receives closure information (122857) and synchronized CRM case field updates (123231). |

### To-Be Process

The steps below follow the process flow diagram in Section 4.1. The stories do not define the order of these steps, so the sequence shown is a proposed order for confirmation.

1. Potential duplicate cases are flagged on creation (116551).

2. The Customer Feedback team merges a duplicate case when prompted, into the primary case (116552).

3. The PSE or Customer Service Representative investigates the case, views the case type and issue description, and analyzes the attachments (69181, 69182).

4. The PSE raises tasks to the FA Lab, or to engineering team members, while remaining case owner (116548, 120924).

5. The Customer Feedback team member records investigation notes and findings (116550).

6. The PSE or Customer Service Representative records the root cause and resolution description in the Root cause and Resolution tab; these are synced on the case record and visible to the partner (69181, 69211).

7. The case owner or a case-owning team member closes the case as Resolved or Cancelled, selects the resolution type and enters resolution details (116553, 116555). Complaint cases move from Dynamics 365 to Veeva (feature description).

8. The closed case is automatically locked; notes can still be added (122856).

9. Closure status, resolution type and resolution details are shared with the B2B portal, and CRM case updates are synchronized to the B2B portal case (122857, 123231).

10. If the same issue persists, the customer service manager reopens the closed escalation and the case status moves to Active; the status is synced to the B2B portal (116554, 122857).

### 4.1 Process Flow Diagram

### Duplicate Case Management

### 5.1 116551 - Duplicate Detection Rules for Cases

User story: On case creation the system flags (alert) potential duplicates, and users can filter the view to identify them, so that duplicates can be reviewed manually and KPIs stay accurate.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

On case creation, the system flags potential duplicates (alert) using serial number, customer, case type, case sub type, status and service partner.

Users can view filters on the case view and identify duplicate cases by serial number, customer, case type, case sub type, status, service partner and a date range, for example the last seven days.

The flag is raised automatically at creation, so that duplicates can be reviewed manually and KPIs stay accurate.

### 5.2 116552 - Merge or Close Duplicate Cases

User story: The user is prompted when a potential duplicate is identified and can merge it into a primary case, so that duplicate case creation can be avoided.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

When the system prompts that a potential duplicate exists, the user confirms the merge into the selected primary case.

After merging, the primary case retains the relevant case history.

The duplicate case is set to Canceled/Merged in Dynamics 365 Customer Service, so that duplicate case creation is avoided.

### 5.3 Additional Notes

Feature description: duplicate cases are flagged for manual review.

### Investigation, Root Cause and Resolution

### 6.1 69181 - Perform Technical Investigation on the Escalation cases

User story: The PSE views the case type and issue description, moves the case to Investigate and records the technical investigation.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The PSE views the case type and issue description on the case.

The PSE moves the case to the Investigate stage and updates the status reason to Investigation.

The PSE provides the technical investigation analysis on the case in the Root cause & Resolution tab.

The PSE updates the root cause and resolution description fields.

### 6.2 69182 - Analyze Case findings and Evidence on the Case

User story: The Customer Service Representative views the issue description and attachments and requests evidence from the service partner.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The user views the issue description on the case.

The user views any attachments on the case.

The user requests any documents and evidence required on the case from the service partner through external communication (custom entity).

### 6.3 69211 - Record Root cause and resolution on the case

User story: The Customer Service Representative or PSE records the root cause and resolution description.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The user documents the identified root cause in a free-text field on the case.

The user records the resolution description and the actions taken to resolve the issue in a free-text field on the case.

The root cause and resolution description are synced to the case record and are visible to the partner.

### 6.4 116548 - Request FA Lab Support Through a Task

User story: The PSE raises a task to the FA Lab team members from the case inside CRM.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The PSE creates a task for the FA Lab team members from the case inside CRM.

The PSE remains the case owner while the task is open, so failure analysis input is received without giving up accountability for the case.

### 6.5 116550 - Capture Investigation Notes and Findings

User story: Users add investigation notes, findings and requests for additional information to the case.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

Users add investigation notes, findings and requests for additional information to the case.

Notes are visible on the case timeline to authorized internal users, so that all analysis is recorded in one place.

### 6.6 120924 - Collaborate with other Engineering Team Members (PSE) on the Case investigation

User story: The PSE collaborates with other engineering team members through tasks.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The PSE creates a task for other engineering team members from the case and assigns it to them.

The task list is shown on the case form, on the timeline and in a separate Tasks sub-grid.

### 6.7 Additional Notes

Stories 69185 (root cause assessment) and 69196 (resolution procedure) are in Removed state and are not designed here.

Feature description: mandatory tasks are required per case type, priority and severity.

### Case Closure, Locking and Reopen

### 7.1 116553 - Document Resolution When Closing a case

User story: When resolving or closing a case, the user selects a resolution type and enters resolution details so that the closure serves as an attestation for the record.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

When resolving or closing a case, the user selects a resolution type that matches the case status.

A Cancelled case can be closed as Merged (duplicate case), Submitted in Error or Cancelled by Partner.

A Resolved case can be closed as Problem Solved, Information Provided, Feedback Acknowledged or Replacement Initiated.

The user enters resolution details in a free-text field, and the case status is updated to Resolved or Cancelled as applicable, so that the closure serves as an attestation for the record.

### 7.2 116555 - Case Closure by Owning Team/User

User story: A case can be closed by the case owner or a member of the case-owning team.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The user can close the case only if they are the assigned case owner or belong to the case-owning team.

Users who are neither the case owner nor a member of the case-owning team cannot close the case.

The rule applies globally; any regional exceptions are to be confirmed by HeartStream.

### 7.3 122856 - Restrict Updates to Closed Cases

User story: Closed cases are locked against modification.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The case is locked automatically when it is marked Resolved or Cancelled.

Users cannot modify case details once the case is closed.

Users can continue to add Notes to closed cases.

Closed cases remain available for viewing based on user access permissions.

### 7.4 116554 - Reopen Case for Unresolved Issue

User story: The customer service manager can reopen a closed escalation when the service partner reports that the same issue is not resolved, so that the issue continues on the same record instead of a new complaint.

Fitment: Fit

Iteration path (note): Day 2\Sprint 1

References: TBD

Proposed solution:

The customer service manager can reopen a closed escalation when the service partner reports that the same issue is not resolved.

On reopening, the case status moves to Active, so that the issue continues on the same record instead of a new complaint.

The Active status is synced to the B2B portal (122857).

### 7.5 122857 - Synchronize Case Closure with B2B Portal

User story: Case closure is synchronized with the B2B portal.

Fitment: Fit

Iteration path (note): Day 2\Sprint 3

References: TBD

Proposed solution:

When the case is resolved or cancelled, the closure status, resolution type and resolution details are shared with the B2B portal through status field value updates.

When an authorized user reopens the case, the updated status is synced to the B2B portal.

### 7.6 123231 - Sync CRM Case updates to B2B portal case [Integration]

User story: CRM case updates are synchronized to the matching B2B portal case.

Fitment: Gap - new integration with the B2B portal system.

Iteration path (note): Day 2\Sprint 3

References: TBD

Proposed solution:

Updates to Root Cause, Resolution Description, Status Reason, Return Order No, DHL Tracking No, Ship-back Date, Resolution Type, Resolution and Status are synchronized automatically to the matching B2B portal case, without manual intervention.

If a synchronization fails, the integration captures the error and supports retrying the failed update.

This is a new integration with the B2B portal system.

### 7.7 Additional Notes

Story 69213 (case resolution and closure) is in Removed state; its scope is covered by 116553, 122856 and 122857.

Feature description: escalations can be closed and reopened by the PSE.

### Security and Access

| Persona | Security and Access Rule | User Story |
| --- | --- | --- |
| Case owner / Case-owning team member | Can close the case. | 116555 |
| Customer Service Manager | Only persona that reopens a closed escalation. | 116554 |
| Authorized internal users | Can view investigation notes and findings on the case timeline. | 116550 |
| All users (closed cases) | Cannot modify case details on a closed case; notes can still be added. | 122856 |
| Users with access permission | Can view closed cases based on their access permissions. | 122856 |

### Integration Points

| System | Integration Point | Direction | User Story |
| --- | --- | --- | --- |
| B2B portal | Closure status, resolution type and resolution details are shared through status field value updates, and a reopened case status is synced. | Dynamics 365 to B2B portal | 122857 |
| B2B portal | CRM case field updates are synchronized to the B2B portal case, with error capture and retry. | Dynamics 365 to B2B portal | 123231 |
| FA Lab | Failure analysis is requested by task from the case. | Task within Dynamics 365 | 116548 |
| Veeva | Complaint cases move from Dynamics 365 to Veeva (feature 116503 description). The mechanism is not defined in the stories. | Dynamics 365 to Veeva | Feature description |

### User Story Traceability

| User Story | Title | Design Coverage | FDD Section |
| --- | --- | --- | --- |
| 69181 | Perform Technical Investigation on the Escalation cases | Investigate stage, technical analysis, root cause and resolution fields | 6 |
| 69182 | Analyze Case findings and Evidence on the Case | Attachments, document request through external communication | 6 |
| 69185 | Determine Root cause assessment (Removed) | Removed; not designed | 6 (note) |
| 69196 | Document Step-by-Step Resolution Procedure (Removed) | Removed; not designed | 6 (note) |
| 69211 | Record Root cause and resolution on the case | Root cause and resolution description, synced and visible to partner | 6 |
| 69213 | Case Resolution and Closure (Removed) | Removed; covered by 116553, 122856, 122857 | 7 (note) |
| 116548 | Request FA Lab Support Through a Task | FA Lab task and case ownership | 6; 9 |
| 116550 | Capture Investigation Notes and Findings | Investigation notes on timeline | 6 |
| 116551 | Duplicate Detection Rules for Cases | Duplicate flag on creation, filters | 5 |
| 116552 | Merge or Close Duplicate Cases | Prompted merge into primary case | 5 |
| 116553 | Document Resolution When Closing a case | Resolution type by case status, resolution details | 7 |
| 116554 | Reopen Case for Unresolved Issue | Reopen by customer service manager, status Active | 7 |
| 116555 | Case Closure by Owning Team/User | Closure by case owner or case-owning team member | 7; 8 |
| 120924 | Collaborate with other Engineering Team Members (PSE) on the Case investigation | Engineering collaboration tasks, timeline and Tasks sub-grid | 6 |
| 122856 | Restrict Updates to Closed Cases | Automatic lock, notes only, view by permission | 7; 8 |
| 122857 | Synchronize Case Closure with B2B Portal | Closure status, resolution type and details shared with B2B portal | 7; 9 |
| 123231 | Sync CRM Case updates to B2B portal case [Integration] | Field sync, error capture and retry | 7; 9 |

### 11.   Test Scenarios and Acceptance Criteria

| Scenario | Expected Result |
| --- | --- |
| Duplicate flag on creation | On case creation, potential duplicates are flagged using serial number, customer, case type, case sub type, status and service partner (116551). |
| Duplicate filter view | Filters identify duplicates by serial number, customer, case type, case sub type, status, service partner and date range, for example the last seven days (116551). |
| Merge when prompted | User is prompted, confirms the merge into the selected primary case, and the duplicate is set to Canceled/Merged (116552). |
| Primary case history after merge | Primary case retains its relevant case history after merging (116552). |
| Investigate stage | User views the case type and issue description, moves the case to Investigate and sets status reason to Investigation (69181). |
| Root cause and resolution tab | Technical investigation analysis is provided, and root cause and resolution description fields can be updated in the Root cause and Resolution tab (69181). |
| Attachments and document request | User views attachments on the case and requests documents and evidence from the service partner through external communication (69182). |
| FA Lab task | PSE creates a task for the FA Lab team members from the case inside CRM and remains case owner while the task is open (116548). |
| Engineering collaboration task | PSE creates a task assigned to an engineering team member; the task list is shown on the case timeline and in a separate Tasks sub-grid (120924). |
| Investigation notes visibility | Notes and findings are visible on the timeline to authorized internal users (116550). |
| Record root cause and resolution | Root cause and resolution description are entered in free-text fields, synced on the case record and visible to the partner (69211). |
| Close as Resolved or Cancelled | Case status becomes Resolved or Cancelled with the resolution type and free-text resolution details provided (116553). |
| Resolution type by status | Cancelled allows Merged (duplicate case), Submitted in Error or Cancelled by Partner; Resolved allows Problem Solved, Information Provided, Feedback Acknowledged or Replacement Initiated (116553). |
| Lock on closure | Closed case is locked automatically; details cannot be modified; notes can still be added; closed cases remain viewable by permission (122856). |
| Closure by owner or owning team | Case owner or case-owning team member can close the case; other users cannot (116555). |
| Reopen with Active status | Customer service manager can reopen a closed escalation if the same issue persists and the case status moves to Active (116554). |
| B2B portal closure sync | Closure status, resolution type and resolution details are shared with the B2B portal on resolve or cancel, and a reopened case status is synced (122857). |
| B2B portal field sync | Updates to the listed CRM case fields appear in the B2B portal case without manual intervention; failures are captured and can be retried (123231). |
| Complaint case move | Complaint cases move from Dynamics 365 to Veeva (feature 116503 description). |

### 13.           Out of Scope

Behaviour not described in the 14 active user stories or the feature 116503 description, including removed stories 69185, 69196 and 69213.

### 14.           Sign-Off

| Role | Name | Status |
| --- | --- | --- |
| HeartStream Business Process Owner | TBD | Pending |
| HeartStream Complaints Team Lead | TBD | Pending |
| HeartStream Customer Service Manager | TBD | Pending |
| Product Support Engineering Lead (PSE) | TBD | Pending |
