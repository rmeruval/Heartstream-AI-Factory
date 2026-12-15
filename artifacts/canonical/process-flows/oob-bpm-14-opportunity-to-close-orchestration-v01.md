---
id: PF-SA-012
kind: process_flow
title: Opportunity-to-Close Orchestration
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/OOB BPM 14_ Opportunity-to-Close Orchestration V01.jpg
sha256: d03071774e889b3fe6498a75ca151a28f4b1afeafb6043fc4e87972aad175aa2
---

## Lanes

- D365 F&O (System)
- Sales User
- D365 CRM (System)
- Sales Manager
- ZINFI (Partner)

## Activities

- `1` Release New Products to CRM; new released products synced via Dual-write; available for selection in ZINFI
- `2` Create Opportunity for Existing Customer; linked to account and primary contact; created directly, no lead needed
- `3` Add Contacts with Deal Roles; multiple contacts per opportunity; deal-specific role for each contact
- `4` Add Products; select from F&O current catalogue; quantity and estimated revenue captured
- `5` Progress Stages and Log Activities; move through global sales stages; log emails, calls, meetings, notes, tasks
- `6` Assigned to partner?
- `7` Sync Opportunity to ZINFI; opportunity shared with assigned partner; partner updates synced back to CRM
- `8` Record Stage History and Timeline; each stage change date-stamped; activities shown chronologically on timeline
- `9` Close as Won / Lost; status, reason, actual revenue, close date; competitor and description
- `10` Enforce and Store Win-Loss Details; lost reason and lost revenue mandatory; closed record retained for reporting
- `11` Monitor Pipeline; by stage, count and expected revenue; filter by owner, region, products owned

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
The data (19) process folder was removed from `Business_Sub_Process`.
