---
id: FLOW-07B
kind: e2e_flow
title: B2C AED shop
origin: E2E flows/07. B2C AED shop.pdf
sha256: b749a033fb0cfcc62be8860e0ccf86d2d883ecd10a2986a47a664c35e951121f
duplicate_of: 
---

## Lanes

SALES, FINANCE, OPERATIONS

## Activities

- `1.1` Access e-Shop
- `1.2` Login / Register
- `1.3` Browse & Review Products
- `1.4` Add Items to Cart
- `2.1` Review & Update Cart
- `2.2` Checkout & Enter Address
- `2.3` Process Payment
- `2.4` Create Order Maintain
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
Product Discovery & Shopping
Input: Consumer initiates shopping
session
Activities : 
1.1 - Access e-Shop
1.2 - Login / Register
1.3 - Browse & Review Products
1.4 - Add Items to Cart
Output: AEDs & accessories
added to cart
1
CUSTOMER
Cart & Checkout
Input: Items added to cart
Activities : 
2.1 - Review & Update Cart
2.2 - Checkout & Enter Address
Details
2.3 - Process Payment
2.4 - Create Order Maintain
Order History
Output: eCommerce order
created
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
No
Yes
Fulfilment
Req Submitted ?
SALES
Fulfillment Request
 
Input: Confirmed Sales Order
Activities : 
5.1 Submit fulfilment request
Output: Order Released for
Fulfilment
5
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
# 7: B2C AED shop
Heartstream Direct-to-Consumer 
eShop Order Fulfillment
Consumers purchase AEDs and accessories through
the Heartstream eShop, complete payment via credit
card, receive order confirmation, and have products
shipped directly from Heartstream to their delivery
address.
Integration
Order Processing
Input: eCommerce Order
Activities : 
A.1 Synchronize Order to
Commerce HQ
Output: Order Synced with
Commerce HQ
A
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
Yes
No
   Inventory   
 Available?
Stock
Replenishment  
Manufacturing Order/
Request
