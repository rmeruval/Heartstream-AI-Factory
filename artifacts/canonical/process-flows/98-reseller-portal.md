---
id: PF-CS-016
kind: process_flow
title: Reseller Portal
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/98 - Reseller Portal.png
sha256: ad54025ddd0fffd69eb5d01f8b111704a0e2fab3e742b142ad8dd1292e0dbb3a
---

## Lanes

- Partner Portal
- D365 Customer Service
- Veeva

## Activities

- `1` Raise request
- `2` Complete intake questionnaire
- `3` Capture case details (case type, case category)
- `4` Case created in Partner Portal
- `5` Case created in D365 and routed to global queue
- `6` Complaints / feedback team reviews case
- `7` Triage case
- `8` Transfer case to respective queue
- `9` Complaint?
- `10` Complaint record created in Veeva
- `11` Investigate; record root cause and resolution description
- `12` More information required?
- `13` Record additional communication on case
- `14` Resolve case
- `15` Resolution visible to partner on original case

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
