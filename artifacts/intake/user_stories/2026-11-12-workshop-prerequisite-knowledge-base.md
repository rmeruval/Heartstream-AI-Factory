# Workshop prerequisite knowledge base

## Metadata

| Field | Value |
|-------|-------|
| Date | 2026-11-12 |
| Prerequisite sources | No separate prerequisite file. Pre-read: `inputs/CRM-workshop 20/D365_Customer Service_ServiceToResolution-11-03-2026 Deck.pptx` |
| Normalized pre-read | `artifacts/intake/.pipeline/2026-11-12-preread.txt` |
| Role | CRM Analyst |
| Domain | CRM |
| Rulebook | `docs/intake/workshop-prerequisite-scope-rulebook.yaml` |
| MSD365 catalog | `docs/intake/msd365-business-entity-catalog.json` |

## Business context (summary)

Slide 2 lists three Customer Service topics: Product Release Readiness & Launch Governance (WS-CE-24, annexure 43), Service Contract Lifecycle Management (WS-CE-26, annexure 447), and Service Catalog, Lines, Types & Policy Management (WS-CE-26, OOB BPM 8). The pre-read describes launch readiness, service contracts, and the service catalog as the session scope.

## In-scope objectives

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| OBJ-001 | Product launch readiness checkpoints and ownership model. | Slide 4, Decisions we intend to close | explicit |
| OBJ-002 | Service support model, service processes, and SLA expectations for new product launches. | Slide 4, Decisions we intend to close | explicit |
| OBJ-003 | Launch requirement tracking, dependency management, and readiness monitoring approach. | Slide 4, Decisions we intend to close | explicit |
| OBJ-004 | Service Contract structure and lifecycle model. | Slide 10, Decisions we intend to close | explicit |
| OBJ-005 | Relationship between Contracts, Customer Assets, Entitlements, and Service Work Orders. | Slide 10, Decisions we intend to close | explicit |
| OBJ-006 | Service catalog structure and ownership. | Slide 16, Decisions we intend to close | explicit |
| OBJ-007 | Relationship between service offerings and service contracts. | Slide 16, Decisions we intend to close | explicit |

## In-scope modules / processes

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| MOD-001 | Define Launch Readiness Requirements. Product launch requirements, service readiness expectations, ownership, and dependencies are captured and managed to support successful product releases. | Slide 6 | explicit |
| MOD-002 | Configure Customer Service capabilities to define service processes, support models, SLA expectations, and case handling approaches for new product launches. | Slide 6 | explicit |
| MOD-003 | Capture launch requirements, ownership assignments, dependencies, and readiness checkpoints. | Slide 6 | explicit |
| MOD-004 | Track readiness activities required before launch approval. | Slide 6 | explicit |
| MOD-005 | Manage Launch Documentation and Governance. | Slide 6 | explicit |
| MOD-006 | Set up SharePoint to store product release requirements, launch documents, AGL assets, and governance artefacts. | Slide 6 | explicit |
| MOD-007 | Review and Approve Launch Readiness. | Slide 6 | explicit |
| MOD-008 | Route approvals across Product, Operations, Procurement, Marketing, and Regulatory stakeholders. | Slide 6 | explicit |
| MOD-009 | Monitor Launch Readiness and Progress. | Slide 7 | explicit |
| MOD-010 | Service Contract Management. Service contracts should capture coverage, duration, and service commitments. | Slide 12 | explicit |
| MOD-011 | Contracted Service Delivery. | Slide 12 | explicit |
| MOD-012 | Asset and Entitlement Alignment. | Slide 12 | explicit |
| MOD-013 | Contract Utilization and Performance. | Slide 13 | explicit |
| MOD-014 | Renewal and Growth Opportunities. | Slide 13 | explicit |
| MOD-015 | Contract Reporting and Visibility. | Slide 13 | explicit |
| MOD-016 | Service Catalog Management. | Slide 18 | explicit |
| MOD-017 | Service Lines and Service Types. | Slide 18 | explicit |
| MOD-018 | Service Definition and Coverage. | Slide 18 | explicit |
| MOD-019 | Service Scheduling and Planning. | Slide 19 | explicit |
| MOD-020 | Service Policies and Governance. | Slide 19 | explicit |

Full statements are in `2026-11-12-workshop-prerequisite-knowledge-base.json`.

## Out of scope (from prerequisites)

The pre-read does not list an exclusion.

## Terminology

| Term | Definition | Source locator |
|------|------------|----------------|
| Launch readiness | Product launch requirements, service readiness expectations, ownership, and dependencies captured to support a product release. | Slide 6 |
| Service contract | The record of services, coverage, commitments, and commercial terms agreed with customers. | Slide 12 |
| Service catalog | The structured list of services available to customers, used as the foundation for service planning and delivery. | Slide 18 |

## Constraints and assumptions

None stated as a constraint in the pre-read beyond the process steps above.

## MSD365 scope hints (from prerequisites only)

| Domain | Application | Business entity | Notes |
|--------|-------------|-----------------|-------|
| CRM | Customer Service | Service to Resolution | Catalog row for Customer Service. Slide 1 names Customer Service. |

## Scope gaps for clarification

The pre-read lists decisions it intends to close and does not settle those decisions. `scripts/business_reconciliation.py` compares the pre-read with the transcript and the minutes before any user story is written.

## Open DQ

See `artifacts/intake/user_stories/2026-11-12-open-dq.json`. The JSON wins if this table disagrees.
