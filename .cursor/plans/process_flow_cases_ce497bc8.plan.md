---
name: Process flow cases
overview: Process test cases are combined from a feature’s functional cases when those cases have been generated, using the Process Flow Images as the cited flow. This POC stores that knowledge and the folder rule. It does not write process cases until a sprint plan gives the dates.
todos:
  - id: image-catalog
    content: Catalog Process Flow Images for Sales, Customer Service, and Customer Insights, skipping Draw.io and Do Not Use files
    status: pending
  - id: process-skill
    content: Add the process-flow skill in .cursor and .claude, and cited canonical flow files from those images
    status: pending
  - id: hold-cases
    content: Do not write Process sprint case folders until the sprint plan supplies dates and a feature’s functional cases are all generated
    status: pending
isProject: true
---

# Process flow cases

The previous rule waited for functional execution before a feature could move to process testing. That changes. A process case is created when the feature’s functional cases have been generated, even if those cases have not been executed. A feature whose user stories are still split across functional sprints does not get a process case yet.

`data (19)` stays as it is. Stories `116767`, `116917`, and `116918` are in functional Sprint 1. Stories `116920` and `116937` are in functional Sprint 2. No `Process/` tree is created for that feature. The sprint plan, which is not here yet, will name the dates.

## When a process sprint is written

`Process/Sprint_<n>/<feature>/` is written in the functional sprint where the feature’s last user story receives its functional cases.

- Sprint 1 process: only a feature whose user stories are all generated in functional Sprint 1.
- Sprint 2 process: a feature that finishes in functional Sprint 2, including one that started in Sprint 1 and finishes there, and a feature whose stories are all generated in Sprint 2.
- A feature that is still split is skipped.

```mermaid
flowchart TD
  images["Process Flow Images"] --> kb["Cited process-flow canonical"]
  func["Functional cases for one feature"] --> gate{"Every story in that feature has functional cases"}
  kb --> gate
  gate -->|yes| proc["Process/Sprint_n/feature/case"]
  gate -->|still split| skip["No process folder"]
```

## Image source

Read only the image folders. Do not read the Draw.io folders.

- [UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales](UpdatedProcesFlowDiagrams/Sales/Process%20Flow%20Images_Sales)
- [UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS](UpdatedProcesFlowDiagrams/Customer%20Service/Process%20Flow%20Images_CS)
- [UpdatedProcesFlowDiagrams/Customer Insights/Process Flow Images_CI](UpdatedProcesFlowDiagrams/Customer%20Insights/Process%20Flow%20Images_CI)

Each image is one feature flow. Skip a file whose name says Do Not Use. The image file is the citation. A step, branch, or outcome that is not on that image and not on a functional case for that feature is not written.

## Knowledge base

Add a skill, in both `.cursor/skills/process-flow-cases/SKILL.md` and `.claude/skills/process-flow-cases/SKILL.md`, and cited flow files under `artifacts/canonical/process-flows/`, in the same shape as [artifacts/canonical/flows/flow-01-b2b-direct-sales.md](artifacts/canonical/flows/flow-01-b2b-direct-sales.md): id, title, origin path, and the lanes and activities read from the image.

This does not change functional generation. `/generate-test-cases-from-user-stories` still plans one story at a time and does not walk a canonical flow.

## Process case folder

No user-story folder. The feature folder holds the shared prerequisite once. Each process case folder holds the same files as a functional case.

- `Process/Sprint_<n>/<feature>/prerequisite-test-data.md`
- `Process/Sprint_<n>/<feature>/<Process Case ID>/test-case-details.md`
- `manual-checks.md`
- `test-data.md`
- `execution-result.md`, `evidence.docx`, and `evidence/` only after that process case is executed

One feature produces three kinds of process case, and only where the image or the functional cases already state that branch: Core, Edge, and Conditional. The case id is `PTC-<feature-key>-<nnn>`, not a user-story id.

## This POC stops before the cases

The skill and the cited flow files are the POC. Process case folders, dates, and the sprint each feature belongs to wait for the sprint plan. Until that plan arrives, do not write `Process/Sprint_1` or `Process/Sprint_2`.
