---
id: PF-SA-014
kind: process_flow
title: Contact and Account Management
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/OOB BPM 5_Contact & Account Management.pdf
sha256: 10b2b69e3e4ead8b7c7cff1b4141c95f39d73125628d8fc0b6d7fb0ec0d212c2
---

## Lanes

- Zinfi
- D365 CRM Customer Master
- D365 F&O (Finance / Credit)
- Controls and Governance

## Activities

- `1` Partner Onboarding and Master (ZINFI); due diligence, contract and approval; approved partners and partner contacts synced to D365
- `2` Create Account (Draft); account created in Draft status only; mandatory info; unique Account ID; one account per legal organization; duplicate warning; merge by Customer Master team
- `3` Sync Draft Account to F&O; draft account sent via Dual-write; no dependency on contact creation; failures logged, retried, visible to support
- `4` Account Activated in CRM; status updated Draft to Active; F&O Party ID stored in CRM; account available for orders
- `5` Create and Maintain Contacts; linked to account; multiple per account; name, email or phone, country / region; duplicate check on email
- `6` Maintain Functional Roles; decision maker, technical contact, sponsor; contract signer, buyer, finance; service, marketing, sales, other
- `7` Due Diligence and Credit Check; legal and tax validation; credit check and credit limit review; performed by Finance / Credit team
- `8` Account approved?
- `9` Customer Approved in F&O; customer activated; credit terms set; approved status synced to CRM
- `10` Rejected: reason recorded and synced to CRM; account stays Draft
- `11` Audit History; old value, new value, changed by, changed on; applies to account, contact and partner master changes
- `12` Access and Visibility; Commercial Ops create / update account records; Sales read-only view of marketing, service, cases and complaints
- `13` Draft Account Restriction; quote allowed before full onboarding; order creation blocked until account is Active

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
The US 83027 process folder was removed from `Business_Sub_Process`.
