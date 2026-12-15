---
id: PF-CS-014
kind: process_flow
title: Warranty Claims Management
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/453_Warranty_Claims_Management.png
sha256: e084fdac3b968df3e9b0d59303793ec5e411b4550a8fa8772ab8ba7fca46e01b
---

## Lanes

- Requestor
- D365 CS
- Service Distributor
- Service Team

## Activities

- `1` Submit warranty request via ZINFI; quality forwards feedback-reported requests to responsible service partner
- `2` Create case linked to product, install base and region; record batch no. and purchase timeframe (no serial for supplies)
- `3` Set warranty end date from product category period (AED battery 4y, monitor battery 1y, pads 2y, other 1y)
- `4` Under warranty or service contract?
- `5` Resolve by replacement (unit, part or trust-based supply); warranty claim or scrap; entitlement basis recorded; no labor
- `6` Out of warranty: chargeable to partner; replacement order raised from case
- `7` Service distributor delivers resolution; no onsite visit, work order or field engineer
- `8` Record resolution type, entitlement basis and outcome on case before closure

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
