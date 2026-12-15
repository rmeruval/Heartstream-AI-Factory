---
id: PF-CS-002
kind: process_flow
title: Partner Feedback Routing and Escalation
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/141_Omnichannel_Routing.png
sha256: 21a621afd149af92caa292335e5ad97d66ed54e7a630ef3ecb0839eeed599e48
---

## Lanes

- Service Partner
- Routing (D365 CS)
- Service Manager
- Complaints and Service

## Activities

- `1` Partner creates case in partner portal (feedback or escalation request)
- `2` Classify account as B2B or B2C; segment visible on case
- `3` Route all partner feedback to global Complaints queue (automatic)
- `4` Partner requested escalation?
- `5` Also route to global Service Escalation queue (PSEs filter by product)
- `6` Customer Service Manager assigns cases from queues to a user or team; owner and assignment history visible on case
- `7` Complaints team reviews 100% of partner feedback and determines whether it is a complaint
- `8` Service team handles escalated case; work performed locally by service partner (no engineer assigned in CRM)

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
