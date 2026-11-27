---
id: FLOW-05
kind: e2e_flow
title: B2B Service Request (AED)
origin: E2E flows/05. B2B Service Request (AED).pdf
sha256: cba7ae8a4b0013c86413312d08c268921ad1cd184751be004b5eceb4bd3370db
duplicate_of: 
---

## Lanes

SALES, FINANCE, SERVICE, PROCUREMENT

## Activities

- `1.1` Distributor Identify defective
- `1.2` Submit Warranty Replacement
- `1.3` Provide Device Serial Number
- `1.4` Provide Failure Details
- `1.5` Upload Supporting Warranty
- `2.1` Review Warranty Request
- `2.2` Review Customer Account,
- `2.3` Validate Entitlement Eligibility
- `3.1` Generate Warranty
- `3.2` Submit Request to F&O
- `4.1` Receive Return Order from CE
- `5.1` Validate Inventory Availability
- `5.2` Reserve Inventory
- `5.3` Release Order for fulfillment
- `6.1` Generate RMA / Return
- `6.2` Pick Replacement
- `6.3` Pack & Ship Replacement Item
- `6.4` Generate Tracking Number
- `6.5` Confirm Delivery
- `7.1` Update Tracking Number
- `7.2` Update Confirm Delivery
- `8.1` Distributor Returns Defective
- `8.2` DHL Tracks Return Shipment
- `8.3` Warehouse Receives Return
- `8.4` Inspect Returned Device
- `9.1` Confirm Replacement
- `9.2` Update Warranty Case/RMA
- `9.3` Notify Distributor
- `9.4` Close Warranty Transactions
- `10.1` Receive Released Faulty
- `10.2` Generate Shipment
- `10.3` Package Device for
- `10.4` Schedule Shipment to Failure
- `10.5` Dispatch Device and Update
- `11.1` Receive Faulty Device from
- `11.2` Confirm Shipment Delivery
- `11.3` Log Device Receipt
- `11.4` Assign Device for Failure
- `11.5` Notify Relevant Stakeholders of

## Extracted text

Start
Warrant
Replacement
Journey
B2B Service Support (AED) Warranty 
Replacement Process Overview
This process illustrates the end-to-end warranty replacement
journey for AED devices and accessories, from defect
identification by a distributor through warranty validation,
replacement order fulfillment, shipment tracking, return
processing, and warranty closure.
#1: Warranty Replacement 
Journey
From Warranty Replacement Request,
validation, fulfillment, RMA and warranty
closure.
Warranty Replacement Request
Warranty Validation & Approval
RMA Authorization
Return Order Creation
Replacement Order Fulfillment
Shipment Tracking
Return Equipment Processing
Warranty Closure
No
Warranty Request
Complete
Zinfi / Service Partner Portal
Warranty Replacement Request
Input: Defective AED device or
Accessory Serial Number, Failure
Description, Support Documents.
Activities : 
1.1
Distributor Identify defective
AED devices/Accessory
1.2
Submit Warranty Replacement
Request
1.3
Provide Device Serial Number
1.4
Provide Failure Details
1.5
Upload Supporting Warranty
Documentation
Output: Warranty Replacement
Request Submitted
1
D365 Customer Service
Warranty Validation &
Authorization
Input: Warranty Replacement
Request
Activities : 
2.1
Review Warranty Request
2.2
Review Customer Account,
Installed Device information,
warranty coverage
2.3
Validate Entitlement Eligibility
Output: Warranty Authorization
2
Warranty Eligibile
Warranty Rejected
1
D365 Customer Service
RMA & Replacement Order
Creation
Input: Approved Warranty
Authorization
Activities : 
3.1
Generate Warranty
Replacement/ Return Order
Request
3.2  Submit Request to F&O
Output: RMA and Replacement
Order Created
3
No
Warehouse / SCM
Inventory Validation
Input: Replacement Order
Activities : 
5.1
Validate Inventory Availability
5.2
Reserve Inventory
5.3  Release Order for fulfillment
Output: Fulfillment Order Released
5
Inventory Available?
DHL / SPS Commerce
Shipment Fulfillment & Tracking
Input: Released Fulfillment Order
Activities : 
6.1
Generate RMA / Return             
        Instructions
6.2   Pick Replacement
Device/Accessories
6.3
Pack & Ship Replacement Item
6.4   Generate Tracking Number
6.5  Confirm Delivery
Output: Replacement Device
Delivered
6
Integration
Sync Fulfillment & Tracking with
SCM/Sales
Input: Fulfillment Tracking
Information
Activities : 
7.1
Update Tracking Number
7.2 Update Confirm Delivery
Output: Replacement Device
Delivered
7
DHL / Distributor
Return Equipment Processing 
Input: RMA Authorization
Activities : 
8.1
Distributor Returns Defective
Device
8.2  DHL Tracks Return Shipment
8.3  Warehouse Receives Return
Equipment
8.4  Inspect Returned Device
Output: Return Equipment
Processed
8
Return Received?
D365 Customer Service
Warranty Closure
Input: Delivery Confirmation +
Return Processing Results
Activities : 
9.1
Confirm Replacement
Completed
9.2
Update Warranty Case/RMA
Status
9.3
Notify Distributor
9.4  Close Warranty Transactions
Output: Warranty Replacement
Closed
9
Follow-up /
Exception Handling
Process
NO
Warranty
Replacement Process
Completed
Yes
Backorder /
Procurement Process
NO
Finance
Input: Return & Replacement
Order
Activities : 
4.1
Receive Return Order from CE
Output: Return order request
created
4
DHL / SPS Commerce
Faulty Device Dispatch to DHL
Input: Returned Device Processed
Activities : 
10.1 Receive Released Faulty
Device for Shipment
10.2 Generate Shipment
Documentation
10.3 Package Device for
Transportation
10.4 Schedule Shipment to Failure
Analysis Lab
10.5 Dispatch Device and Update
Tracking Information
Output: Faulty Device In Transit to
Failure Analysis Lab
10
R&D / Failure Analysis Lab
DHL dispatching Faulty Device to
R&D
Input: Faulty Device In Transit to
Failure Analysis Lab
Activities : 
11.1 Receive Faulty Device from
DHL
11.2 Confirm Shipment Delivery
11.3 Log Device Receipt
11.4 Assign Device for Failure
Analysis
11.5 Notify Relevant Stakeholders of
Receipt
Output: Faulty Device Available
for Failure Analysis
11
