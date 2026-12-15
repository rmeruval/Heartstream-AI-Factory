---
id: PF-SA-015
kind: process_flow
title: ZINFI PRM Partner Lifecycle
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/ZINFI_PRM_Partner_Lifecycle (Annexure Ref Id_ 98).drawio.png
sha256: 3a62517d5ef2aab40488a76ebd26270e8b4edb93d7d420c491890771e3d19d88
---

## Lanes

- Partner Onboarding
- Leads and Opportunities
- Quote, Order and Fulfilment
- Install Base and Service
- Planning and Monitoring

## Activities

- `1` Partner Onboarding in ZINFI; individual or bulk-load partner records; due diligence, contract and signature
- `2` Approved?
- `3` Sync Approved Partner to D365; only after the approval point; ZINFI and D365 IDs cross-referenced; mandatory CRM account / contact fields
- `4` Partner Setup and Access; partner login and reseller portal; trade agreement set up in F&O
- `5` Lead Assigned to Partner; HeartStream creates and assigns lead; partner accesses lead in ZINFI
- `6` Partner Works Lead in ZINFI; progress, closure and outcome updated; partner-originated leads possible
- `7` Deal conflict?
- `8` Deal Registration (Gap); end customer and partner identified; matching and conflict rules not designed; exclusive vs non-exclusive per product
- `9` Quote Created; quote via ZINFI native or D365 API; quoting tool decision pending
- `10` Tiered Discount Approval; approver level set by discount threshold; finance at highest level, about 1 business day
- `11` Sales Order Created in CRM; confirmed quote creates the order; linked ZINFI opportunity updated
- `12` Fulfilment and Invoicing; F&O / API fulfil the order; fulfilment and invoice status to ZINFI
- `13` Install Base Created; trigger: shipment or delivery (open); source and owner to be decided
- `14` Partner Case / Service Request; raised in ZINFI; synced to CRM for triage
- `15` Training and Certification; Veeva LMS as partner training system; status synchronized to CRM
- `16` Partner Business Planning; planning stays in ZINFI; agreed data synced to CRM
- `17` Forecast and Pipeline Visibility; partner pipeline visible in D365; 12-month rolling forecast (AED)
- `18` Monitor Sync and Exceptions; identifiers, duplicates, failed messages; errors logged and reprocessed

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
