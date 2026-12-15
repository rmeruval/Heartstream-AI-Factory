---
id: PF-SA-009
kind: process_flow
title: Lead Scoring and Qualification
application: Sales
origin: UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/67_Lead_Scoring_and_Qualification.png
sha256: db3a833e3b91be95348039e63220455bbcd92a84fd991d359675dc0890471dd3
---

## Lanes

- D365 Sales

## Activities

- `1` Lead created: capture full inquiry details, lead source mandatory
- `2` Duplicate check on email, phone and contact warning shown; representative continues if unique
- `3` Perform lead nurturing activities
- `4` System calculates lead score 1-5 from approved criteria and weight; recalculate on change
- `5` Qualification criteria met? (budget, lead time, buyer, quantity, intent)
- `6` Pre-qualification review: mandatory info, duplicates removed, customer details
- `7` Assign owner: District Manager (prospects) and manager or Corporate Account Manager (deal size)
- `8` Customer type? B2C / B2B
- `9` Approved Account exists?
- `10` Qualify lead: mark Qualified, link Contact or Account for B2B; retain score
- `11` Opportunity created; primary contact; ownership carries over; audit history
- `12` Complete sequence of follow-up tasks
- `13` System triggers Sales Accelerator sequence to guide follow-up
- `14` Lead still viable?
- `15` Disqualify lead: reason mandatory (Lost, Cannot Contact, No Longer Interested, Cancelled)
- `16` Disqualified
- `17` B2C exists existing Contact (email duplicated); create or associate Contact; no Account created
- `18` Partner led lead?
- `19` Authorized user reactivates lead; returns to nurture; status, reason, notes and activities retained
- `20` Restricted return to nurture
- `21` Request account creation from Customer Master team; track request until approved
- `22` Account approval
- `23` District Manager (IM) / Partner Account Manager (PAM), KAM, or CAM directs partner from ZINFI; link partner visible on lead

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
The sprint plan for this POC names Sprint 2 as the sprint where this feature is complete. Process cases are in `Business_Sub_Process/67 - Lead Scoring & Qualification`. Score, nurture, partner, ZINFI, and the other blocked functional cases are not copied into those process cases.
