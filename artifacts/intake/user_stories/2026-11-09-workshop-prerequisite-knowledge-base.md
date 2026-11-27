# Workshop prerequisite knowledge base

> From `/generate-user-stories-from-transcript`. Prerequisite materials define scope; transcript supplies requirements.

## Metadata

| Field | Value |
|-------|-------|
| Date | 2026-11-09 |
| Prerequisite sources | None supplied. Scope is the pre-read deck. |
| Pre-read | `inputs/CRM-workshop 20/D365_Customer Service_ServiceToResolution-11-03-2026 Deck.pptx` |
| Transcript (paired) | `inputs/CRM-workshop 20/20. Customer Service - 7 - Workshop Meeting Transcript_03.11.2026.docx` |
| Minutes | `inputs/CRM-workshop 20/HeartStream_Service_to_resolution_workshop_11-03-2026_MOM.pdf` |
| Role | CRM Analyst |
| Domain | CRM |
| Rulebook | `docs/intake/workshop-prerequisite-scope-rulebook.yaml` |
| MSD365 catalog | `docs/intake/msd365-business-entity-catalog.json` |

## Business context (summary)

The pre-read is the 3 November 2026 Customer Service workshop deck. Slide 2 lists three feature rows: Product Release Readiness and Launch Governance (WS-CE-24, Annexure 43), Service Contract Lifecycle Management (WS-CE-26, Annexure 447), and Service Catalog, Lines, Types and Policy Management (WS-CE-26, OOB BPM 8). The deck describes the process steps the session intended to decide. It does not state the decisions the workshop later recorded.

## In-scope objectives

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| OBJ-001 | Product launch readiness checkpoints and ownership model. | Slide 4 | explicit |
| OBJ-002 | Service support model, service processes, and SLA expectations for new product launches. | Slide 4 | explicit |
| OBJ-003 | Launch requirement tracking, dependency management, and readiness monitoring approach. | Slide 4 | explicit |
| OBJ-004 | Service Contract structure and lifecycle model. | Slide 10 | explicit |
| OBJ-005 | Relationship between Contracts, Customer Assets, Entitlements, and Service Work Orders. | Slide 10 | explicit |
| OBJ-006 | Service catalog structure and ownership. | Slide 16 | explicit |
| OBJ-007 | Relationship between service offerings and service contracts. | Slide 16 | explicit |

## In-scope modules / processes

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| MOD-001 | Define Launch Readiness Requirements. | Slide 6 | explicit |
| MOD-002 | Configure Customer Service capabilities for service processes, support models, SLA expectations, and case handling on new product launches. | Slide 6 | explicit |
| MOD-003 | Capture launch requirements, ownership, dependencies, and readiness checkpoints. | Slide 6 | explicit |
| MOD-004 | Track readiness activities required before launch approval. | Slide 6 | explicit |
| MOD-005 | Manage launch documentation and governance artefacts. | Slide 6 | explicit |
| MOD-006 | Set up SharePoint to store product release requirements, launch documents, AGL assets, and governance artefacts. | Slide 6 | explicit |
| MOD-007 | Review and approve launch readiness before product release. | Slide 6 | explicit |
| MOD-008 | Route approvals across Product, Operations, Procurement, Marketing, and Regulatory stakeholders. | Slide 6 | explicit |
| MOD-009 | Monitor launch readiness and progress through dashboards and reporting. | Slide 7 | explicit |
| MOD-010 | Service contracts capture coverage, duration, and service commitments. | Slide 12 | explicit |
| MOD-011 | Contracted service delivery is planned, executed, and tracked against the contract. | Slide 12 | explicit |
| MOD-012 | Service contracts are linked to the assets, products, and coverage they support. | Slide 12 | explicit |
| MOD-013 | Contract utilization is measurable. | Slide 13 | explicit |
| MOD-014 | Contract expiry and renewal timelines are monitored. | Slide 13 | explicit |
| MOD-015 | Active, expiring, and renewed contracts are visible. | Slide 13 | explicit |
| MOD-016 | The service catalog defines the services available to customers. | Slide 18 | explicit |
| MOD-017 | Services are categorized into lines and types. | Slide 18 | explicit |
| MOD-018 | Each service offering states scope, coverage, and delivery expectations. | Slide 18 | explicit |
| MOD-019 | Services support scheduling and planning. | Slide 19 | explicit |
| MOD-020 | Service policies define how services are provisioned, governed, and delivered. | Slide 19 | explicit |

## Out of scope (from prerequisites)

The pre-read does not name an exclusion.

| ID | Statement | Source locator |
|----|-----------|----------------|
| | | |

## Terminology

| Term | Definition | Source locator |
|------|------------|----------------|
| Launch readiness | Product launch requirements, service readiness expectations, ownership, and dependencies captured to support a product release. | Slide 6 |
| Service contract | The record of services, coverage, commitments, and commercial terms agreed with customers. | Slide 12 |
| Service catalog | The structured list of services available to customers. | Slide 18 |

## Constraints and assumptions

| ID | Statement | Source locator |
|----|-----------|----------------|
| | | |

## MSD365 scope hints (from prerequisites only)

| Domain | Application | Business entity | Notes |
|--------|-------------|-----------------|-------|
| CRM | Customer Service | Service to Resolution | Slide 1 titles the session Customer Service. Catalog entry `CRM` / `Customer Service` / `Service to Resolution`. |

## Scope gaps for clarification

The pre-read asks checkpoint, SLA, approval, contract, and catalog questions. Those are agenda prompts. Settled and unsettled points are compared with the transcript and the minutes in Clarification. This table does not choose them.

| Capability | Missing point | Question |
|------------|---------------|----------|
| | | |

## Open DQ

View of `artifacts/intake/2026-11-09-open-dq.json`. The JSON wins if this table disagrees.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-US-INTAKE-001 | intake_safety | true | waived | Dated waiver in docs/harness/decisions.md |
| DQ-US-ARENA-001 | uncited_term | true | waived | waive |
| DQ-US-BLS-001 | uncited_term | true | waived | waive |
| DQ-US-CONTENT-001 | uncited_term | true | waived | waive |
| DQ-US-LMS-001 | uncited_term | true | waived | waive |
| DQ-US-RESTRICT-001 | uncited_term | true | waived | waive |
