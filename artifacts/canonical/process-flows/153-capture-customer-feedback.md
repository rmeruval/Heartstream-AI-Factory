---
id: PF-CS-007
kind: process_flow
title: Capture Customer Feedback
application: Customer Service
origin: UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS/153_Capture_Customer_Feedback.png
sha256: f463e0c6d4182e39119edce6f2b89c760565bf7c33ce4104811b931c1ee6d3e5
---

## Lanes

- Partner / Customer
- D365 CRM
- Reporting

## Activities

- `1` Submit feedback via ZINFI standard questionnaire (partner) or CMS portal (customer or partner); mandatory questions completed
- `2` Feedback case created with origin, partner, customer, product, serial, event date and attachments
- `3` Auto-route to global service queue; escalation requests also to escalation queue
- `4` Service manager reviews queue and assigns case to user or team
- `5` Classify complaint, feedback or escalation to PSE; set priority; audit history
- `6` Complaint?
- `7` Complaints team resolves and closes complaint
- `8` Feedback or escalation to PSE; case owner resolves and closes
- `9` Record resolution and type; response and status sent to ZINFI; partner communication on timeline
- `10` Trend dashboards by category, product, service partner and channel (standard view)

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
