---
id: PF-SA-001
kind: process_flow
title: Quotation Management
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/104_ Quotation Management.png
sha256: dd837fd7469d6056dbc835a2fd635887a4a0d4cb42f1a7d648cbc74d1bd7c00b
---

## Lanes

- Sales Users
- D365 CRM
- Inventory Owner
- Integral Partner

## Activities

- `1` Create quote from opportunity; authorized roles; products only added
- `2` Add eligible demo unit by serial number; only units eligible for sale
- `3` Activate quote
- `4` Revise quote; earlier versions read only; revision history kept
- `5` Share quote as a document
- `6` Apply price list and contractual discounts; pricelist, country and currency; agreement discounts at product group and line level
- `7` Generate branded PDF
- `8` Track demo and truck units by serial and location; status, custody and dates recorded
- `9` Guided configuration of complex products; same rules in CRM, D365 and e-store

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
