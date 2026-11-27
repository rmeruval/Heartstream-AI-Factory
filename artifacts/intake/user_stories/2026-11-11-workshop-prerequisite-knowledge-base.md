# Workshop prerequisite knowledge base

> From `/generate-user-stories-from-transcript`. Prerequisite materials define scope; transcript supplies requirements.

## Metadata

| Field | Value |
|-------|-------|
| Date | 2026-11-11 |
| Role | CRM Solution Architect |
| Domain | CRM |
| Prerequisite sources | None supplied |
| Pre-read | `D365_Customer Service_ServiceToResolution-11-09-2026 Deck.pptx` |
| Transcript (paired) | `Combined Workshops_ Customer Service - RMA Gong transcript_11-09-2026.txt` |
| Minutes | `HeartStream_-_Service_to_resolution_workshop_11-09-2026_MOM.docx` |
| Rulebook | `docs/intake/workshop-prerequisite-scope-rulebook.yaml` |
| MSD365 catalog | `docs/intake/msd365-business-entity-catalog.json` |

## Business context (summary)

The 9 November 2026 pre-read covers three slide 2 topics: RMA and warranty management (annexure 146), warranty claims management (annexure 453), and returns, exchanges, and order exception management (OOB BPM 2). The slides list process steps and decisions the session intended to close. They do not settle those decisions.

## In-scope objectives

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| OBJ-001 | Close the warranty system of record, registration approach and ownership, eligibility validation rules, claim approval requirements, and RMA creation and approval process. | Slide 4 | explicit |
| OBJ-002 | Close F&O integration, ASP or service provider involvement, regulatory reporting ownership, and warranty and RMA status tracking. | Slide 4 | explicit |
| OBJ-003 | Close the warranty claim lifecycle, eligibility, claim information, approval, cost and recovery, settlement, and reporting. | Slide 11 | explicit |
| OBJ-004 | Close the return and exchange lifecycle, authorization, cancellation, exchange and refund handling, exceptions, and fulfillment integration. | Slide 18 | explicit |

## In-scope modules / processes

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| MOD-001 | Warranty Registration and Asset Association | Slide 6 | explicit |
| MOD-002 | Warranty Claim and RMA Processing | Slide 6 | explicit |
| MOD-003 | Warranty Fulfillment, Repair and Service Execution | Slide 6 | explicit |
| MOD-004 | Closure, Compliance and Reporting | Slide 7 | explicit |
| MOD-005 | Warranty Claim Initiation | Slide 13 | explicit |
| MOD-006 | Warranty Eligibility Validation | Slide 13 | explicit |
| MOD-007 | Claim Review and Approval | Slide 13 | explicit |
| MOD-008 | Claim Settlement and Recovery | Slide 14 | explicit |
| MOD-009 | Warranty Cost and Financial Tracking | Slide 14 | explicit |
| MOD-010 | Warranty Reporting and Operational Visibility | Slide 14 | explicit |
| MOD-011 | Returns Management | Slide 20 | explicit |
| MOD-012 | Exchanges and Replacements | Slide 20 | explicit |
| MOD-013 | Order Cancellation Management | Slide 20 | explicit |
| MOD-014 | Order Exception Handling | Slide 21 | explicit |
| MOD-015 | Return Authorization and Compliance | Slide 21 | explicit |
| MOD-016 | Operational Visibility and Reporting | Slide 21 | explicit |

## Out of scope (from prerequisites)

| ID | Statement | Source locator |
|----|-----------|----------------|
| OOS-001 | Third-party products are not covered by the Heartstream warranty. Claim them with the vendor. | Slide 16 |

## Terminology

| Term | Definition | Source locator |
|------|------------|----------------|
| RMA | Return Material Authorization | Slide 8 |
| FRU | Field Replaceable Unit | Slide 8 |
| ASP | Authorized Service Provider | Slide 8 |
| CIP | Carriage and Insurance Paid | Slide 9 |
| TIBA | Service contract | Slide 16 |

## Constraints and assumptions

| ID | Statement | Source locator |
|----|-----------|----------------|
| CON-001 | In-warranty service parts are free of charge, CIP to the Partner. Out-of-warranty parts use the current price list at the Partner's risk and account. | Slide 9 |
| CON-002 | Defective parts return within 30 calendar days of replacement shipping or the current part price is invoiced. | Slide 9 |
| CON-003 | Consumables cannot be returned. | Slide 9 |

## MSD365 scope hints (from prerequisites only)

| Domain | Application | Business entity | Notes |
|--------|-------------|-----------------|-------|
| CRM | Customer Service | Service to Resolution | Slide 1 names Customer Service. Catalog naming alignment. |
| SCM | Service to Resolution | Returns Management | Slide 20 process name. Catalog naming alignment. |

## Scope gaps for clarification

Clarification is open. These decisions are recorded in `artifacts/intake/.pipeline/2026-11-11-clarification-notes.json`. User stories are not written while they are open.

| Capability | Missing point | Question |
|------------|---------------|----------|
| Veeva transfer | Which replacement and service actions transfer | DQ-US-VEEVA-001 |
| Install base | Which parts are tracked | DQ-US-IBPARTS-001 |
| Early-life failure | Separate process or service replacement | DQ-US-DOA-001 |
| B2C returns | Country or region cost policy | DQ-US-B2C-001 |
| Shared Philips parts | Whether replacement cost is recovered | DQ-US-SHARED-001 |
| Customer feedback form | Warranty indicator | DQ-US-CFMS-001 |
| Partner warranty order | CRM review or trust fulfillment | DQ-US-REVIEW-001 |
| Warranty period | Pre-read hardware term versus transcript battery and pads terms | DQ-US-PERIOD-001 |

## Open DQ

View of `artifacts/intake/2026-11-11-open-dq.json`. The JSON wins if this table disagrees.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-US-REVIEW-001 | transcript_mom_conflict | true | open | Which source governs partner warranty review versus trust fulfillment? |
| DQ-US-PERIOD-001 | transcript_mom_conflict | true | open | Which source governs the AED battery and pads warranty period? |
| DQ-US-VEEVA-001 | uncited_term | true | open | Which warranty replacements transfer to Veeva? |
| DQ-US-IBPARTS-001 | uncited_term | true | open | Which parts receive Day 2 install-base tracking? |
| DQ-US-DOA-001 | uncited_term | true | open | Is early-life failure a separate process or a service replacement? |
| DQ-US-B2C-001 | uncited_term | true | open | What country or region policy governs B2C return cost? |
| DQ-US-SHARED-001 | uncited_term | true | open | Can shared Philips replacement-part costs be recovered? |
| DQ-US-CFMS-001 | uncited_term | true | open | Does the customer feedback form include a warranty indicator? |
| DQ-RECON-001 | missing_exception_evidence | false | open | What should happen when a defective part is not returned within 30 days? |
