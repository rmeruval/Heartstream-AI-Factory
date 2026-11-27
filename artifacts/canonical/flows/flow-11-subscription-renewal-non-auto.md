---
id: FLOW-11
kind: e2e_flow
title: Subscription renewal (non-auto)
origin: E2E flows/11-Subscription renewal (non-auto).pdf
sha256: e06752b72770bece3b9bac728026e3f7bd87b3c128c83aad5a674043755f8ecb
duplicate_of: 
---

## Lanes

SALES, SERVICE, OPERATIONS

## Activities

- `1.1` Review active terms
- `1.2` Check renewal dates
- `1.3` Assess auto-renewal
- `2.1` Send renewal notice
- `2.2` Present renewal terms
- `2.3` Enable cancellation
- `3.1` Review renewal details
- `3.2` Proceed to checkout
- `3.3` Process payment
- `4.1` Create Subscription order
- `4.2` Sync order to Commerce HQ
- `4.3` Validate renewal order details
- `4.4` Confirm Renewal Transaction
- `5.1` Extend entitlement period
- `5.2` Update subscription status
- `5.3` Maintain service access
- `6.1` Display renewal confirmation
- `6.2` Send confirmation email
- `6.3` Update subscription history
- `A.1` Synchronize Order to

## Extracted text

Start
Service Operations
Subscription Monitoring
Input: Active Subscriptions
Activities : 
1.1 Review active terms
1.2 Check renewal dates
1.3 Assess auto-renewal
Output: Renewal Decision
CUSTOMER
Customer renewal notification
Input: Renewal Candidates
Activities : 
2.1 Send renewal notice
2.2 Present renewal terms
2.3 Enable cancellation
Output: Customer Response
2
No
Yes
Review Renewal
notification
Cancel 
Auto renewal
RETAIL OPERATIONS
Subscription renewal processing
Input: Customer Approval
Activities : 
3.1 Review renewal details
3.2 Proceed to checkout
3.3 Process payment
Output: Payment Confirmation
3
          RETAIL OPERATIONS   
Order Processing
 
Input: Renewal Order
Activities : 
4.1 Create Subscription order
4.2 Sync order to Commerce HQ
4.3 Validate renewal order details
4.4 Confirm Renewal Transaction
Output: Validated & Confirmed
order
Service Operations
Entitlement Renewal (D365 CE)
Input: Upgrade Activated
Activities : 
5.1 Extend entitlement period
5.2 Update subscription status
5.3 Maintain service access
Output: Active Subscription
CUSTOMER
Customer Confirmation
Input: Active Subscription
Activities : 
6.1 Display renewal confirmation
6.2 Send confirmation email
6.3 Update subscription history
Output: Renewal Recorded
6
1
4
5
# 11: Subscription renewal (non-auto) 
This process illustrates the Remote Connectivity Subscription Renewal
journey, covering expiry notifications, customer-initiated renewals, and
service continuity within the Heartstream ecosystem.
The process enables customers to renew expiring subscriptions
through self-service purchasing, payment processing, and
renewal confirmation.
Integration
Order Processing
Input: Sales Order
Activities : 
A.1 Synchronize Order to
Commerce HQ
Output: Order Synced with
Commerce HQ
A
END
