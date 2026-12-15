---
id: PF-CS-008
kind: process_flow
title: Service Contracts and Service Provision
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/435_ Service Contracts & Service provision.png
sha256: 65d353fb2c97f83249ec4d946cdc3819b71aaf187093147cb5e7d553f3402bab
---

## Lanes

- D365 Install Base
- Customer Service Team

## Activities

- `1` Maintain install base records by serial number; linked to the product; as-shipped data unchanged; current partner and distributor held
- `2` Update current service partner on install base; device sold on or moves to another region; previous and new values in audit history
- `3` Bulk update install bases to new service partner; new partner must be approved first; audit history recorded for each record
- `4` Determine service coverage from install base and contract; validity dates and warranty information; regions and products in contract
- `5` Access service agreements; view all service agreements; no record-level restrictions
- `6` Business users view contract status and coverage; consumption and provisioning outcomes

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
