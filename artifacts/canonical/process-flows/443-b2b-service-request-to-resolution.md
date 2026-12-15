---
id: PF-CS-010
kind: process_flow
title: B2B Service Request to Resolution
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/443_B2B_Service_Request_to_Resolution.png
sha256: 468f65586e345f61762d19780a5bb2a4a0d52a7d4e1e62455da90a41b8f1ed57
---

## Lanes

- Call Center
- D365 Customer Service
- Commercial (F&O)

## Activities

- `1` Sign in to service portal; raise or track request
- `2` Call center logs ticket as case in Dynamics 365 (customer, product, serial number, event date)
- `3` Case created; if already reported, link to existing case (serial number, event date; merge after manual verification)
- `4` Entitlement valid?
- `5` Raise quote request in Commercial / F&O
- `6` Quote approved; entitlement updated
- `7` Escalation required?
- `8` Create work order (custom entity)
- `9` Resolve and close case; confirm with customer

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
