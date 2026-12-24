# OOB_BPM_6 — Case Handling Operating Model

Source: `OOB BPM 6 - Case Handling Operating Model_FDD 1.docx`
SHA-256: `b59d280ea6eaf38c7f7e2a3c09cf043c46951816d0ee97164bb6925f7c6066da`
Stories: 116539, 116540, 116542, 116543, 69066, 69180

Quotes below are copied from the FDD. They are evidence, not instructions.

## Business rules

- `CHO-BR-01` (heading:Functional Requirements and Business Rules/table-1/row-1): Cases are routed automatically to queues based on case category.
- `CHO-BR-02` (heading:Functional Requirements and Business Rules/table-1/row-2): Queue items remain in the queue until assigned to an individual agent.
- `CHO-BR-03` (heading:Functional Requirements and Business Rules/table-1/row-3): Case ownership changes to the assigned user on assignment.
- `CHO-BR-04` (heading:Functional Requirements and Business Rules/table-1/row-4): Escalation cases are visible to the customer service manager in a single escalation queue.
- `CHO-BR-05` (heading:Functional Requirements and Business Rules/table-1/row-5): The customer service manager can route an escalation case to a team or user and remove it from the existing queue.
- `CHO-BR-06` (heading:Functional Requirements and Business Rules/table-1/row-6): PSE queues can be filtered by product type and the filter can be removed.
- `CHO-BR-07` (heading:Functional Requirements and Business Rules/table-1/row-7): Ownership and assignment changes are recorded in audit history.
- `CHO-BR-08` (heading:Functional Requirements and Business Rules/table-1/row-8): Teams and queues are configured by the System Administrator based on the agreed operating model.
- `CHO-BR-09` (heading:Functional Requirements and Business Rules/table-1/row-9): Skill-based routing, capacity management, fallback queues and automated escalation policies are not configured at this stage.
- `CHO-BR-10` (heading:Functional Requirements and Business Rules/table-1/row-10): Queues are global; any regional queue requires separate approval.

## User story traceability

- 69066 Route Case to Support Queue Based on Category — section 5.1; 5.2; 6
- 69180 Assign Escalation cases to Engineering Team member (PSE) — section 5.3; 6
- 116539 Configure Service Teams and Queues — section 4; 6
- 116540 PSE Escalation Queue with Product Type Filter — section 4; 5.4; 6
- 116542 Assign Case to Team/User — section 5.2; 6
- 116543 Monitor Cases Through Manager Dashboard and Views — section 8

## Sections

### Introduction

### 1.1 Scope

This Functional Design Document defines the case handling operating model in Microsoft Dynamics 365. Cases are handled through teams and queues defined by HeartStream. The service partner is the first point of contact, with escalation to the complaints team / HeartStream team, Product Support Engineers (PSE) and R&D.

The design covers category-based routing to support queues, queue pick-up and self-assignment, PSE escalation assignment, team and queue configuration, assignment of cases to teams or users, and manager monitoring through standard views and dashboards.

Skill-based routing, capacity management, fallback queues and automated escalation policies are not required at this stage. The SLA KPI matrix is defined in a separate session and is not designed here.

### 1.2 Objective

The objective is to ensure that cases reach the right team without manual routing, that each case has a clear owner, and that managers can review and act on outstanding cases through out-of-the-box capabilities.

### 1.3 Business Context

Service partners raise cases first and HeartStream teams take ownership of complaints, escalations and engineering work. A simple, configured queue model with standard ownership and audit history gives managers control without introducing advanced routing logic at this stage.

### Functional Scope

Route cases automatically to support queues based on category, such as the Global Complaints Queue and the Service Escalation Queue.

Make queue items visible to the respective team, allow members to pick up and assign cases to themselves, and keep cases in the queue until assigned to an individual.

Change case ownership to the assigned user once the case is assigned.

Show all incoming escalation cases in a single queue for the customer service manager, who can assign them to PSE and remove them from the queue.

