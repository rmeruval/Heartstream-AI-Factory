---
id: FLOW-17
kind: e2e_flow
title: Procure to Pay
origin: E2E flows/17-Procure to Pay.pdf
sha256: a19858ce6c6f631afadc7876b7e015157c5ebe09395ba1919ed3f76f7936d622
duplicate_of: 
---

## Lanes

FINANCE, OPERATIONS, PROCUREMENT

## Activities

- `1.1` Identify demand (MRP,
- `1.2` Create purchase requisition &
- `1.3` Submit PR for approval
- `2.1` Source vendor via RFQ (if
- `2.2` Create purchase order, add
- `2.3` Confirm PO & send to vendor
- `3.1` Register arrival & post product
- `3.2` Update on-hand inventory
- `4.1` Register & pool vendor
- `4.2` Perform 2-way / 3-way invoice
- `4.3` Approve invoice for posting
- `5.1` Create payment proposal &
- `5.2` Generate payment (EFT /
- `5.3` Settle transaction & post
- `C.1` Synchronize Purchase Order to
- `C.2` Synchronize Purchase Order with

## Extracted text

D365 F&O Procure to Pay
This process illustrates the D365 Finance & Operations Procure to
Pay journey, consolidated across requisitioning, sourcing & order
creation, goods receipt, invoice matching, and payment settlement,
with integration touchpoints back into D365 F&O.
Start
Procure to Pay
REQUESTER
Demand & Requisition
 
Input: Planned Order / Business
Need
Activities: 
1.1 Identify demand (MRP,
min/max, or manual)
1.2 Create purchase requisition &
lines
1.3 Submit PR for approval
Output: Approved Purchase
Requisition
1
PR Approved?
Return to
Requester
PROCUREMENT
Sourcing & PO Creation
 
Input: Approved Requisition
Activities: 
2.1 Source vendor via RFQ (if
required) & select bid
2.2 Create purchase order, add
charges & tax
2.3 Confirm PO & send to vendor
Output: Confirmed Purchase
Order
2
PO Approved?
Revise &
Resubmit PO
WAREHOUSE
Goods Receipt
 
Input: Confirmed PO / Vendor
Shipment (ASN)
Activities: 
3.1 Register arrival & post product
receipt
3.2 Update on-hand inventory
Output: Goods Receipt Posted
3
Quality Passed?
Return to Vendor /
Quality Hold
ACCOUNTS PAYABLE
Vendor Invoice Processing
 
Input: Vendor Invoice + Goods
Receipt
Activities: 
4.1 Register & pool vendor
invoice
4.2 Perform 2-way / 3-way invoice
matching
4.3 Approve invoice for posting
Output: Approved Invoice Posted
4
Invoice Matched
(Tolerance)?
Invoice Hold /
Exception
FINANCE
Payment & Settlement
 
Input: Approved Invoice
Activities: 
5.1 Create payment proposal &
approve method
5.2 Generate payment (EFT /
check / ISO 20022)
5.3 Settle transaction & post
payment
Output: Payment Posted - P2P
Complete
5
End
Procure to Pay
Complete
No
Yes
No
No
Yes
No
Yes
Integration
Sync Order with SPS/DHL
Input: Validated Purchase Order
Activities : 
C.1 Synchronize Purchase Order to
SPS Commerce
C.2 Synchronize Purchase Order with
DHL
Output: Goods Receipt posted order
Synced with D365 <>DHL
A
YES
Purchase order
Released to warehouse
