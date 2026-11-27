---
id: FLOW-16
kind: e2e_flow
title: Ecommerce (B2B & B2C)
origin: E2E flows/16 - Ecommerce (B2B & B2C).pdf
sha256: f4e75bc2f2bf626e21725bb7f9a8f4f841cd6142147875fa18cc9a2af428dd2f
duplicate_of: 
---

## Lanes

MARKETING, SALES, FINANCE, OPERATIONS

## Activities

- `1.1` Define eCommerce channel
- `1.2` Define B2B & B2C channel
- `1.3` Identify channel partners &
- `1.4` Define channel objectives &
- `2.1` Recruit eCommerce channel
- `2.2` Define commercial terms &
- `2.3` Negotiate channel
- `2.4` Execute partner contracts
- `3.1` Onboard approved channel
- `3.2` Provide product catalogs &
- `3.3` Provide marketing &
- `3.4` Enable channel participation &
- `4.1` Plan marketing campaigns &
- `4.2` Manage MDF-funded activities
- `4.3` Execute digital & media
- `4.4` Drive traffic to eCommerce
- `4.5` Monitor campaign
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
1.1  Define eCommerce channel
strategy
1.2  Define B2B & B2C channel
operating model
1.3  Identify channel partners &
retailers
1.4  Define channel objectives &
growth plans
Output: Channel strategy & growth
plan defined
1
# 16: Ecommerce (B2B & B2C)
Direct Retail Commerce
Channel Management
(Build-to-Stock Expansion)
Following the build-to-stock launch, Heartstream can
establish and manage a direct retail channel by
recruiting and enabling retail partners, driving joint
demand generation, processing sales and fulfillment,
supporting forecasting and inventory planning, and
leveraging integrated reporting across channel
performance, customer engagement, and digital
marketing metrics.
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
Partner Recruitment
& Contracting
Input: Channel strategy &
growth plan defined
Activities :
 
2.1  Recruit eCommerce channel
partners
2.2  Define commercial terms &
discount structures
2.3  Negotiate channel
agreements
2.4  Execute partner contracts
Output: Partner contracts
executed
PARTNER MGMT
Partner Onboarding
& Enablement
Input: Partner contracts 
executed
Activities : 
3.1  Onboard approved channel
partners
3.2  Provide product catalogs &
pricing
3.3  Provide marketing &
promotional assets
3.4  Enable channel participation &
selling
Output: Channel partners
onboarded & enabled to sell
MARKETING
Joint Marketing & Demand
Generation
Input: Channel partners enabled
to sell
Activities : 
4.1  Plan marketing campaigns &
promotions
4.2  Manage MDF-funded activities
4.3  Execute digital & media
campaigns
4.4  Drive traffic to eCommerce
channels
4.5  Monitor campaign
performance & conversion
Output: Demand generated for
channels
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
