---
id: FLOW-14
kind: e2e_flow
title: Affiliates Programs
origin: E2E flows/14 - Affiliates Programs.pdf
sha256: c110861470abbdefa1763ecb667c1ed33e9cb1fdb84779e9ce75532e39e9f31e
duplicate_of: 
---

## Lanes

MARKETING, SALES, FINANCE, OPERATIONS

## Activities

- `1.1` Define affiliate program strategy
- `1.2` Define affiliate types &
- `1.3` Define commission structures &
- `1.4` Define channel governance &
- `2.1` Maintain Products
- `2.2` Manage Selling Prices
- `2.3` Define commission
- `2.4` Execute affiliate contracts
- `2.5` Activate affiliate relationship
- `3.1` Maintain Trade Agreement
- `3.2` Manage Cust Groups
- `3.3` Maintain Pricing Discounts
- `3.4` Enable affiliate participation
- `4.1` Maintain affiliate discounts &
- `4.2` Associate promotions with
- `4.3` Publish affiliate offers to
- `5.1` Customer Discovers Product
- `5.2` Place Order on Channel
- `5.3` Capture Order & Customer
- `6.1` Validate and convert order to
- `7.1` Validate Sales Order
- `7.2` Confirm Sales Order
- `8.1` Submit fulfilment request
- `9.1` Process Fulfilment & Shipment
- `9.2` Update Shipment Status
- `9.3` Notify Customer
- `9.4` Update Order Status
- `10.1` Generate Customer Invoice
- `10.2` Post Invoice
- `10.3` Update Billing Status
- `11.1` Recognize Revenue
- `12.1` Capture Demand Signals
- `12.2` Analyze Sales Performance
- `12.3` Generate Demand Forecasts
- `12.4` Support Inventory Planning
- `12.5` Monitor Forecast Accuracy
- `A.1` Synchronize Order to
- `B.1` Synchronize Sales Order to
- `C.1` Synchronize Sales Order to
- `C.2` Synchronize Sales Order with
- `D.1` Synchronize Order Status to
- `E.1` Consolidate Sales, Orders &
- `E.2` Analyze Campaign,
- `E.3` Generate Business Insights &
- `F.1` Capture Sales & Marketplace
- `F.2` Integrate Performance Metrics
- `F.3` Collect Ratings & Reviews
- `F.4` Analyze Customer Sentiment
- `F.5` Monitor Platform Performance

## Extracted text