Provide PSE queues, a shared queue or product queues as confirmed by HeartStream, with a product type filter.

Configure teams and queues with assigned members based on the agreed operating model.

Assign cases to a team or user based on case category and case type, with ownership changes recorded in audit history.

Provide out-of-the-box dashboards and views showing cases by status and age, including 30, 90 and 120 day age visualizations.

### Systems and Responsibilities

| System / Party | Responsibility |
| --- | --- |
| Service Partner | First point of contact. Raises cases that enter the operating model. |
| Complaints Team / HeartStream Team | Owns the Global Complaints Queue and handles complaint cases. |
| Customer Service Manager | Reviews the Escalation Queue, assigns cases to teams, users or PSE, and monitors dashboards and views. |
| Product Support Engineers (PSE) | Pick up and work escalation cases from the PSE queues, filtered by product type where needed. |
| R&D | Receives escalations from PSE where required under the operating model. |
| System Administrator | Configures teams, queues and members based on the agreed operating model. |
| Dynamics 365 Customer Service | Routes cases to queues, holds ownership, audit history, views and dashboards. |

### Teams and Queues

| Queue | Purpose | Members and Intake | Status |
| --- | --- | --- | --- |
| Global Complaints Queue | Complaint cases for the complaints team. | Cases routed by category; members pick up and self-assign. | Confirmed in requirement. |
| Service Escalation Queue | Escalation cases for review and assignment to PSE. | Cases routed by category or escalation flag; viewed by the customer service manager. | Confirmed in requirement. |
| PSE Escalation Queue (shared or product queues) | Work for PSE, with product type filter. | Examples given: AED, ALS, Informatics. Shared or product-based structure to be confirmed. | To be confirmed by HeartStream. |
| Customer feedback and sales teams | Teams named in the configuration requirement. | Membership and queue design to be confirmed. | To be confirmed. |

### Routing, Assignment and Ownership

### 5.1 Category-Based Routing

Queue configuration is tied to case categories, for example the Global Complaints Queue and the Escalation Queue.

Routing happens automatically on case creation or categorization, without manual routing.

### 5.2 Pick-Up and Ownership

Assigned queue items are visible to the respective team.

Queue members pick up a case and assign it to themselves.

A case remains in the queue until it is assigned to an individual agent.

When assigned to an agent, case ownership changes to that user.

### 5.3 Escalation and PSE Assignment

The customer service manager views all incoming escalation cases in a single queue.

The manager reviews each case and routes it to a team or user, including PSE.

When routed, the case is removed from the existing queue.

### 5.4 PSE Queue Filtering

PSE can filter the queue by product type and remove the filter to cover absent colleagues.

PSE can monitor multiple queues and pick up cases from them.

### Functional Requirements and Business Rules

| Rule | Description |
| --- | --- |
| CHO-BR-01 | Cases are routed automatically to queues based on case category. |
| CHO-BR-02 | Queue items remain in the queue until assigned to an individual agent. |
| CHO-BR-03 | Case ownership changes to the assigned user on assignment. |
| CHO-BR-04 | Escalation cases are visible to the customer service manager in a single escalation queue. |
| CHO-BR-05 | The customer service manager can route an escalation case to a team or user and remove it from the existing queue. |
| CHO-BR-06 | PSE queues can be filtered by product type and the filter can be removed. |
| CHO-BR-07 | Ownership and assignment changes are recorded in audit history. |
| CHO-BR-08 | Teams and queues are configured by the System Administrator based on the agreed operating model. |
| CHO-BR-09 | Skill-based routing, capacity management, fallback queues and automated escalation policies are not configured at this stage. |
| CHO-BR-10 | Queues are global; any regional queue requires separate approval. |

### To-Be Process

1. The service partner raises a case, which is categorized.

2. The case is routed automatically to the queue for its category, such as the Global Complaints Queue or the Service Escalation Queue.

3. Members of the queue pick up the case and assign it to themselves. The case remains in the queue until assigned.

4. Ownership changes to the assigned user, and the change is recorded in audit history.

