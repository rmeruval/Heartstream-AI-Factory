---
id: PF-SA-007
kind: process_flow
title: Installed Base Lifecycle and Data Quality Management
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/445_Installed_base_Lifecycle_Data_Quality.png
sha256: 0d66022acd5eef66e370f8918ab94b83a9c8aae76750035446a95330ef392c48
---

## Lanes

- D365 Sales
- D365 Service

## Activities

- `1` Create installed base record at shipment: serial number, product, ship-to, source order; as-shipped information read only
- `2` Partner tracings and change requests (supporting input only)
- `3` Authorized HeartStream users review tracings and manually apply approved changes; history preserved
- `4` Warranty start and end dates stored and visible on the installed base
- `5` Extended warranty dates and sales order reference recorded; updated once sales order is fulfilled
- `6` Assign authorized service partner manually
- `7` As-maintained customer data updated; changes tracked in audit history
- `8` Apply lifecycle status (scrapped, destroyed, damaged beyond repair, retired); record set inactive; history accessible

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
