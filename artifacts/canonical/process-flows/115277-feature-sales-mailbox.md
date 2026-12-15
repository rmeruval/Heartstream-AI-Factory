---
id: PF-SA-003
kind: process_flow
title: Quotation to Order and Sales Mailbox
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/115277_Feature_Sales_Mailbox.png
sha256: 624b74173060b17f6985c38c72c91b14b91518dd4ee394c5bf1eacfe17b3d47c
---

## Lanes

- CRM
- Customer
- Mailbox

## Activities

- `1` Open Quote record in CRM and confirm latest saved information
- `2` Click Export to PDF
- `3` Select the dedicated template to generate pdf
- `4` Preview, download or print the PDF
- `5` Customer sends order email (products, quantities, sold-to/ship-to)
- `6` Email lands in the monitored HS functional mailbox
- `7` Mailbox-to-CRM rule creates Queue Item record in the CRM
- `8` Queue Item is visible in the dedicated Queue
- `9` Assign queue item (manual or rule-based routing)
- `10` Process order request by creating order record in CRM

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
