---
id: PF-CI-010
kind: process_flow
title: Account-Based Marketing Strategy and Activation
application: Customer Insights
origin: UpdatedProcesFlowDiagrams/Customer Insights/Process Flow Images_CI/59-Account‑Based Marketing (ABM) Strategy & Activation.drawio.png
sha256: b890faa90db3ee822728efd3f5284d2ebe0ddde8d7a6624556cfab933bfb6e43
---

## Lanes

- Inputs and Data Sources
- D365 Customer Insights
- D365 Customer Journeys

## Activities

- `1` Define ABM Targeting Criteria; industry / vertical and region; product ownership and engagement; strategic tier; maintained by authorized users
- `2` Account and Contact Data; account industry, region, product ownership; contact role, function, job title; consent and communication preferences
- `3` Identify Target Accounts; apply ABM criteria to account data; identify strategic target accounts; refreshes as account data changes
- `4` Identify Contacts in Accounts; link contacts to target account; check role / function / job title; check consent and comms eligibility; no contact data, no contact-level ABM
- `5` Contact eligible for marketing?
- `6` Exclude contact from audience
- `7` Review ABM Audience; eligible contacts per target account; confirm audience before activation
- `8` Personalize ABM Communications; account and contact attributes used where supported; conditional content per account group / vertical; preview and test with representative profiles
- `9` Measure ABM Engagement; delivered / opened / clicked; supported responses; engagement tied to participating contact; filter by audience, journey or target group
- `10` Review ABM Results; engagement by target-account group; standard analytics only; no scoring or custom dashboards

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
