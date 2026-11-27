---
id: FLOW-04
kind: e2e_flow
title: Service Support
origin: E2E flows/04. Service Support.pdf
sha256: 2ae0feb7cc1df75e65ca0a9842071f657c3b92c16e1ae4bf078d9336dd26dac1
duplicate_of: 
---

## Lanes

FINANCE, SERVICE, OPERATIONS

## Activities

- `1.1` Customer raises request
- `1.2` Partner /distributor raises
- `1.3` Installed Base /entitlement issue
- `1.4` Tier 1/Tier 2 escalations
- `2.1` Validate Customer asset and
- `2.2` Asses seviarity and priority
- `2.3` Review knowledge and similar
- `2.4` Route to support team
- `3.1` Assign Enginieering or product
- `3.2` Set investigation ownership
- `4.1` Perform Detailed investigation
- `4.2` Capture findings and evidence
- `4.3` Determine root cause
- `5.1` Define corrective actions
- `5.2` Document recommended
- `5.3` Identify execution path
- `6.1` Create Work Order
- `6.2` Provide asset, issue & action
- `7.1` Repair, replace, update or
- `7.2` Capture completion evidence
- `7.3` Return execution status
- `8.1` Capture outcome and customer
- `8.2` Update install base and service
- `9.1` Validate with customer
- `9.2` Complete investigation
- `9.3` Record root cause
- `9.4` Create /update knowledge base
- `9.5` Close service case

## Extracted text

Service Suport Process Overview
This process supports the lifecycle of customer service
issues from intake and triage through Tier 3 investigation,
corrective action, and closure. It provides structured tracking
of technical findings, root-cause determination, and
resolution activities within D365 Customer Service. D365 
Finance & Operations is invoked only when inventory,
replacement products, returns, or other transactional
processing is required.
CUSTOMER SERVICE
Case assignment & triage
Input: Classified Service case
Activities : 
2.1 Validate Customer asset and
entitlement 
2.2 Asses seviarity and priority
2.3 Review knowledge and similar
cases
2.4 Route to support team
Output: Triaged and routed case
2
Start
Customer Request
CUSTOMER SERVICE
Tier 3 Assignment
Input: Case requiring advanced
  
support
Activities : 
3.1 Assign Enginieering or product
specialist 
3.2 Set investigation ownership
Output: Tier 3 ownership set
3
No
Yes
Root Cause
Determined?
CUSTOMER SERVICE
Technical Investigation
Input: Assigned Tier 3 case
Activities : 
4.1 Perform Detailed investigation 
4.2 Capture findings and evidence
4.2 Colaborate with engineering,
quality and service teams
4.3 Determine root cause
Output: Investigation findings and
root cause assesment
4
CUSTOMER SERVICE
Action & Resolution Defination
Input: Confirmed Root cause
Activities : 
5.1 Define corrective actions
5.2 Document recommended
resolution
5.3 Identify execution path
Output: Approved resolution
recommendation 
5
Yes
No
Tier 3 routing
required?
Clarify Coverage /
Manage Exception
Continue
Investigation
Yes
No
Field Investigation
required?
Proceed to remote
resolution validation
10
CUSTOMER
Case Intake & Classification
Input: Customer, Partner or system
generated case
Activities : 
1.1 Customer raises request
1.2 Partner /distributor raises
request
1.3 Installed Base /entitlement issue
1.4 Tier 1/Tier 2 escalations
Output: Classified Servie Case
1
CUSTOMER SERVICE
Closure and Knowledge
Input: Validated resolution
Activities : 
9.1 Validate with customer
9.2 Complete investigation
documentation
9.3 Record root cause
9.4 Create /update knowledge base 
9.5 Close service case
Output: Closed case and reusable
knowledge base
9
CUSTOMER SERVICE
Outcome and Record Update
Input: Execution result or remote
resolution
Activities : 
8.1 Capture outcome and customer
confirmation
8.2 Update install base and service
records
Output: Resolution ready for
validation
8
ASP
Corrective Service Execution
Input: Assigned Work Order
Activities : 
7.1 Repair, replace, update or
correct 
7.2 Capture completion evidence
7.3 Return execution status
Output: Corrective action completed
7
CUSTOMER SERVICE
Work order & Handoff
Input: Resolution requiring Field
intervention
Activities : 
6.1 Create Work Order
6.2 Provide asset, issue & action
details
5.3 Hand off to ASP
Output: Approved resolution
recommendation 
6
End
