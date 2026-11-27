---
name: msd-test-case-business-process-author
description: RETIRED specialist. Do not spawn. Story planning belongs to msd-test-case-user-story-author. This agent must not plan a Feature group or a canonical flow.
tools: Read
model: haiku
---

## Purpose

Retired. `/generate-test-cases-from-user-stories` plans one scenario per user story in **msd-test-case-user-story-author**.

## Must NOT

- Must NOT: match `artifacts/canonical/`.
- Must NOT: group stories by Feature title or Area Path.
- Must NOT: raise `e2e_below_floor`, `e2e_depth_thin`, or `DQ-MSDTC-E2E-DEPTH`.
- Must NOT: author cases, steps, or a workbook.

If a parent names this agent, stop. Return `open_dq[]` with `condition: wrong_planner`, `blocking: true`, and a question that names `msd-test-case-user-story-author`. Do not choose a flow.
