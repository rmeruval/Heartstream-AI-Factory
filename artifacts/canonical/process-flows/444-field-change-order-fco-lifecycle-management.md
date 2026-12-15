---
id: PF-CS-011
kind: process_flow
title: Field Change Order Lifecycle Management
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/444_ Field Change Order (FCO) Lifecycle Management.png
sha256: 1ca0dbeb050145941f1cfc58bde8a136aeeaea242c7fca6e317b9c0a7417074d
---

## Lanes

- Corrections and Removal Team
- D365 CRM
- Service Partner (ZINFI)

## Activities

- `1` Create FCO on notification from Production
- `2` FCO views with status and filters; out-of-the-box FCO views
- `3` Tag affected devices; query install base by model and serial number; bulk import from Excel or add manually
- `4` Click Generate work order; publish on the chosen template
- `5` Dashboard of device outcomes
- `6` Restrict FCO access to Corrections and Removal team
- `7` Assign work order to service partner
- `8` FCO marked In Progress
- `9` FCO marked Completed when all work orders are completed
- `10` Sync FCO work orders to ZINFI

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
