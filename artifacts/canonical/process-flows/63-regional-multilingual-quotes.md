---
id: PF-SA-008
kind: process_flow
title: Regional and Multilingual Quotes
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/63_ Regional & Multilingual Quotes.png
sha256: 5b54ed7a1a23281e2bf045c6bfafdd7066176601eaf97a4191de642bcfd43e5a
---

## Lanes

- Sales Users
- D365 CRM

## Activities

- `1` Select quotation language based on customer country or region
- `2` Generate quotation document; Europe: EN, DE, NL, FR, IT, ES; APAC: JA, ZH-CN
- `3` Translated template labels, headings and standard text
- `4` Values, pricing and quantities unchanged

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
