# Transcript story extraction — 2026-11-09

Command: `/generate-user-stories-from-transcript`

Role: CRM Analyst. Domain: CRM. Session: Customer Service, Service to Resolution, 3 November 2026.

Sources: `artifacts/intake/.pipeline/2026-11-09-transcript.txt`, `artifacts/intake/.pipeline/2026-11-09-mom.txt`, slide 2 catalog `artifacts/intake/.pipeline/2026-11-09-feature-bpm.json`.

## Waived and omitted

Operator message `waive` closed DQ-US-ARENA-001, DQ-US-BLS-001, DQ-US-CONTENT-001, DQ-US-LMS-001, and DQ-US-RESTRICT-001. Those five facts are not stated in any user story:

- How product readiness is communicated to PTC Arena.
- How whole-unit replacement BLS products are recorded on the install base.
- The system that replaces InCenter.
- The internal learning system.
- Whether CRM blocks a service request outside the partner authorized country.

The source system for service-type items, licenses, keys, and software was deferred in the transcript and is not a story.

OOB BPM 8 (Service Catalog, Lines, Types and Policy Management) is excluded. The facilitator said this session would not deep-dive that topic (transcript line 319).

## Stories

Eight user stories. Six use coverage key `WS-CE-24`. Two use coverage key `447`. Two Issue rows record the InCenter replacement and the BLS install-base decision as open issues from the minutes. They do not choose the missing system or the install-base rule.
