---
id: FLOW-03
kind: e2e_flow
title: B2B Direct Service & Solution Delivery
origin: E2E flows/03. B2B Direct Service & Solution Delivery.pdf
sha256: 490b70f75becb7368ca85044212beb94f8a454af46f2fa109f4a44cfce784ebc
duplicate_of: 
---

## Lanes

SALES, FINANCE, SERVICE

## Activities

- `1.1` Create Service Opportunity
- `1.2` Define scope and coverage
- `1.3` Create Quotation
- `1.4` Review and Negotiate
- `2.1` Create Service Contract
- `2.2` Define Service Levels
- `2.3` Link Customer and locations
- `2.4` Maintain Lifecycle and renewals
- `3.1` Create Entitlements
- `3.2` Link Contract and Assets
- `3.3` Define Entitled Services
- `3.4` Track Usage and Validity
- `4.1` Create Installed Products
- `4.2` Link Account and Locations
- `4.3` Maintain warranty and seriel
- `4.4` Govern Installed- base quality
- `5.1` Maintain Products
- `5.2` Manage Selling Prices
- `6.1` Maintain Trade Agreement
- `6.2` Manage Cust Groups
- `6.3` Maintain Pricing Discounts
- `7.1` Raise service request,
- `7.2` Capture channel, issue and
- `8.1` Validate Coverage
- `8.2` Create Service Case
- `8.3` Route and assign case
- `8.4` Provide request
- `9.1` Investigate and diagnose
- `9.2` Communicate customer updates
- `9.3` Record activity and case
- `10.1` Handle escalation and
- `10.2` Implement service resolution
- `11.1` Resolve and close case
- `11.2` Track case resolution metrics
- `11.3` Monitor SLA compliance
- `11.4` Review trends and
- `A.1` Synchronize Service Contract

## Extracted text

Start
B2B Direct
Service & Solution
Delivery
SALES
Product & Pricing Management
Input:Product Catalog & Pricing
Policies
Activities : 
5.1  Maintain Products
5.2  Manage Selling Prices
Output: Products & Base Pricing
Available for Sales
5
FINANCE
Commercial Pricing Management
Input:Product Catalog & Pricing
Policies
Activities : 
6.1  Maintain Trade Agreement
6.2  Manage Cust Groups
6.3 Maintain Pricing Discounts
Output: Customer-Specific Pricing
& Discount Rules
6
SALES
Service Entitlements
Input: Active Contract
Activities : 
3.1 Create Entitlements 
3.2 Link Contract and Assets
3.3 Define Entitled Services
3.4 Track Usage and Validity
Output: Validated Service
Coverage 
3
SALES
Install Base Management
Input: Customer, Location and
Asset data
Activities : 
4.1 Create Installed Products
4.2 Link Account and Locations
4.3 Maintain warranty and seriel
data
4.4 Govern Installed- base quality
Output: Trusted Installed Base
record
4
B2B Direct Service & Solution Delivery
This process illustrates the end-to-end management of
service contracts, entitlements, installed assets, and customer
service requests.
It covers service quotation, contract administration,
entitlement validation, case resolution, and service
performance monitoring.  The process is enabled through
D365 CE Sales and D365 Customer Service.
# 1: Service Contract & Coverage
From Service Opportunity to Active Service Coverage
• Service Contract Opportunity & Quotation
• Service Contract Management
• Service Entitlement Management
• Installed Base Management
• Contract Renewals & Lifecycle Management
1
Quotation
Approved?  
Revise Quote /
Commercial terms
No
SALES
Service Contact Quatation
Input: Customer Service Need
Activities : 
1.1 - Create Service Opportunity
1.2 - Define scope and coverage
1.3 - Create Quotation
1.4 - Review and Negotiate
Output: Quotation for approval
1
SALES
Service Contract Management
Input: Approved Service Quotation
Activities : 
2.1 Create Service Contract
2.2 Define Service Levels
2.3 Link Customer and locations
2.4 Maintain Lifecycle and renewals
Output: Active Service Contract
2
Integration
Sync Contract 
Input: Service Contract
Activities : 
A.1 Synchronize Service Contract 
 
to F&O
Output: Contract Synced with F&O
A
CUSTOMER SERVICE
Case creation & routing
Input: Service Request
Activities : 
8.1 Validate Coverage
8.2 Create Service Case
8.3 Route and assign case
8.4 Provide request
acknowledgement
Output: Assigned Service Case
10
CUSTOMER
Service Request Intake
Input: Service Request and
Asset details
Activities : 
7.1
Raise service request, 
7.2 Capture channel, issue and
asset 
 
Output: Service Request Received
7
Start
Customer Request
System Equipped for
Processing Service
Requests against
Installed Base
Yes
No
Contract &
Entitlement Active
Clarify Coverage /
Manage Exception
8
CUSTOMER SERVICE
Investigate & Communicate
Input: Assigned Service Case
Activities : 
9.1 Investigate and diagnose
9.2 Communicate customer updates
9.3 Record activity and case
progress
Output: Diagnosis and action plan
9
Yes
No
SLA at risk/
breached?
CUSTOMER SERVICE
Escalation & Resolution
Input: SLA escalation
Activities : 
10.1 Handle escalation and
corrective action
10.2 Implement service resolution
Output: Service Issue resolved
10
CUSTOMER SERVICE
Closure and Performance
Input: Diagnosis and action plan
Activities : 
11.1 Resolve and close case
11.2 Track case resolution metrics
11.3 Monitor SLA compliance
11.4 Review trends and
performance
Output: Closed case and service  
insights
11
# 2: Service Request & Case Resolution
From Customer Service Request to Case Closure
• Service Request Intake
• Contract & Entitlement Validation
• Case Creation & Assignment
• Issue Investigation & Resolution
• SLA Monitoring, Escalation & Case Closure
2
Continue
investigation for
resolution
End
