---
id: FLOW-09
kind: e2e_flow
title: Software upgrade
origin: E2E flows/09. Software upgrade.pdf
sha256: f41cbd49350f8658f29a963789e72847e9a77231183d3f53e552ed869d0c6ea3
duplicate_of: 
---

## Lanes

SALES, FINANCE, SERVICE, OPERATIONS, SUPPLY

## Activities

- `1.1` Identify Upgrade-Eligible
- `1.2` Display Available Upgrade
- `1.3` Notify Customer of Upgrades
- `1.4` Present Upgrade Benefits &
- `2.1` Select Upgrade Features
- `2.2` Select Target Devices
- `2.3` Add Upgrade to Cart
- `3.1` Review Upgrade Details
- `3.2` Proceed to Checkout
- `3.3` Process Payment via Credit
- `4.1` Create Software Upgrade
- `4.2` Synchronize order to
- `5.1` Validate Upgrade Order
- `6.1` Create Software Upgrade
- `6.2` Confirm Software Upgrade
- `7.1` Create Software Upgrade
- `7.2` Sales Order
- `7.3` Synchronize Sales Order to
- `8.1` Associate Entitlement to
- `8.2` Associate Entitlement to
- `8.3` Activate Upgrade Entitlement
- `9.1` Authorize Package Download
- `9.2` Deliver Software Package
- `9.3` Complete Software Installation
- `10.1` Display Order Confirmation
- `10.2` Send Purchase Notification
- `10.3` Confirm Upgrade Download
- `10.4` Update Upgrade History
- `10.5` In-App Update Success
- `A.1` Synchronize Sales Order to
- `B.1` Generate Upgrade Work Order
- `B.2` Create Software Upgrade
- `C.1` Trigger Software Distribution
- `C.2` Publish Software Package for

## Extracted text

Start
Software Upgrade
Journey
Software Upgrade Process Overview
This process illustrates the end-to-end digital
software upgrade journey, from identifying eligible
devices and completing the upgrade purchase
through entitlement activation, software distribution,
device installation, and customer confirmation.
#1: Software Upgrade Purchase 
& Activation
From Upgrade Recommendation and Customer
Purchase to Entitlement Activation, Software
Distribution, and Successful Device Upgrade
Upgrade Eligibility & Recommendation
Upgrade Selection & Checkout
Checkout & Payment
Software Upgrade Order Creation
Order Validation
Entitlement Creation & Confirmation
Work Order & Sales Order Generation
Entitlement Activation
Software Distribution & Activation
Customer Notification & Order Completion
No
Upgrade 
Selected ?
Upgrade Deferred
Copernicus App
Upgrade Eligibility &
Recommendation
Input: Installed Base & Device
Configuration Data
Activities : 
1.1
Identify Upgrade-Eligible
Devices
1.2
Display Available Upgrade
Options
1.3
Notify Customer of Upgrades
1.4
Present Upgrade Benefits &
Supported Devices
Output: Upgrade Opportunity
Presented to Customers
1
Copernicus App
Upgrade Selection & 
Checkout 
Input: Upgrade Opportunity
Presented to Customer
Activities : 
2.1
Select Upgrade Features
2.2
Select Target Devices
2.3
Add Upgrade to Cart
Output: Software Upgrade Cart
Created
2
Copernicus App
Checkout & Payment
 
Input: Software Upgrade Cart
Created
Activities : 
3.1
Review Upgrade Details
3.2
Proceed to Checkout
3.3
Process Payment via Credit
Card / Confirmation on PO
Output: Paid Software Upgrade
Order
3
Retail Operations
Software Upgrade Order Creation
 
Input: Paid Software Upgrade
Order
Activities : 
4.1 Create Software Upgrade
Order
4.2
Synchronize order to
Commerce HQ
Output: Create Software Upgrade
Order
4
Integration
Sync Order with HQ Comm
Input: Validated Sales Order
Activities : 
A.1 Synchronize Sales Order to
HQ Commerce
Output: Order Synced with D365
F&O and CRM
A
Retail Operations
Order Validation
 
Input: Software Upgrade Order
Created
Activities : 
5.1 Validate Upgrade Order
Output: Create Software Upgrade
Order
5
SUPPLY CHAIN
Entitlement Creation &
Confirmation
Input: Validated Software
Upgrade Order
Activities : 
6.1
Create Software Upgrade
Entitlement
6.2
Confirm Software Upgrade
Purchase
Output: Active Software Upgrade
Entitlement
6
SERVICE OPERATIONS
Entitlement Activation
Input: Software Upgrade Work
Order Available
Activities : 
8.1
Associate Entitlement to
Customer
8.2
Associate Entitlement to
Devices
8.3
Activate Upgrade Entitlement
Output: Active Upgrade Entitlement
Ready for Distribution
8
Automation
Work Order Generation
Input: Active Software Upgrade
Entitlement
Activities : 
B.1 Generate Upgrade Work Order
B.2 Create Software Upgrade
Sales Order
Output: Upgrade Work Order &
Sales Order Created
B
FINANCE
Sales Order Synchronization
Input: Upgrade Work Order & Sales
Order Created
Activities : 
7.1
Create Software Upgrade
7.2
Sales Order
7.3
Synchronize Sales Order to
D365 F&O
Output: Software Upgrade Sales
Order Available in D365 F&O
7
Integration
Software Distribution
Request
Input: Active Upgrade Entitlement
Ready for Distribution
Activities : 
C.1 Trigger Software Distribution
System
C.2 Publish Software Package for
Download
Output: Software Package Available
for Download
C
SW Distribution System
Software Distribution &
Activation
Input: Software Package Available
for Provisioning
Activities : 
9.1
Authorize Package Download
9.2
Deliver Software Package
9.3
Complete Software Installation
& Activation
Output: Software Upgrade
Successfully Installed & Activated
9
Copernicus App
Customer Notification & 
Order Completion 
Input: Software Upgrade
Successfully Installed & Activated
Activities : 
10.1 Display Order Confirmation
10.2 Send Purchase Notification
10.3 Confirm Upgrade Download
10.4 Update Upgrade History
10.5  In-App Update Success
Notification
Output: Software Upgrade
Completed & Customer Notified
10
Device Software
Upgraded
1