Start
PARTNER MGMT
Affiliate Program
Strategy
Input: Business case for
affiliate/associates program
Activities : 
P1.1  Define affiliate program strategy
P1.2  Define affiliate types &
participation criteria
P1.3  Define commission structures &
incentive models
P1.4  Define channel governance &
operating model
Output: Affiliate program strategy
defined
P1
# 14: Affiliates Programs
Retailer & Associates Partner 
Channel Management
Heartstream defines its marketplace channel strategy
(e.g., TikTok Shop and other platforms), recruits and
contracts partners, completes onboarding and
enablement activities, executes joint marketing and
promotional campaigns, captures orders and
revenue, manages fulfillment and invoicing, supports
forecasting and weeks-of-coverage planning, and
delivers integrated reporting across sales, inventory,
retailer data, customer reviews, and platform
performance.
CUSTOMER
Order 
Capture
Input: Customer demand
generated via campaigns
Activities : 
5.1 - Customer Discovers Product
5.2 - Place Order on Channel
Platform
5.3 - Capture Order & Customer
Details
Output: eCommerce order
created
SCM
Forecasting & WoC Planning
Input: Posted Customer Invoice
Activities : 
12.1 - Capture Demand Signals
12.2 - Analyze Sales Performance
12.3 - Generate Demand Forecasts
12.4 - Support Inventory Planning
12.5 - Monitor Forecast Accuracy
Output: Forecasts generated
PARTNER MGMT
Affiliate
Promotions
Input: Affiliate pricing & eligibility
defined
Activities :
4.1  Maintain affiliate discounts &
promotions
4.2  Associate promotions with
affiliate programs
4.3  Publish affiliate offers to
eCommerce channels
Output: Affiliate offers published to
eCommerce channels
MARKETING
Affiliate Marketing &
Demand Generation
Input: Affiliates enabled to
promote
Activities : 
1.1  Launch affiliate marketing
campaigns
1.2  Share promotional content &
offers
1.3  Drive consumer traffic to
HeartStream e-Shop
1.4  Track affiliate-generated leads
& conversions
Output: Affiliate-driven traffic &
leads generated
RETAIL OPERATIONS
Order Processing 
Management
Input: Received eCommerce Order
Activities : 
6.1 - Validate and convert order to
Sales Order
Output: Validated Order 
6
Integration
Sync Order with F&O
Input: Validated Sales Order
Activities : 
B.1 - Synchronize Sales Order to
D365 F&O
Output: Order Synced with D365
F&O
B
RETAIL OPERATIONS
Sales Order 
Approval
Input: Validated Sales Order
Activities : 
7.1  - Validate Sales Order
7.2 - Confirm Sales Order
Output: Confirmed Sales Order
Ready for Fulfilment 
7
YES
NO
Fulfilment
Req Submitted ?
SALES
Fulfillment 
Request. 
Input: Confirmed Sales Order
Activities : 
8.1 - Submit fulfilment request
Output: Order Released for
Fulfilment
8
WAREHOUSE
Fulfillment & 
Shipment 
Input: Order Released for
Fulfillment
Activities : 
9.1 - Process Fulfilment & Shipment
9.2 - Update Shipment Status
9.3 - Notify Customer
9.4 - Update Order Status
Output: Fulfilled Order & Delivery
Confirmation
9
Integration
Sync Order with SPS/DHL
Input: Validated Sales Order
Activities : 
C.1 - Synchronize Sales Order to
SPS Commerce
C.2 - Synchronize Sales Order with
DHL
Output: Order Synced with D365
F&O
C
Integration
Sync Order Status
Input: Changed Sales Order
Activities : 
D.1 - Synchronize Order Status to
CE/Copernicus App
Output: Synchronize Order Status
to CE/Copernicus App
Integration
Order Processing
Input: eCommerce Order
Activities : 
A.1 - Synchronize Order to
Commerce HQ
Output: Order Synced with
Commerce HQ
A
FINANCE
Invoicing
Input: Fulfilled Order / Installed
Base Record
Activities : 
10.1 - Generate Customer Invoice
10.2 - Post Invoice
10.3 - Update Billing Status
Output: Posted Customer Invoice
10
FINANCE
Revenue Recognition
Input: Posted Customer Invoice
Activities : 
11.1 Recognize Revenue
Output: Recognized Revenue
Integration
Sync Order Status
Input: Changed Sales Order
Activities : 
E.1 - Consolidate Sales, Orders &
Inventory Data
E.2 - Analyze Campaign,
Conversion & Platform Performance
E.3 - Generate Business Insights &
Trends
Output: Synchronize Order Status
to CE
Integration
Retailer Data & Customer Voice
Integration
Input: Channel & platform sales
activity
Activities : 
F.1 - Capture Sales & Marketplace
Data
F.2 - Integrate Performance Metrics
F.3 - Collect Ratings & Reviews
F.4 - Analyze Customer Sentiment
F.5 - Monitor Platform Performance
Output: Retailer, platform data
captured
4
1
5
D
E
F
11
12
SALES
Product & Pricing Management
Input:Product Catalog & Pricing
Policies
Activities : 
2.1  Maintain Products
2.2  Manage Selling Prices
Output: Products & Base Pricing
Available for Sales
2
FINANCE
Commercial Pricing Management
Input:Product Catalog & Pricing
Policies
Activities : 
3.1  Maintain Trade Agreement
3.2  Manage Cust Groups
3.3 Maintain Pricing Discounts
Output: Customer-Specific Pricing
& Discount Rules
3
PARTNER MGMT
Affiliate Recruitment
& Contracting
Input: Affiliate program strategy
defined
Activities :
 
P2.1  Recruit affiliate partners
P2.2  Review affiliate eligibility
P2.3  Define commission
agreements
P2.4  Execute affiliate contracts
P2.5  Activate affiliate relationship
Output: Affiliate relationships
activated
P2
PARTNER MGMT &
MARKETING
Affiliate Onboarding
& Enablement
Input: Activated affiliate
relationship
Activities :
 
P3.1  Onboard approved affiliates
P3.2  Provide marketing &
promotional assets
P3.3  Assign affiliate IDs, links or
promo codes
P3.4  Enable affiliate participation
Output: Affiliates onboarded &
enabled to promote
P3
END
