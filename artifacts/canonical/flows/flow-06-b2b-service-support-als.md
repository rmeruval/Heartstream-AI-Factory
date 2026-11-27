---
id: FLOW-06
kind: e2e_flow
title: B2B Service Support (ALS)
origin: E2E flows/06. B2B Service Support (ALS).pdf
sha256: 6438697dd2fc208e6acd46513088cd8a6525a327b3966fa41c3bb5fa44af992e
duplicate_of: 
---

## Lanes

SALES, FINANCE, SERVICE, OPERATIONS

## Activities

- `1.1` Diagnosis of device issue
- `1.2` Spare parts identification
- `1.3` Warranty checks
- `2.1` Create spare parts order
- `2.2` Submit spare parts order
- `3.1` Validate warranty, entitlement or
- `3.2` Review order eligibility
- `3.3` Create Spare parts sales order
- `4.1` Validate inventory availability
- `4.2` Allocate spare parts
- `4.3` Release order for fulfillment
- `5.1` Receive fulfillment spare parts
- `5.2` Receive returned spare parts
- `6.1` Pick, pack and ship spare parts
- `6.2` Generate shipment tracking
- `6.3` Update shipment status
- `7.1` Receive and install spare parts
- `7.2` Verify installation and device
- `7.3` Create spare part return request
- `8.1` Return unused spare parts
- `9.1` Track and receive return
- `9.2` Record and process return
- `9.3` Close return

## Extracted text

Start
Customer reports
ALS device issue
AUTHORIZED SERVICE
PROVIDER
Diagnosis  
Input: Multi-Channel Customer
Service Request
Activities : 
1.1 - Diagnosis of device issue
1.2 - Spare parts identification
1.3 - Warranty checks
Output: Determine Warranty /
Chargeback scenario 
1
WAREHOUSE
Inventory checks
Input: Spare parts Sales Order
Activities : 
4.1 Validate inventory availability
4.2 Allocate spare parts
4.3 Release order for fulfillment
Output: Order Released for
fulfillment
4
WAREHOUSE
Shipment process
Input: Spare Parts Sales Order
Activities : 
6.1  Pick, pack and ship spare parts
6.2  Generate shipment tracking
6.3 Update shipment status
Output: Confirmed delivery to
service distributor
6
WAREHOUSE
Returns processing
Input: Defective/unused spare
part
Activities : 
9.1 Track and receive return
shipment
9.2 Record and process return
receipt
9.3 Close return
Output: Close return transaction
9
AUTHORIZED SERVICE
PROVIDER
Spare parts consumption
Input: Spare parts
Activities : 
7.1 Receive and install spare parts
7.2 Verify installation and device
working
7.3 Create spare part return request
if applicable and review eligibility
Output: Device issue resolved
7
Returns to be
processed?
Spare parts process
completed
SERVICE OPERATIONS
Spare Parts Request Review
Input: Spare parts order request
Activities : 
3.1 Validate warranty, entitlement or
service contract as applicable
3.2 Review order eligibility
3.3 Create Spare parts sales order
Output: Spare Parts Sales Order
AUTHORIZED SERVICE
PROVIDER
Spare Parts Order submission
Input: Device issue diagnosis
and warranty scenario
Activities : 
2.1 Create spare parts order
request for identified spare parts
2.2 Submit spare parts order
Output: Spare parts order
request 
2
3
# 6: Spare Parts processing
This covers the spare parts processing life cycle
commencing from diagnosis to identifying the
required spare parts, fulfilling them and returns
processing, if applicable
1
FINANCE
Order fulfillment and Returns
Input: Released spare parts order
Activities : 
5.1 - Receive fulfillment spare parts
order request and downstream
activities
5.2 - Receive returned spare parts
Output: Order fulfillment and
returns
5
SALES
Return Merchandise Authorization
(RMA)
Input: Returned spare parts
Activities : 
8.1 - Return unused spare parts 
Output: Spare parts returned
8
No
Yes
