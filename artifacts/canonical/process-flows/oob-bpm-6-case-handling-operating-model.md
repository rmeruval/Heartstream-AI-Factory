---
id: PF-CS-017
kind: process_flow
title: Case Handling Operating Model
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/OOB BPM 6_ Case Handling Operating Model.png
sha256: b6b1f20bcc60a0d138aa03ed1a527b6fec8e0a54339bd843e9dddd2170cfca17
---

## Lanes

- System Administrator
- System / Queue
- PSE / Team Member
- Customer Service Manager

## Activities

- `1` Configure teams and queues; Service Escalation and Global Complaints queues
- `2` Route case to queue based on category; case stays in queue until assigned
- `3` Escalate to complaints team, PSE or R&D; service partner is first point of contact
- `4` View all escalation cases in one queue
- `5` Review case and assign to PSE; remove from escalation queue
- `6` Filter queue by product type; pick up cases; monitor multiple queues
- `7` Assign case to team or user by category and type; ownership change tracked in case audit history
- `8` Monitor cases by status and age; OOB dashboard: 30, 90, 120 day views

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
