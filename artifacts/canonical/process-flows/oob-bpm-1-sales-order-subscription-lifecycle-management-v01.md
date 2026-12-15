---
id: PF-SA-011
kind: process_flow
title: Sales Order and Subscription Lifecycle Management
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/OOB BPM 1 - Sales Order & Subscription Lifecycle Management_V01.jpg
sha256: a8d1f83ab5b5d37f9a56d1d572a1dc4c68a7865257b7891224ad6de2ae588585
---

## Lanes

- D365 Sales (CRM)
- D365 F&O

## Activities

- `1` Create Sales Order; from won quote or directly; customer, currency, products, qty and price
- `2` Account active?
- `3` Order creation blocked until account is Active
- `4` Add Order Lines; products, quantities and services added; pricing and price list used
- `5` Warranty / subscription line?
- `6` Capture Subscription Details; start date, end date or term; billing frequency (one time, monthly, quarterly); mandatory for subscription line
- `7` Correct Order Details
- `8` Order details complete?
- `9` Submit for Fulfilment; status reason = For Fulfilment; order locked for edit
- `10` Sync Sales Order to F&O; order and lines sent via Dual-write; subscription dates and billing frequency
- `11` Order and Billing Status in CRM; fulfilment and invoice status visible; read-only for sales user
- `12` Receive Sales Order; order created in F&O for fulfilment; subscription line details retained
- `13` Subscription line?
- `14` Pick and Release Products; start fulfilment
- `15` Create Warranty, Subscription and Billing Schedule; based on line start / end dates; billing per selected frequency
- `16` Invoice and Collect Payment; inventory per billing schedule; delivery status sent to CRM

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
