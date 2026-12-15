---
id: PF-SA-002
kind: process_flow
title: Quote to Order, Approval and Fulfilment
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/115277_Feature_Quote_to_Order.drawio.png
sha256: dcf2e30f20383af5b67ed49faabdc79d7eae32b041751a7c11d7d5405909d57f
---

## Lanes

- CRM
- Customer
- ERP (F&O)

## Activities

- `1` Create Prospect; create account in Draft status; defer full customer-master validations
- `2` Price and Quote; price while account is Draft; prepare quotation in Draft
- `3` Apply Agreement Terms; link F&O agreement to quote; apply agreed discounts and terms
- `4` Issue Quote; issue only when approvals complete; preview, download or print PDF
- `5` Discount Routing; discount above agreement routed; correct approval level applied
- `6` Approver Decision; approve, reject, or return with comments
- `7` Customer Response; reviews quote; sends acceptance or PO email
- `8` Quote to Order; copy products, prices, discounts; account needs to have full details
- `9` Order Details; requested delivery date; sold-to, ship-to, bill-to; change ship-to
- `10` Direct Order Entry; order without lead, opp or quote; standard validation and approval apply
- `11` Agreement Sync; agreement created in F&O; synced to CRM
- `12` Send Order to ERP; fulfilment-marked orders only; price, tax, address, PO, delivery
- `13` ERP Status Return; order status returned to CRM
- `14` Fulfilment Visibility; progress visible in CRM; no duplicate entry

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
