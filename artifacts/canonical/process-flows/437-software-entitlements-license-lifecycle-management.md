---
id: PF-SA-006
kind: process_flow
title: Software Entitlements and License Lifecycle Management
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/437_Software_Entitlements_&_License_Lifecycle_Management.png
sha256: 2a2115f8384c54671c3d18abf2a34e7cf3f9436f96647d3de7e45d009fd7392f
---

## Lanes

- D365 Sales
- F&O Downstream

## Activities

- `1` Purchase add-on option via Sales Order line; select Installed Base (existing device) or continue without IB (new device)
- `2` F&O supplies license purchase information, linked to device serial number (incl. later add-ons)
- `3` Sales order associated with Installed Base; order lines visible on IB
- `4` Record device-level license: permanent or term-based; start and end dates; status; licensed configuration
- `5` Term-based license renewal due or expired?
- `6` Show current licensed capabilities and status against the device
- `7` Renewal recorded as new period; earlier validity periods retained
- `8` Monitor licenses: validity, status and purchase history by device and customer (dashboards and reports)

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
