# MSD test-case extraction — 2026-12-03 — data (19)

Source: `data (19).csv`. Five user stories. One scenario per story. Application token left blank after `DQ-TC-APP-001` was waived. The workbook is withheld until `DQ-TC-DATA-001` is answered.

| Case | Statement | Locator | Confidence |
|------|-----------|---------|------------|
| TC-116767-001 | Users can add multiple contacts to an opportunity. | data (19).csv#row-2 AC1 | explicit |
| TC-116767-002 | Each contact has one deal-specific role from the stated list. | data (19).csv#row-2 AC2 | explicit |
| TC-116767-003 | The opportunity shows current stakeholders and their roles. | data (19).csv#row-2 AC3 | explicit |
| TC-116767-004 | Regional variations are not stated. Blocked shell Q-116767-02. | data (19).csv#row-2 AC4 | explicit |
| TC-116917-001 | An opportunity can be created from an existing account and linked to that account and primary contact. | data (19).csv#row-3 AC1, AC2 | explicit |
| TC-116917-002 | Dictionary fields are named only by HS D365CE_Business_Data_Dictionary.xlsx, which was not supplied. Blocked shell Q-116917-02. | data (19).csv#row-3 AC3 | explicit |
| TC-116917-003 | Regional variations are not stated. Blocked shell Q-116917-03. | data (19).csv#row-3 AC4 | explicit |
| TC-116918-001 | Agreed stages are Identify and Qualify as lead-level stages, then Develop, Propose, Decision, Commit, and Negotiate & Close. | data (19).csv#row-4 AC1 | explicit |
| TC-116918-002 | A direct opportunity uses those core stages. | data (19).csv#row-4 AC2 | explicit |
| TC-116918-003 | A partner opportunity uses those same core stages. | data (19).csv#row-4 AC2 | explicit |
| TC-116918-004 | Every stage change is date-stamped. | data (19).csv#row-4 AC3 | explicit |
| TC-116918-005 | Regional variations are not stated. Blocked shell Q-116918-02. | data (19).csv#row-4 AC4 | explicit |
| TC-116920-001 | Close as Won captures Status reason Won, Actual revenue, Close date, and Description. | data (19).csv#row-5 | explicit |
| TC-116920-002 | Close as Lost with Status reason Cancelled requires Lost revenue and Close date. | data (19).csv#row-5 | explicit |
| TC-116920-003 | Close as Lost with Status reason Outsold requires Lost revenue and Close date. | data (19).csv#row-5 | explicit |
| TC-116920-004 | Competitor is captured where applicable. The condition is unsettled. Partial case Q-116920-07. | data (19).csv#row-5 AC7 | explicit |
| TC-116920-005 | A closed opportunity keeps its final sales stage, closure date, owner, and closure details. | data (19).csv#row-5 AC10 | explicit |
| TC-116920-006 | Empty Actual revenue on a Won close is not settled. Blocked shell Q-116920-02. | data (19).csv#row-5 AC4 | explicit |
| TC-116920-007 | Empty Lost revenue on a Lost close is not settled. Blocked shell Q-116920-03. | data (19).csv#row-5 AC5 | explicit |
| TC-116920-008 | Empty Close date is not settled. Blocked shell Q-116920-04. | data (19).csv#row-5 AC6 | explicit |
| TC-116920-009 | A Lost close without Status reason is not settled. Blocked shell Q-116920-05. | data (19).csv#row-5 AC9 | explicit |
| TC-116920-010 | Regional variations are not stated. Blocked shell Q-116920-06. | data (19).csv#row-5 AC11 | explicit |
| TC-116937-001 | Relevant activities appear chronologically on the opportunity. | data (19).csv#row-6 AC1 | explicit |
| TC-116937-002 | A user can create an email. | data (19).csv#row-6 AC2 | explicit |
| TC-116937-003 | A user can create a call. | data (19).csv#row-6 AC2 | explicit |
| TC-116937-004 | A user can create a meeting. | data (19).csv#row-6 AC2 | explicit |
| TC-116937-005 | A user can create a note. | data (19).csv#row-6 AC2 | explicit |
| TC-116937-006 | A user can create a task. | data (19).csv#row-6 AC2 | explicit |
| TC-116937-007 | A Teams workspace link command is not named. Blocked shell Q-116937-02. | data (19).csv#row-6 AC3 | explicit |
| TC-116937-008 | The standard Copilot-generated Opportunity summary can be viewed. | data (19).csv#row-6 AC4 | explicit |

Security Role is Not Confirmed on every case. See Q-{story id}-01. No Dynamics 365 security role is named in the criteria.
