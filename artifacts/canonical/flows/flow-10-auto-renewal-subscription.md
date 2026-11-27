---
id: FLOW-10
kind: e2e_flow
title: Auto-renewal subscription
origin: E2E flows/10 - Auto-renewal subscription.pdf
sha256: ec16dfe840c8e3d8b4a40d4960af734b13fe5f7dabd4ef433f3922a472c43bfd
duplicate_of: 
---

## Lanes

SALES, SERVICE, OPERATIONS

## Activities

- `1.1` Review active terms
- `1.2` Identify Expiring Subscriptions
- `1.3` Check auto-renewal Status
- `2.1` Send expiry notification
- `2.2` Display renewal options
- `2.3` Present renewal terms
- `3.1` Initiate renewal
- `3.2` Generate renewal order
- `3.3` Process payment
- `3.4` Confirm transaction
- `4.1` Sync order to HQ
- `4.2` Validate order details
- `5.1` Create entitlement
- `5.2` Activate upgrade rights
- `5.3` Confirm purchase
- `6.1` Extend entitlement period
- `6.2` Update subscription status
- `6.3` Maintain service access
- `7.1` Display renewal confirmation
- `7.2` Send confirmation email
- `7.3` Update subscription history
- `A.1` Synchronize Order to

## Extracted text

Start
Service Operations
Subscription Monitoring
Input: Active Subscriptions
Activities : 
1.1 Review active terms
1.2 Identify Expiring Subscriptions
1.3 Check auto-renewal Status
Output: Renewal Decision
CUSTOMER
Customer renewal notification
Input: Renewal Candidates
Activities : 
2.1 Send expiry notification
2.2 Display renewal options
2.3 Present renewal terms
Output: Customer Response
2
No
Yes
Customer Renews?
Cancel 
renewal
RETAIL OPERATIONS
Subscription renewal processing
Input: Customer Approval
Activities : 
3.1 Initiate renewal
3.2 Generate renewal order
3.3 Process payment
3.4 Confirm transaction
Output: Renewed Subscription
3
          RETAIL OPERATIONS
Order Processing
 
Input: Renewal Order
Activities : 
4.1 Sync order to HQ
4.2 Validate order details
Output: Validated order
SCM
Order Processing
Input: Validated Order
Activities : 
5.1 Create entitlement
5.2 Activate upgrade rights
5.3 Confirm purchase
Output: Upgrade Activated
5
Service Operations
Entitlement Renewal (D365 CE)
Input: Upgrade Activated
Activities : 
6.1 Extend entitlement period
6.2 Update subscription status
6.3 Maintain service access
Output: Active Subscription
CUSTOMER
Customer Confirmation
Input: Active Subscription
Activities : 
7.1 Display renewal confirmation
7.2 Send confirmation email
7.3 Update subscription history
Output: Renewal Recorded
7
1
4
6
# 10: Auto-renewal subscription
This process illustrates the Remote Connectivity 
Subscription Renewal journey, covering 
customer notifications, automated renewals, 
and service continuity.The process displays the 
seamless subscription renewal through auto-
renewal management, payment processing, and 
customer confirmation.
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
