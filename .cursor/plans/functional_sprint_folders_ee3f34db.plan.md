---
name: Functional sprint folders
overview: Place the data (19) user-story folders into functional sprints using the temporary split, and leave process testing uncreated until every story in the feature has finished its functional sprint.
todos:
  - id: move-sprint-2
    content: Move data (19) story folders 116920 and 116937 to Sprints/Sprint_2/data (19)/, leaving case files in place
    status: pending
  - id: leave-process
    content: Do not create a Process sprint for data (19); functional testing for the feature is still split
    status: pending
isProject: true
---

# Functional sprint folders

`data (19)` is one feature. Its five user stories currently sit together under [Sprints/Sprint_1/data (19)](Sprints/Sprint_1/data%20(19)). This split is only a stand-in until a sprint plan is supplied. It does not change how `/generate-test-cases-from-user-stories`, `/create-test-data`, or `/execute-test-steps-playwright` choose a sprint. Those commands still write to the configured current sprint, `Sprint_1`.

## Placement now

`Sprints/` holds functional test cases only. Case files stay as they are (`test-case-details.md`, `manual-checks.md`, `test-data.md`, and `evidence/` where it already exists). Only the story folder moves.

- Sprint 1, stay in `Sprints/Sprint_1/data (19)/`: `116767`, `116917`, `116918`
- Sprint 2, move to `Sprints/Sprint_2/data (19)/`: `116920`, `116937`

The feature workbook [2026-12-08_TestCases_data (19).xlsx](Sprints/Sprint_1/data%20(19)/2026-12-08_TestCases_data%20(19).xlsx) stays in Sprint 1. It is the functional catalog for the whole feature. `US_83027` is not part of this split and stays in Sprint 1.

No case file in `data (19)` links to `prerequisite-test-data.md`, so the move does not rewrite links.

## Process testing

Process testing is a separate sprint tree, `Process/Sprint_<n>/<feature>/`. It is not created for `data (19)`.

A feature moves there only after every one of its user stories has finished functional testing in its sprint. This feature is split across Sprint 1 and Sprint 2, so its process testing cannot start. A feature that has not finished sprint-level functional testing is not process-tested.

```mermaid
flowchart TD
  feature["data (19)"] --> s1["Sprint 1 functional: 116767, 116917, 116918"]
  feature --> s2["Sprint 2 functional: 116920, 116937"]
  s1 --> wait["Feature functional testing incomplete"]
  s2 --> wait
  wait --> process["Process sprint, only after both functional sprints are done"]
```
