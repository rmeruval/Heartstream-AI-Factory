---
id: FLOW-01
kind: e2e_flow
title: B2B Direct Sales
origin: E2E flows/01. B2B Direct Sales.pdf
sha256: ac5f557ba97443e02e01f583c7afdc1b608e3a2898e24da48d72b2a99a4827db
duplicate_of: 
---

## Lanes

MARKETING, SALES, CUSTOMER/PARTNER, FINANCE, OPERATIONS

## Activities

- `1.1` Aggregate Cust Data
- `1.2` Build Customer Profiles
- `1.3` Segment Customers
- `2.1` Define Campaign Strategy
- `2.2` Execute Campaigns
- `2.3` Monitor Camp Performance
- `3.1` Generate Leads
- `3.2` Score & Qualify Leads
- `3.3` Identify MQLs
- `4.1` Create Opportunities
- `4.2` Manage Sales Pipeline
- `4.3` Track Sales Activities
- `4.4` Identify Upsell/Cross-Sell
- `4.5` Manage Sales Forecast /
- `4.6` Review Sales Analytics &
- `5.1` Maintain Products
- `5.2` Manage Selling Prices
- `6.1` Maintain Trade Agreement
- `6.2` Manage Cust Groups
- `6.3` Maintain Pricing Discounts
- `7.1` Create Quotations
- `7.2` Add Products, Services, SaaS /
- `7.3` Define Payment / Invoicing
- `7.4` Negotiate & Revise Quote
- `7.5` Share with Customer for
- `8.1` Obtain customer approval
- `9.1` Create Customer Contracts
- `9.2` Manage Commercial
- `9.3` Associate Contract Terms
- `9.4` Associate multiple customer
- `10.1` Customer Accesses B2B Portal
- `10.2` Browse Products & Pricing
- `10.3` Review Cart & Checkout
- `10.4` Create eCommerce Order
- `11.1` Validate and convert order to
- `12.1` Validate Sales Order
- `12.2` Confirm Sales Order
- `13.1` Submit fulfilment request
- `14.1` Process Fulfilment & Shipment
- `14.2` Update Shipment Status
- `14.3` Notify Customer
- `14.4` Update Order Status
- `15.1` Generate Customer Invoice
- `15.2` Post Invoice
- `15.3` Update Billing Status
- `16.1` Recognize Revenue
- `17.1` Process Customer Payments
- `17.2` Apply Payments to Invoices
- `17.3` Manage Receivables &
- `A.1` Handover Qualified Leads
- `A.2` Assign Lead Ownership
- `A.3` Route Lead to Sales Team
- `B.1` Synchronize Order to
- `C.1` Synchronize Sales Order to
- `D.1` Synchronize Sales Order to
- `D.2` Synchronize Sales Order with
- `E.1` Synchronize Order Status to
- `F.1` Verify Order Fulfilment
- `F.2` Create Installed Base Record

## Extracted text

Start
B2B Direct Sales
Journey
Yes
No
Lead 
Qualified ? 
MARKETING
Customer Data & Segmentation
Input: Multi-Source Customer &
Engagement Data
Activities : 
1.1 - Aggregate Cust Data 
1.2 - Build Customer Profiles
1.3 - Segment Customers
Output: Target Customer
Segments
1
Automation
Sales Lead handoff
Input: Qualified Sales Leads
Activities : 
A.1 Handover Qualified Leads
A.2 Assign Lead Ownership
A.3 Route Lead to Sales Team
Output: Sales Accepted Leads
(SALs)
A
Lead 
Re-engagement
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
Opportunity Mangaement
Input: Sales Accepted Leads
Activities : 
4.1 Create Opportunities
4.2 Manage Sales Pipeline
4.3 Track Sales Activities
4.4 Identify Upsell/Cross-Sell           
      Opportunities
4.5 Manage Sales Forecast /           
      Forecast Categories/ Win Lost   
      Analysis  
4.6 Review Sales Analytics &           
      Forecast Reports
Output: Qualified Sales
Opportunities
4
Quotation 
Approved ?
SALES
Quotation Approval
Input: Customer Decision
Activities : 
8.1 Obtain customer approval         
and sign-off
Output: Customer Decision Stage
8
SALES
Contract Management
Input: Customer Approved
Quotation
Activities : 
9.1
Create Customer Contracts
9.2
Manage Commercial                 
Agreements
9.3
Associate Contract Terms 
&
Pricing
9.4   Associate multiple customer     
        sites
