---
id: PF-SA-005
kind: process_flow
title: Sales Order-to-Cash Governance
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/436_Sales_Order-to-Cash_Governance.png
sha256: 45b66fdb30ddb7a2f7fcaec337a9545d067f9d4475ff8d7266c61f044a458941
---

## Lanes

- D365 Sales
- D365 F&O

## Activities

- `1` Prepare opportunity or sales order
- `2` Account Master, Reseller / Banner?
- `3` Block quote and order creation; show restriction message
- `4` Credit Flags (B2B)?
- `5` Create sales order directly
- `6` Convert quote to sales order
- `7` Carry customers, currency, products, qty, prices and ROI to order
- `8` Confirm order type and channel
- `9` Filter and report on order type and channel
- `10` Demo product?
- `11` Add demo product on order line (unique product identified)
- `12` Generate sales order PDF (preview, download, print)
- `13` Set Status Reason = For Fulfilment
- `14` Sync sales order to F&O
- `15` Receive order and execute fulfilment
- `16` Send order and line fulfilment status (full or partial)
- `17` Display order and line fulfilment status (read-only)
- `18` Generate invoice and payment status
- `19` Send invoice and payment status
- `20` Display invoice and payment status (read-only)
- `21` Validate customer legal, tax and credit details
- `22` Sync Account Status Reason (Active) to CRM

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
