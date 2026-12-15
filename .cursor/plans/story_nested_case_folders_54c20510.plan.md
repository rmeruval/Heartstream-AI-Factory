---
name: Story nested case folders
overview: Nest each test-case folder under its user story id for all three test commands, move the case folders already on disk into that layout, and leave feature-level workbooks and the shared prerequisite file in the feature folder.
todos:
  - id: helper
    content: Add a shared story-folder resolver and use it in sprint_output.py and write_test_data_md.py
    status: pending
  - id: migrate
    content: Move existing Sprint case folders under their user story id and fix the prerequisite link
    status: pending
  - id: contracts
    content: Update command, agent, skill, template, config, and rule paths in .cursor and .claude
    status: pending
  - id: tests
    content: Update sprint and test-data tests for the nested path, the move, and a mismatched story id
    status: pending
isProject: true
---

# Nest test cases under the user story

New layout for every case folder the three commands write:

`Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/`

Example: `Sprints/Sprint_1/US_83027_.../83027/TC-83027-001/test-data.md`

`<user-story-id>` is the id already on the case (`user_story_id`, the same key inside `TC-83027-001`). It is not a title and not invented.

These stay in the feature folder, because they are not a test-case folder:

- `prerequisite-test-data.md` (one shared file for the feature)
- `<date>_TestCases_<FeatureName>.xlsx`
- `<date>-playwright-execution-results.xlsx`

A case file that points at the shared prerequisite changes its link from `../prerequisite-test-data.md` to `../../prerequisite-test-data.md`.

Folders already on disk move to this layout in the same change. New runs write the nested path. A case folder whose story id cannot be read from `TC-<story>-<nnn>` stays put and is reported. Workbooks, `prerequisite-test-data.md`, and Excel lock files (`~$*`) are not moved.

```mermaid
flowchart TD
  feature[Feature folder]
  workbook[Test Cases workbook]
  prereq[prerequisite-test-data.md]
  results[playwright results workbook]
  story[User story id]
  case[Test Case ID]
  details["test-data.md, manual-checks.md, execution-result.md, evidence.docx"]
  feature --> workbook
  feature --> prereq
  feature --> results
  feature --> story
  story --> case
  case --> details
```

## Story id used for the folder

One helper, used by both writers. Resolve in this order:

- `user_story_id` on the case when it is present
- otherwise the story segment of `TC-<story>-<nnn>`
- if both are present and they differ, stop
- if neither resolves, stop and do not write that case under the feature root

`/execute-test-steps-playwright` reads `User Story:` from the case Description on the public sheet (already written as `User Story: 83027 — ...`) and checks it against the Test Case ID. The evidence manifest only carries the Test Case ID, so `evidence.docx` uses the same id segment and lands in that story folder.

## Writers

- [scripts/sprint_output.py](scripts/sprint_output.py) `pack_cases` (`/generate-test-cases-from-user-stories`) writes `test-data.md` and `manual-checks.md` at `<feature>/<story>/<Test Case ID>/`.
- Same file: `write_execution_results` and `write_evidence` (`/execute-test-steps-playwright`) write `execution-result.md` and `evidence.docx` in that same folder.
- [scripts/write_test_data_md.py](scripts/write_test_data_md.py) (`/create-test-data`) writes each case `test-data.md` under the story folder and keeps `prerequisite-test-data.md` in the feature folder. `validate_written` checks the nested path. The case reference line uses `../../prerequisite-test-data.md`.

## Folders already created

Move each `Sprints/Sprint_*/<feature>/TC-<story>-<nnn>/` directory to `Sprints/Sprint_*/<feature>/<story>/TC-<story>-<nnn>/`. The whole folder moves, including `test-data.md`, `manual-checks.md`, `execution-result.md`, and `evidence.docx` when those files are present.

On disk today:

- [Sprints/Sprint_1/US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2](Sprints/Sprint_1/US_83027_Test_Cases_ADO_Step_Format_Revised_v2_2): `TC-83027-001` through `TC-83027-022` move under `83027/`. `prerequisite-test-data.md` stays in the feature folder. Case files that say `../prerequisite-test-data.md` are rewritten to `../../prerequisite-test-data.md`.
- [Sprints/Sprint_1/data (19)](Sprints/Sprint_1/data%20(19)): cases for `116767`, `116917`, `116918`, `116920`, and `116937` each move under that story id. `2026-12-08_TestCases_data (19).xlsx` stays in the feature folder.

The move is a `nest-existing` command on [scripts/sprint_output.py](scripts/sprint_output.py), so it can be tested. It refuses to overwrite a destination that already exists. After the move, no `TC-*` directory remains directly under a feature folder.

## Contracts the commands read

Update the path in both `.cursor` and `.claude` copies so the output-path gate checks the nested file:

- the three command files
- [test-agent](.cursor/agents/test-agent.md), [orchestrator-agent](.cursor/agents/orchestrator-agent.md), and the test-data writer specs
- [create-test-data skill](.cursor/skills/create-test-data/SKILL.md), the Playwright steps skill, and [test-data-md-template.md](.cursor/templates/test-data-md-template.md)
- `case_file` in [.cursor/config.yaml](.cursor/config.yaml) and [.claude/config.yaml](.claude/config.yaml)
- the short path sentences in rule 07, intake governance, factory governance, and `PIPELINE.md`

The case reader returns the User Story id from Description. The classifier copies `user_story_id` onto each case in the JSON. The writer still derives the folder when that field is absent and the Test Case ID already contains it.

## Tests

- [scripts/test_sprint_output.py](scripts/test_sprint_output.py): `TC-116767-001` is written at `116767/TC-116767-001`. Evidence for `TC-1-001` is under `1/TC-1-001`.
- [scripts/test_write_test_data_md.py](scripts/test_write_test_data_md.py): case files are under the story id, the prerequisite file stays in the feature folder, and the reference line is `../../prerequisite-test-data.md`.
- A case whose story id and `TC-` prefix disagree is rejected.
- `nest-existing` moves a sample `TC-83027-001` folder under `83027/`, rewrites the prerequisite link, and leaves `prerequisite-test-data.md` and a workbook in the feature folder.