Output: Active Customer Contract &
Contract Pricing Terms
9
CUSTOMER/PARTNER
Order Capture / Management
Input: Customer Approved
Quotation
Activities : 
10.1 Customer Accesses B2B Portal
10.2 Browse Products & Pricing
10.3 Review Cart & Checkout
10.4 Create eCommerce Order
Output: eCommerce Order Created
10
System Equipped for
Sales Processing
MARKETING
Lead Assessment
Input: Marketing Qualified Leads
(MQLs)
Activities : 
3.1 Generate Leads
3.2 Score & Qualify Leads
3.3 Identify MQLs
Output: Qualified Sales Leads
MARKETING
Campaign Management
Input: Qualified Target
Segments & Marketing Leads
Activities : 
2.1 Define Campaign Strategy
2.2 Execute Campaigns
2.3 Monitor Camp Performance
Output: Marketing Qualified
Leads (MQLs)
2
3
Start
Sales Processing
Journey
RETAIL OPERATIONS
Order Processing /Management
Input: Received eCommerce Order
Activities : 
11.1 Validate and convert order to
Sales Order
Output: Validated Order 
11
Integration
Order Processing
Input: eCommerce Order
Activities : 
B.1 Synchronize Order to
Commerce HQ
Output: Order Synced with
Commerce HQ
B
Integration
Sync Order with F&O
Input: Validated Sales Order
Activities : 
C.1 Synchronize Sales Order to
D365 F&O
Output: Order Synced with D365
F&O
C
RETAIL OPERATIONS
Sales Order Approval
Input: Validated Sales Order
Activities : 
12.1 Validate Sales Order
12.2 Confirm Sales Order
Output: Confirmed Sales Order
Ready for Fulfilment 
12
Fulfilment
Req Submitted ?
SALES
Fulfillment Request
 
Input: Confirmed Sales Order
Activities : 
13.1 Submit fulfilment request
Output: Order Released for
Fulfilment
13
WAREHOUSE
Fulfillment & Shipment
 
Input: Order Released for
Fulfillment
Activities : 
14.1 Process Fulfilment & Shipment
14.2 Update Shipment Status
14.3 Notify Customer
14.4 Update Order Status
Output: Fulfilled Order & Delivery
Confirmation
14
Integration
Sync Order with SPS/DHL
Input: Validated Sales Order
Activities : 
D.1 Synchronize Sales Order to
SPS Commerce
D.2 Synchronize Sales Order with
DHL
Output: Order Synced with D365
F&O
D
Integration
Sync Order Status
Input: Changed Sales Order
Activities : 
E.1 Synchronize Order Status to
CE
Output: Synchronize Order Status
to CE
Automation
Install base Generation
Input: Fulfilled Order Status
Activities : 
F.1
Verify Order Fulfilment
F.2
Create Installed Base Record
Output: Installed based order
E
F
FINANCE
Invoicing
Input: Fulfilled Order / Installed
Base Record
Activities : 
15.1 Generate Customer Invoice
15.2 Post Invoice
15.3 Update Billing Status
Output: Posted Customer Invoice
15
FINANCE
Revenue Recognition
Input: Posted Customer Invoice
Activities : 
16.1 Recognize Revenue
Output: Recognized Revenue
16
FINANCE
Cash Collection
Input: Posted Customer Invoice
Activities : 
17.1 Process Customer Payments
17.2 Apply Payments to Invoices
17.3 Manage Receivables &
Collections
Output: Cash Collected &     
Receivables Settled
17
Text
B2B Direct Sales Process Overview
This process illustrates the end-to-end B2B
Direct Sales journey, spanning customer
acquisition, sales conversion, order
execution, fulfilment, financial processing,
and installed base creation within the
Heartstream ecosystem.
# 1: Demand Generation & Sales
From Customer Data & Segmentation to Customer
Contract Creation
Customer Insights 
Marketing Campaigns 
Lead Qualification 
Opportunity Management 
Quotation & Pricing 
Contract Management
1
# 2: Order to Cash Fulfillment
From Order to Cash Collection 
Order Capture
Order Processing 
Fulfilment 
Install Base Generation 
Invoicing
Revenue Recognition 
Cash Collection
2
Yes
Contracted
Customer?
Standard Quote
Process
No
SALES
Quotation & Pricing
Input: Customer Needs
Activities : 
7.1 Create Quotations
7.2 Add Products, Services, SaaS / 
      Subscriptions as applicable
7.3 Define Payment  / Invoicing       
      Terms 
7.4 Negotiate & Revise Quote
7.5 Share with Customer for             
      Approval
Output: Customer Decision Stage
7
Customer Signoff /
PO Process
