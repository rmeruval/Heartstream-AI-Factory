# Workshop prerequisite knowledge base

> From `/generate-user-stories-from-transcript`. Prerequisite materials define scope; transcript supplies requirements.

## Metadata

| Field | Value |
|-------|-------|
| Date | 2026-11-02 |
| Prerequisite sources | No separate prerequisite file. Scope is the pre-read. |
| Pre-read | `inputs/fixed_assets/D365_FO_PMW_Asset Transaction Management.pdf` |
| Transcript (paired) | `inputs/fixed_assets/call-transcript--D365 Finance - Fixed Assets (acquire to dispose) UST Led Workshop.txt` |
| Rulebook | `docs/intake/workshop-prerequisite-scope-rulebook.yaml` |
| MSD365 catalog | `docs/intake/msd365-business-entity-catalog.json` |

## Business context (summary)

The pre-read is the October 2026 D365 F&O process modelling workshop for Finance, topic Asset Transaction Management, also called Fixed Assets. Page 7 names Annexure I Ref 171, value stream Acquire to Retire, module Fixed Assets. It describes the standard out-of-the-box process and lists decisions the session intends to close. It does not record those decisions as made.

## In-scope objectives

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| OBJ-001 | Agreed asset group, book, depreciation and posting-profile setup. | page 6, Expected Outcome | explicit |
| OBJ-002 | Defined acquisition, disposal and inter-entity transfer approach. | page 6, Expected Outcome | explicit |

## In-scope modules / processes

| ID | Statement | Source locator | Confidence |
|----|-----------|----------------|------------|
| MOD-001 | Fixed asset transaction options — create transactions from AP, AR, Procurement and GL | page 4, Pre-read | explicit |
| MOD-002 | Acquisition via purchase order / journals; disposal-sale via free text invoice | page 4, Pre-read | explicit |
| MOD-003 | Depreciation profiles, books, derived books and fixed asset posting profiles | page 4, Pre-read | explicit |
| MOD-004 | Fixed asset groups, capitalization threshold and value models | page 4, Pre-read | explicit |
| MOD-005 | Transaction types: acquisition, depreciation, write-up/down, disposal-sale, disposal-scrap | page 4, Pre-read | explicit |
| MOD-006 | Fixed asset master, groups and books | page 9, Process details | explicit |
| MOD-007 | Acquisition and capitalization | page 9, Process details | explicit |
| MOD-008 | Depreciation, adjustment and disposal | page 9, Process details | explicit |

## Out of scope (from prerequisites)

The pre-read does not list an exclusion.

## Terminology

| Term | Definition | Source locator |
|------|------------|----------------|
| Fixed Asset | An item of value owned by an organization, such as buildings, vehicles, land or equipment, that is tracked, depreciated and reported over its useful life. | page 5 |
| Acquisition Transaction | A fixed asset transaction that records the addition of a new or existing asset, either directly in Fixed assets or through integrated AP, procurement or general journal processes. | page 5 |
| Disposal Transaction | A fixed asset transaction used when an asset is sold, scrapped or otherwise removed from service, with the accounting effect posted through the configured book and posting profile. | page 5 |

## Constraints and assumptions

| ID | Statement | Source locator |
|----|-----------|----------------|
| CON-001 | The pre-read lists decisions the session intends to close and does not record them as made. | page 4, Come ready to decide |

## MSD365 scope hints (from prerequisites only)

| Domain | Application | Business entity | Notes |
|--------|-------------|-----------------|-------|
| Finance | Acquire to Retire | Fixed Assets | page 7 |

## Scope gaps for clarification

The pre-read leaves the session decisions open. Minutes and the transcript are compared in Clarification. This table does not author user stories.

| Capability | Missing point | Question |
|------------|---------------|----------|
| | | |

## Open DQ

`DQ-US-INTAKE-001` is waived for this run. The register is `artifacts/intake/2026-11-02-open-dq.json`.
