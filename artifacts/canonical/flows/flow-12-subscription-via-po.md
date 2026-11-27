---
id: FLOW-12
kind: e2e_flow
title: Subscription via PO
origin: E2E flows/12-Subscription via PO.pdf
sha256: c21f5ff43d95741a40ed28d5bf709201ae78e8c4f035be9433580d9c32fba357
duplicate_of: 
---

## Lanes

SALES, FINANCE, SERVICE, OPERATIONS

## Activities

- `1.1` Monitor active terms
- `1.2` Identify Expiring Subscriptions
- `1.3` Check Customer eligible for
- `2.1` Send expiry notification
- `2.2` Display renewal options
- `2.3` Present PO Renewal Option
- `3.1` Select renewal term
- `3.2` Create renewal request
- `3.3` Submit PO details
- `4.1` Receive sales order
- `4.2` Validate Subscription details
- `4.3` Review and approve order
- `5.1` Create renewal work order
- `5.2` Link approved order
- `5.3` Initiate entitlement renewal
- `6.1` Extend entitlement period
- `6.2` Update subscription status
- `6.3` Maintain remote connectivity
- `7.1` Generate invoice
- `7.2` Send customer invoice
- `7.3` Update billing status
- `8.1` Display renewal confirmation
- `8.2` Send confirmation email
- `8.3` Update subscription history
- `A.1` Synchronize Sales Order to

## Extracted text

Start
Service Operations
Subscription Monitoring
Input: Active Subscriptions
Activities : 
1.1 Monitor active terms
1.2 Identify Expiring Subscriptions
1.3 Check Customer eligible for
PO Billing
Output: Renewal Decision
CUSTOMER
Customer renewal notification
Input: Renewal Candidates
Activities : 
2.1 Send expiry notification
2.2 Display renewal options
2.3 Present PO Renewal Option
Output: Customer Response
2
No
Yes
Customer Renews
Via PO?
Cancel 
renewal
SERVICE OPERATIONS
Subscription renewal processing
Input: Order Decision
Activities : 
5.1 Create renewal work order
5.2 Link approved order
5.3 Initiate entitlement renewal
Output: Renewal Initiated
5
          RETAIL OPERATIONS
Entitlement Extension
 
Input: Renewal Initiated
Activities : 
6.1 Extend entitlement period
6.2 Update subscription status
6.3 Maintain remote connectivity
Output: Active Connectivity
Finance
Invoice Processing
Input: Approved Order
Activities : 
7.1 Generate invoice
7.2 Send customer invoice
7.3 Update billing status
Output: Invoice Issued
7
CUSTOMER
Customer Confirmation
Input: Active Subscription
Activities : 
8.1 Display renewal confirmation
8.2 Send confirmation email
8.3 Update subscription history
Output: Renewal Recorded
8
1
6
CUSTOMER
PO Submission
Input: Renewal Request
Activities : 
3.1 Select renewal term
3.2 Create renewal request
3.3 Submit PO details
Output: Submitted PO
3
RETAIL OPERATIONS
SO review and Confirm
Input: Submitted PO
Activities : 
4.1 Receive sales order
4.2 Validate Subscription details
4.3 Review and approve order
Output: Order Confirmation;
Notify Customer
4
#12: Subscription via P.O.
This process illustrates the Remote Connectivity Subscription
Renewal via Purchase Order journey, covering expiry
notifications, purchase order submission, and service continuity
within the Heartstream ecosystem.
The process enables customers to renew expiring subscriptions
through Purchase Order–based purchasing and renewal
processing.
Integration
Sync Order with F&O
Input: Validated Sales Order
Activities : 
A.1 Synchronize Sales Order to
D365 F&O
Output: Order Synced with D365
F&O
A
END
