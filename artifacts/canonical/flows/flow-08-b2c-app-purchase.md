---
id: FLOW-08
kind: e2e_flow
title: B2C app purchase
origin: E2E flows/08 - B2C app purchase.pdf
sha256: 35ce50e2d425d32c84153d108fd650e862799284d7dc99b8c721e0c79442cc61
duplicate_of: 
---

## Lanes

SALES, FINANCE, OPERATIONS

## Activities

- `1.1` Monitor Consumable Status
- `1.2` Identify Replacement Needs
- `1.3` Notify Consumer via App
- `1.4` Display Recommended
- `2.1` Auto-Add Replacement Items
- `2.2` Suggest Related Accessories
- `2.3` Review Cart & Checkout
- `2.4` Capture Delivery Details
- `2.5` Process Payment
- `3.1` Validate and convert order to
- `4.1` Validate Sales Order
- `4.2` Confirm Sales Order
- `5.1` Submit fulfilment request
- `6.1` Process Fulfilment & Shipment
- `6.2` Update Shipment Status
- `6.3` Notify Customer
- `6.4` Update Order Status
- `7.1` Generate Customer Invoice
- `7.2` Post Invoice
- `7.3` Update Billing Status
- `8.1` Recognize Revenue
- `A.1` Synchronize Order to
- `B.1` Synchronize Sales Order to
- `C.1` Synchronize Sales Order to
- `C.2` Synchronize Sales Order with
- `D.1` Synchronize Order Status to

## Extracted text

Start
CUSTOMER
App Notification & Product
Input: AED device usage data
Activities : 
1.1 - Monitor Consumable Status
1.2 - Identify Replacement Needs
1.3 - Notify Consumer via App
1.4 - Display Recommended
Output: Replacement products
recommended to consumer
1
Yes
CUSTOMER
Shopping Cart & Checkout
Input: Buy now selected
Activities : 
2.1 - Auto-Add Replacement Items
2.2 - Suggest Related Accessories
2.3 - Review Cart & Checkout
2.4 - Capture Delivery Details
2.5 - Process Payment
Output: eCommerce replacement
order created
2
RETAIL OPERATIONS
Order Processing /Management
Input: Received eCommerce Order
Activities : 
3.1
Validate and convert order to
Sales Order
Output: Validated Order 
3
Integration
Sync Order with F&O
Input: Validated Sales Order
Activities : 
B.1 Synchronize Sales Order to
D365 F&O
Output: Order Synced with D365
F&O
B
RETAIL OPERATIONS
Sales Order Approval
Input: Validated Sales Order
Activities : 
4.1
Validate Sales Order
4.2 Confirm Sales Order
Output: Confirmed Sales Order
Ready for Fulfilment 
4
SALES
Fulfillment Request
 
Input: Confirmed Sales Order
Activities : 
5.1 Submit fulfilment request
Output: Order Released for
Fulfilment
5
# 8: B2C app purchase
Copernicus App Driven AED
Consumables Replenishment
The Copernicus app proactively alerts customers
when AED pads or batteries require replacement,
enables one-click purchasing with items
automatically added to the cart, supports additional
accessory purchases, processes credit card payment,
sends confirmation via app and email, and fulfills the
order directly from Heartstream.
Integration
Order Processing
Input: eCommerce Order
Activities : 
A.1 Synchronize Order to
Commerce HQ
Output: Order Synced with
Commerce HQ
A
No
Consumer Taps Buy
Now?
No Purchase
Reminder Deffered
YES
NO
Fulfilment
Req Submitted ?
WAREHOUSE
Fulfillment & Shipment
 
Input: Order Released for
Fulfillment
Activities : 
6.1
Process Fulfilment & Shipment
6.2
Update Shipment Status
6.3
Notify Customer
6.4
Update Order Status
Output: Fulfilled Order & Delivery
Confirmation
6
Integration
Sync Order with SPS/DHL
Input: Validated Sales Order
Activities : 
C.1 Synchronize Sales Order to
SPS Commerce
C.2 Synchronize Sales Order with
DHL
Output: Order Synced with D365
F&O
C
Integration
Sync Order Status
Input: Changed Sales Order
Activities : 
D.1 Synchronize Order Status to
CE
Output: Synchronize Order Status
to CE
D
FINANCE
Invoicing
Input: Fulfilled Order / Installed
Base Record
Activities : 
7.1
Generate Customer Invoice
7.2
Post Invoice
7.3
Update Billing Status
Output: Posted Customer Invoice
7
FINANCE
Revenue Recognition
Input: Posted Customer Invoice
Activities : 
8.1
Recognize Revenue
Output: Recognized Revenue
8
END
