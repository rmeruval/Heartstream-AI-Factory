# Workshop prerequisite knowledge base

> From `/generate-user-stories-from-transcript`. Prerequisite materials define scope; transcript supplies requirements.

## Metadata

| Field | Value |
|-------|-------|
| Date | 2026-11-06 |
| Prerequisite sources | No separate prerequisite file. Scope is the pre-read deck. |
| Pre-read | `inputs/CRM-workshop 20/D365_Customer Service_ServiceToResolution-11-03-2026 Deck.pptx` |
| Transcript (paired) | `inputs/CRM-workshop 20/20. Customer Service - 7 - Workshop Meeting Transcript_03.11.2026.docx` |
| Minutes | `inputs/CRM-workshop 20/HeartStream_Service_to_resolution_workshop_11-03-2026_MOM.pdf` |
| Rulebook | `docs/intake/workshop-prerequisite-scope-rulebook.yaml` |
| MSD365 catalog | `docs/intake/msd365-business-entity-catalog.json` |
| Operator viewpoint | Role: CRM Analyst. Domain: CRM. |

## Business context (summary)

The 3 November 2026 Customer Service pre-read covers three slide 2 topics: Product Release Readiness and Launch Governance (WS-CE-24, annexure 43), Service Contract Lifecycle Management (WS-CE-26, annexure 447), and Service Catalog, Lines, Types and Policy Management (WS-CE-26, annexure OOB BPM 8). The slides list the process steps and the decisions the session intends to close. They do not record those decisions as made.

## In-scope objectives

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| OBJ-001 | Product launch readiness checkpoints and ownership model. | slide 4 | explicit |
| OBJ-002 | Service support model, service processes, and SLA expectations for new product launches. | slide 4 | explicit |
| OBJ-003 | Launch requirement tracking, dependency management, and readiness monitoring approach. | slide 4 | explicit |
| OBJ-004 | Review, approval, and sign-off workflow requirements for launch readiness. | slide 4 | explicit |
| OBJ-005 | Dashboard, reporting, and launch governance visibility requirements. | slide 4 | explicit |
| OBJ-006 | Service contract structure and lifecycle model. | slide 10 | explicit |
| OBJ-007 | Contract coverage, service commitments, and service level requirements. | slide 10 | explicit |
| OBJ-008 | Relationship between contracts, customer assets, entitlements, and service work orders. | slide 10 | explicit |
| OBJ-009 | Service catalog structure and ownership, including service lines, types, and categories. | slide 16 | explicit |
| OBJ-010 | Relationship between service offerings and service contracts, including eligibility and delivery policies. | slide 16 | explicit |

## In-scope modules / processes

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| MOD-001 | Define launch readiness requirements. | slide 6 | explicit |
| MOD-002 | Manage launch documentation and governance. | slide 6 | explicit |
| MOD-003 | Review and approve launch readiness. | slide 6 | explicit |
| MOD-004 | Monitor launch readiness and progress. | slide 7 | explicit |
| MOD-005 | Service contract management. | slide 12 | explicit |
| MOD-006 | Contracted service delivery. | slide 12 | explicit |
| MOD-007 | Asset and entitlement alignment. | slide 12 | explicit |
| MOD-008 | Contract utilization and performance. | slide 13 | explicit |
| MOD-009 | Renewal and growth. | slide 13 | explicit |
| MOD-010 | Contract reporting and visibility. | slide 13 | explicit |
| MOD-011 | Service catalog management. | slide 18 | explicit |
| MOD-012 | Service lines and service types. | slide 18 | explicit |
| MOD-013 | Service definition and coverage. | slide 18 | explicit |
| MOD-014 | Service scheduling and planning. | slide 19 | explicit |
| MOD-015 | Service policies and governance. | slide 19 | explicit |

## Out of scope (from prerequisites)

The pre-read does not list an explicit exclusion.

## Terminology

| Term | Definition | Source locator |
|------|------------|----------------|
| Launch readiness | Product launch requirements, service readiness expectations, ownership, dependencies, and checkpoints captured before product release. | slide 6 |
| Service contract | Services, coverage, commitments, and commercial terms agreed with customers. | slide 12 |
| Service catalog | Structured list of services available to customers. | slide 18 |

## Constraints and assumptions

| ID | Statement | Source locator |
|----|-----------|----------------|
| CON-001 | The pre-read lists decisions the session intends to close. It does not record those decisions as made. | slides 4, 10, 16 |
| CON-002 | The pre-read proposes SharePoint as the store for launch documents and governance artefacts. | slide 6 |

## MSD365 scope hints (from prerequisites only)

| Domain | Application | Business entity | Notes |
|--------|-------------|-----------------|-------|
| CRM | Customer Service | Service to Resolution | Slide 1 is Customer Service. The deck file name is Service to Resolution. |

## Scope gaps for clarification

These points are open in the transcript and minutes. They are not pre-read decisions.

| Capability | Missing point | Question |
|------------|---------------|----------|
| Product master handoff | How a ready product is communicated into PTC Arena | The handoff of a ready product into PTC Arena is not settled. |
| Whole-unit replacement | Install-base handling for BLS products | How whole-unit replacement products are recorded on the install base is not settled. |
| Service content | Replacement for InCenter | The system that replaces InCenter for service manuals, FCOs, bulletins, and software is not settled. |
| Internal training | Internal LMS confirmation | The internal training system that replaces InCenter for HeartStream staff is not settled. |
| Contract enforcement | Country restriction on a service request | A country restriction on service requests was asked and not stated as a rule. |

## Open DQ

View of `artifacts/intake/2026-11-06-open-dq.json`. The JSON wins if this table disagrees.

| ID | Condition | Blocking | Status | Question or answer |
|----|-----------|----------|--------|--------------------|
| DQ-US-ARENA-001 | uncited_term | true | open | What decision is required for handoff of a ready product into PTC Arena? |
| DQ-US-BLS-001 | uncited_term | true | open | What decision is required for how whole-unit replacement products are recorded on the install base? |
| DQ-US-CONTENT-001 | uncited_term | true | open | What decision is required for system that replaces InCenter for service manuals, FCOs, bulletins, and software? |
| DQ-US-LMS-001 | uncited_term | true | open | What decision is required for internal training system that replaces InCenter for HeartStream staff? |
| DQ-US-RESTRICT-001 | uncited_term | true | open | What business rule governs the country restriction on service requests? |
