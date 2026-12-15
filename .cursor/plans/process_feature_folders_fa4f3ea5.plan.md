---
name: Process feature folders
overview: Drop the sprint level from process cases. Each feature’s cases sit directly under Process, beside the shared prerequisite.
todos:
  - id: move-folders
    content: Move both process features up to Process/<feature>/<case> and remove the empty Sprint folders
    status: pending
  - id: update-rule
    content: Update both process-flow skills and the two canonical path notes to the new layout
    status: pending
isProject: true
---

# Process feature folders

Process cases move from `Process/Sprint_<n>/<feature>/<case>` to `Process/<feature>/<case>`. Functional cases stay in `Sprints/Sprint_1` and `Sprints/Sprint_2`.

A feature still gets process cases only after every one of its user stories has functional cases. The folder no longer records which functional sprint that was.

## Move the folders that exist

- [Process/Sprint_1/US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2](Process/Sprint_1/US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2) becomes [Process/US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2](Process/US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2)
- [Process/Sprint_2/data (19)](Process/Sprint_2/data%20(19)) becomes [Process/data (19)](Process/data%20(19))

Case folders stay as they are (`PTC-direct-customer-contacts-00n`, `PTC-data-19-00n`). `prerequisite-test-data.md` stays once in the feature folder. Case files still point at `../prerequisite-test-data.md`, so those links do not change. After the move, remove the empty `Process/Sprint_1` and `Process/Sprint_2` directories.

```mermaid
flowchart TD
  func["Functional cases complete for one feature"] --> gate{"Every story has functional cases"}
  gate -->|yes| proc["Process/feature/PTC case"]
  gate -->|still split| skip["No process folder"]
```

## Update the written rule

In both [.cursor/skills/process-flow-cases/SKILL.md](.cursor/skills/process-flow-cases/SKILL.md) and [.claude/skills/process-flow-cases/SKILL.md](.claude/skills/process-flow-cases/SKILL.md), replace `Process/Sprint_<n>/<feature>/` with `Process/<feature>/`. Point the two existing features at the new paths.

Update the path sentences in [artifacts/canonical/process-flows/oob-bpm-5-contact-account-management.md](artifacts/canonical/process-flows/oob-bpm-5-contact-account-management.md) and [artifacts/canonical/process-flows/oob-bpm-14-opportunity-to-close-orchestration-v01.md](artifacts/canonical/process-flows/oob-bpm-14-opportunity-to-close-orchestration-v01.md).

Leave the older plan files unchanged. They record the sprint-level layout that this change replaces.
