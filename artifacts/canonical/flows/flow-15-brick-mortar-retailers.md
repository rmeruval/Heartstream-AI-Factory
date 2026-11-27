---
id: FLOW-15
kind: e2e_flow
title: Brick & Mortar Retailers
origin: E2E flows/15 - Brick & Mortar Retailers.pdf
sha256: 622aa5a486d700fcb6dc320c10f5aa5fcd68a8cc394cf021f7a5edce9c132fd5
duplicate_of: 
---

## Lanes

MARKETING, SALES, FINANCE, OPERATIONS

## Activities

- `1.1` Define retail channel strategy
- `1.2` Identify target retailers & retail
- `1.3` Define retail programs & channel
- `1.4` Define pricing, discount &
- `2.1` Identify prospective retail
- `2.2` Evaluate retailer eligibility & fit
- `2.3` Define commercial terms &
- `2.4` Negotiate retailer agreements
- `2.5` Execute retailer contracts
- `3.1` Onboard approved retailers
- `3.2` Setup retailer account &
- `3.3` Share product catalogs &
- `3.4` Provide retailer training &
- `4.1` Define co-marketing &
- `4.2` Allocate Marketing
- `4.3` Execute retail & media
- `4.4` Manage promotions & in-store
- `4.5` Monitor campaign &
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
Channel Strategy & Platform
Management
Input: Business case for retail
channel expansion
Activities : 
1.1  Define retail channel strategy
1.2  Identify target retailers & retail
segments
1.3  Define retail programs & channel
objectives
1.4  Define pricing, discount &
promotion strategy
Output: Retail channel strategy &
pricing approach defined
1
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
Retailer Recruitment
& Contracting
Input: Retail channel strategy
defined
Activities :
 
2.1  Identify prospective retail
partners
2.2  Evaluate retailer eligibility & fit
2.3  Define commercial terms &
discounts
2.4  Negotiate retailer agreements
2.5  Execute retailer contracts
Output: Retailer contracts
executed
PARTNER MGMT
Partner Onboarding
& Enablement
Input: Executed retailer
contracts
Activities : 
3.1  Onboard approved retailers
3.2  Setup retailer account &
channel profile
3.3  Share product catalogs &
pricing
3.4  Provide retailer training &
onboarding materials
Output: Retailers onboarded &
enabled
MARKETING
Joint Marketing & Demand
Generation
Input: Retailers onboarded &
enabled
Activities : 
4.1  Define co-marketing &
promotional plans
4.2  Allocate Marketing
Development Funds (MDF)
4.3  Execute retail & media
campaigns
4.4  Manage promotions & in-store
activations
4.5  Monitor campaign &
promotional performance
Output: Qualified Customer
Demand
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
Retailer Data & Customer
Voice Integration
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
2
3
4
5
D
E
F
11
12
END
# 15: Brick & Mortar Retailers
Retail Partner Channel 
Management & Demand Planning
Heartstream develops and manages retail
partner channels through partner recruitment,
onboarding, joint marketing, sales execution,
fulfillment, forecasting, and integrated
performance reporting to drive revenue growth
and channel effectiveness.
