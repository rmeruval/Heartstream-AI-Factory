---
id: PF-SA-004
kind: process_flow
title: Professional Services Quoting and Approvals Management
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/429 - Professional Services Quoting & Approvals Management.png
sha256: 68d39841016563f703f10aa744532110854e9088e3ced16044b2dcacc6b79f97
---

## Lanes

- D365 CRM Sales

## Activities

- `1` Create quote (standard quote process)
- `2` Add device and / or service lines (agreement, training, installation)
- `3` Configurable device (e.g. template, pre-set)?
- `4` Apply configuration rules; block exclusive options; add or prompt dependent options
- `5` Mandatory modules added?
- `6` Add mandatory modules
- `7` Service agreement line?
- `8` Select agreement product; capture start date, end date and billing frequency
- `9` Submit quote for approval (same lifecycle as product quotes)
- `10` Quote approved?
- `11` Revise quote
- `12` Activate quote
- `13` Quote document shows agreement term and billing frequency
- `14` Set extended warranty dates on installed base (start = warranty end + 1 day)

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
