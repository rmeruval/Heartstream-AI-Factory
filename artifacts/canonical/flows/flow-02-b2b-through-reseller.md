---
id: FLOW-02
kind: e2e_flow
title: B2B Through Reseller
origin: E2E flows/02. B2B Through Reseller.pdf
sha256: 9069cecb992131560df010ce6b413718f141ff9bd89e7f1f46f03ba6e1201eaf
duplicate_of: 
---

## Lanes

MARKETING, SALES, FINANCE, OPERATIONS

## Activities

- `1.1` Define Partner Strategy
- `1.2` Define Partner Tiers & Eligibility
- `1.3` Define Partner Benefits &
- `1.4` Define Rebate & MDF
- `2.1` Capture Partner Applications
- `2.2` Evaluate Partner Eligibility
- `2.3` Approve Partner Enrollment
- `3.1` Create Partner Account
- `3.2` Define Partner Pricing &
- `3.3` Define Rebate Eligibility &
- `3.4` Establish Partner
- `3.5` Obtain Customer Sign-off
- `4.1` Sync Pricing & Discounts
- `4.2` Sync Rebate Structure
- `4.3` Manage Promos
- `5.1` Onboard Approved Partner
- `5.2` Provision Partner Access
- `5.3` Setup Partner Credentials
- `6.1` Partner Data Availability in
- `6.2` Partner Data (Status/
- `6.3` Sync Partner Data with F&O
- `7.1` Provide Partner Training
- `7.2` Deliver Certification Programs
- `7.3` Share Sales & Marketing
- `7.4` Track Training Completion
- `8.1` Plan Joint Marketing Activities
- `8.2` Allocate MDF Budgets
- `8.3` Create Target Segments
- `8.4` Execute Campaigns &
- `9.1` Generate Partner-Sourced
- `9.2` Track Campaign Performance
- `9.3` Measure Lead Generation
- `11.1` Validate and convert order to
- `11.3` Submit Sales Order for
- `12.1` Validate Sales Order
- `12.2` Confirm Sales Order
- `13.1` Generate Customer Invoice
- `13.2` Post Invoice
- `13.3` Update Billing Status
- `14.1` Process Fulfilment & Shipment
- `14.2` Update Shipment Status
- `14.3` Notify Partner / Customer
- `14.4` Update Order Status
- `15.1` Calculate Rebate Eligibility
- `15.2` Calculate Earned Rebates
- `15.3` Track MDF Utilization
- `15.4` Validate Rebate & MDF Claims
- `16.1` Approve Rebate & MDF
- `16.3` Process Rebate & MDF
- `16.4` Report Rebate & MDF
- `A.1` Sync Partner Profile
- `A.2` Sync Partner Account
- `B.1` Sync Partner Profile with F&O
- `B.2` Sync Partner Account
- `C.1` Synchronize Sales Order to
- `C.2` Synchronize Sales order with

## Extracted text

Start
B2B Partner
Management
FINANCE
Commercial Terms
Synchronization
Input: F&O Commercial Setup
Activities : 
4.1
Sync Pricing & Discounts
4.2
Sync Rebate Structure
Output: Updated Partner
Commercial Data in Zinfi
4
Text
B2B Through Reseller Process 
Overview
This process illustrates the end-to-end
reseller sales lifecycle, from partner
recruitment and enablement through
customer acquisition, sales execution,
fulfilment, financial processing, and rebate
settlement.
# 1: Partner Ecosystem Development 
& Demand Generation
From Partner Strategy & Recruitment to Partner
Enablement, Joint Marketing, and Qualified Partner
Lead Generation
Channel Partner Strategy
Partner Recruitment & Qualification
Partner Contracting & Commercial Setup
Partner Onboarding & Enablement
Joint Marketing & Demand Generation
Partner Lead Generation & Performance
1
PARTNER MANAGEMENT
Partner Onboarding &
Qualification
Input: Partner Program
Framework & Channel Policies
Activities : 
2.1
Capture Partner Applications
2.2
Evaluate Partner Eligibility
2.3
Approve Partner Enrollment
Output: Approved Partner Profile
2
No
Partner 
Approved ?
PARTNER MANAGEMENT
Partner Contracting &
Commercial Setup
Input: Partner Program
Framework & Channel Policies
Activities : 
3.1
Create Partner Account
3.2
Define Partner Pricing &
Discounts
3.3
Define Rebate Eligibility &
Rules
3.4
Establish Partner
Agreements
Output: Active Partner Contract &
Commercial Terms
3
Y
Partner Nurturing
& Development
PARTNER MANAGEMENT
Partner Onboarding &
Enablement
Input: Partner Program
Framework & Channel Policies
Activities : 
5.1
Onboard Approved Partner
5.2
Provision Partner Access
5.3
Setup Partner Credentials
Output: Active Partner Account &
Portal Access
5
Integration
Partner Data Synchronization
Input: Active Partner Account
Activities : 
A.1 Sync Partner Profile
A.2 Sync Partner Account
Information
Output: Partner Data Available in
D365 CE
A
SALES
Partner Data Available in CRM
Input: Partner Data Synced from
PRM
Activities : 
6.1
Partner Data Availability in
CRM
6.2
Partner Data (Status/               
        Health/Score/Training /             
        complaince / engagement /       
        trends) made avaialable
6.3   Sync Partner Data with F&O
Output: Partner Data Available in
D365 CE
6
Integration
Partner Data Synchronization
Input: Active Partner Account in
CE
Activities : 
B.1 Sync Partner Profile with F&O
B.2 Sync Partner Account
Information with F&O
Output: Partner Data Available in
D365 F&O
B
PARTNER MANAGEMENT
Partner Training & Enablement
Input: Active Partner Account &
Portal Access
Activities : 
7.1
Provide Partner Training
7.2
Deliver Certification Programs
7.3
Share Sales & Marketing
Content
7.4
Track Training Completion
Output: Enabled & Certified Partner
Network
7
PARTNER MANAGEMENT
Channel Partner Stragey
Input: Business Goals & Channel
Objectives
Activities : 
1.1
Define Partner Strategy
1.2
Define Partner Tiers & Eligibility
1.3
Define Partner Benefits &
Incentives
1.4
Define Rebate & MDF
Frameworks
Output: Partner Program
Framework & Channel Policies
1
FINANCE
Partner Data Available 
in F&O
Input: Partner Data synced from CE
Activities : 
6.1
Parnter Data Avl in F&O
Output: Updated Partner
Commercial Data F&O
6
MARKETING
Joint Marketing & Demand
Generation
Input: Enabled & Certified Partner
Network
Activities : 
8.1
Plan Joint Marketing Activities
8.2
Allocate MDF Budgets
8.3
Create Target Segments
8.4
Execute Campaigns &
Customer Journeys
Output: Partner-Generated Leads
& Campaign Engagement Data
8
MARKETING
Partner Lead Generation &
Performance
Input: Partner-Generated Leads &
Campaign Engagement Data
Activities : 
9.1
Generate Partner-Sourced
Leads
9.2
Track Campaign Performance
9.3
Measure Lead Generation
Outcomes
Output: Qualified Partner-Sourced
Leads
9
Sales-Ready Partner
Ecosystem
Start
B2B Direct Sales
Journey through
Reseller
SALES
Lead Registration &
 Qualification
Input: Qualified Partner-Sourced
Leads
Activities : 
1.1
Register Partner-Generated
Leads
1.2
Validate & Qualify Leads
1.3
Assign or approve lead
ownership
Output: Qualified Partner Leads
1
Yes
No
Lead 
Qualified? 
SALES
Opportunity Management
Input: Qualified Partner Leads
Activities : 
2.1
Create & Manage
Opportunities
2.2
Track Opportunity Progression
2.3
Manage Partner & Sales
Collaboration
Output: Qualified Sales
Opportunity
2
Unqualified
Partner Lead
SALES
Quotation & Pricing
Input: Qualified Sales
Opportunities
Activities : 
3.1
Create Quotations
3.2
Apply Partner Pricing &
Discounts & Promos & Start -   
        End Date
3.3
Define Commercial Terms
3.4
Negotiate & Revise Quotations
3.5
Obtain Customer Sign-off
Output: Customer Decision for
Quote 
3
Yes
Quote 
Approved ?
SALES
Customer Contracting
Input: Customer Approved
Quotation
Activities : 
6.1
Create Customer Contract
6.2
Associate Partner Commercial
Terms
6.3
Finalize Contractual
Agreements
Output: Active Customer Contract
& Commercial Terms
6
No
Quotation Revision
& Rework
SALES
Product & Pricing Management
Input:Product Catalog & Pricing
Policies
Activities : 
4.1  Maintain Products
4.2  Manage Selling Prices
4.3  Manage Promos
Output: Products & Base Pricing
Available for Sales
4
FINANCE
Commercial Pricing Management
Input:Product Catalog & Pricing
Policies
Activities : 
5.1  Maintain Trade Agreement
5.2  Manage Cust Groups
5.3  Maintain Pricing Discounts
5.2  Maintain Promos
Output: Customer-Specific Pricing
& Discount Rules
5
Integration
Contract Synchronization
Input: Active Customer Contract &
Commercial Terms
Activities : 
A.1 Synchronize Contract Details to
D365 F&O
Output: Contract Synced with F&O
A
FINANCE
Contract Data Available 
in F&O
Input: Active Contract Data synced
from CE
Activities : 
7.1
Contract Data Available in F&O
Output: Updated Contract Data in
F&O
7
PARTNER
Order Capture / Management
Input: Active Customer Contract
& Commercial Terms
Activities : 
8.1
Create Customer Order
8.2
Validate Pricing & Entitlements
8.3
Submit Order
Output: Submitted Customer Order
8
RETAIL OPERATIONS
Order Processing /Management
Input: Received Order
Activities : 
11.1 Validate and convert order to
Sales Order
Output: Validated Order 
9
SALES
Sales Order Approval
Input: Validated & Submit Sales
Order for fulfillment
Activities : 
12.1 Validate Sales Order
12.2 Confirm Sales Order
11.3 Submit Sales Order for
fulfillment
Output: Confirmed Sales Order
Ready for Fulfilment 
10
Integration
Order Processing
Input: Submitted Customer Order
Activities : 
A.1 Synchronize Order to
Commerce HQ
Output: Order Synced with
Commerce HQ
B
Integration
Sync Order with F&O & CRM
Input: Validated Sales Order
Activities : 
C.1 Synchronize Sales Order to
D365 F&O
C.2 Synchronize Sales order with
CRM
Output: Order Synced with D365
F&O and CRM
C
Fulfilment
Req Submitted ?
WAREHOUSE
Fulfillment & Shipment
 
Input: Order Released for
Fulfillment
Activities : 
14.1 Process Fulfilment & Shipment
14.2 Update Shipment Status
14.3 Notify Partner / Customer
14.4 Update Order Status
Output: Fulfilled Order & Delivery
Confirmation
11
Order Fulfillment
Process
FINANCE
Invoicing 
Input: Fulfilled Order & Delivery
Confirmation
Activities : 
13.1 Generate Customer Invoice
13.2 Post Invoice
13.3 Update Billing Status
Output: Posted Customer Invoice
12
No
Yes
Revenue
Recognized?
Deferred Revenue
Processing
FINANCE
Payment Collection
Input: Posted Customer Invoice
Activities : 
14.1 Process Customer Payments
14.2 Apply Payments Against
Invoices
14.3 Manage Receivables &
Collections
Output: Payment Collected &
Receivables Settled
13
FINANCE
Rebate & MDF Calculation
Input: Cash Collected &
Receivables Settled
Activities : 
15.1 Calculate Rebate Eligibility
15.2 Calculate Earned Rebates
15.3 Track MDF Utilization
15.4 Validate Rebate & MDF Claims
Output: Approved Rebate & MDF
Settlements
14
FINANCE
Rebate & MDF Settlement
Input: Approved Rebate & MDF
Settlements
Activities : 
16.1 Approve Rebate & MDF
Settlements
16.3 Process Rebate & MDF
Payouts
16.4 Report Rebate & MDF
Performance
Output: Rebate & MDF Obligations
Settled
15
Partner Transaction
Lifecycle Complete
# 2: Partner Sales, Fulfilment 
& Incentive Management
From Partner Lead Qualification and Sales Execution
through Order Fulfilment, Revenue Realization, and
Rebate Settlement
Lead Registration & Qualification
Opportunity Management
Quotation & Pricing
Customer Contracting
Order Capture
Sales Order Processing
Fulfilment & Shipment
Invoicing
Cash Collection
Rebate & MDF Calculation
Rebate & MDF Settlement
2
