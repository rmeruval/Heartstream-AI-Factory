---
id: PF-CS-018
kind: process_flow
title: Case Work Management
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/OOB BPM 7_ Case Work Management.png
sha256: 5ea5db91073041348b7c611efeaeb84ed6fe980a2046be26d4bc12020fc9e9d2
---

## Lanes

- Service Agent / PSE
- Service Experts (Engineering)
- Complaints Team
- Regional / CS Manager
- D365 Customer Service

## Activities

- `1` Flag potential duplicate cases; ICS case creation
- `2` Investigate and duplicate case; technical investigation; view attachments
- `3` Create tasks and request FA Lab support; tasks in Analysis field
- `4` Document root cause and resolution steps; root cause, steps
- `5` Record root cause and resolution; update to service partner
- `6` Merge or close duplicate cases; if potential, merge into primary case
- `7` Capture investigation notes; findings and requests
- `8` Formal complaint closure; complaints team only; copy of the case created in Veeva
- `9` Close case and task; resolution type, status
- `10` Reopen closed case; history kept intact

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