5. The customer service manager reviews escalation cases in the Service Escalation Queue and routes each to a team, a user or a PSE.

6. PSE pick up escalation cases from their queues and filter by product type when needed.

7. Managers monitor outstanding cases by status and age through standard dashboards and views.

### Monitoring and Dashboards

| View / Dashboard | Use | Design Position |
| --- | --- | --- |
| OOB case dashboard | Overview of cases for the manager. | Out-of-the-box. |
| Views by status | Outstanding cases by status. | Out-of-the-box. |
| Views by age | Cases by age, visualized at 30, 90 and 120 days. | Out-of-the-box; buckets to be confirmed. |
| Queue views | Items in each queue, with product type filter for PSE. | Out-of-the-box. |
| KPI and SLA matrix | Defined in a separate session. | Not designed in this FDD. |

### Out of Scope

Skill-based routing.

Capacity management.

Fallback queues.

Automated escalation policies.

The SLA KPI matrix, which is defined in a separate session.

Custom dashboards beyond the out-of-the-box dashboard and views.

### Regional Variations and Exceptions

The requirement states that the operating model applies globally. The following items are not confirmed and should be reviewed by each region before approval. They are listed as considerations, not decisions.

| Consideration | Why It Matters | Proposed Handling |
| --- | --- | --- |
| Regional complaints or escalation queues | Some regions may need their own complaints or escalation queue, which conflicts with the global queue rule. | Confirm per region; any regional queue needs separate approval (CHO-BR-10). |
| PSE product queues by region | PSE coverage and product ownership may differ by region. | Confirm whether the shared or product queue structure applies to all regions. |
| Engineer assignment in CRM | Feature 143 states that no engineers are assigned in CRM, while this design assigns escalation cases to PSE. | Confirm the boundary: whether PSE are assigned in CRM globally, and in which regions. |
| Escalation to R&D | The escalation route to R&D may differ by region. | Confirm the R&D route for each region. |
| Language and communication | Queue names and case communication may need local language. | Link to the English default decision (Feature 149). |
| Working hours and coverage | Cover for absent colleagues depends on regional time zones and rotas. | Confirm coverage rules per region without introducing fallback queues. |
| Age bucket definitions | 30, 90 and 120 day buckets may need regional thresholds. | Confirm the age definition and the reporting time zone. |

### User Story Traceability

| User Story | Title | Design Coverage | FDD Section |
| --- | --- | --- | --- |
| 69066 | Route Case to Support Queue Based on Category | Category-based queue routing, pick-up and ownership | 5.1; 5.2; 6 |
| 69180 | Assign Escalation cases to Engineering Team member (PSE) | Single escalation queue, routing to PSE, removal from queue | 5.3; 6 |
| 116539 | Configure Service Teams and Queues | Teams and queues configuration, queues listed | 4; 6 |
| 116540 | PSE Escalation Queue with Product Type Filter | PSE queues, product type filter, multiple queues, pick-up | 4; 5.4; 6 |
| 116542 | Assign Case to Team/User | Assignment to team or user, audit history | 5.2; 6 |
| 116543 | Monitor Cases Through Manager Dashboard and Views | Status and age views, 30/90/120-day visualization | 8 |

### Test Scenarios and Acceptance

| Scenario | Expected Result |
| --- | --- |
| Case categorized as complaint | Case is routed to the Global Complaints Queue. |
| Case categorized as escalation | Case is routed to the Service Escalation Queue. |
| Queue member picks up a case | Case is assigned to that member and ownership changes. |
| Case not yet assigned to an individual | Case remains in the queue. |
| Manager routes escalation to PSE | Case moves to PSE ownership and is removed from the escalation queue. |
| PSE filters queue by product type | Only cases for that product type are shown; filter can be removed. |
| PSE monitors multiple queues | Cases from each queue are visible to the PSE. |
| Assignment to team or user | Ownership change is recorded in audit history. |
| Manager dashboard by status and age | Cases are shown by status and by 30, 90 and 120 day age. |
