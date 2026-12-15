---
name: Feature name from sheet
overview: On /generate-test-cases-from-user-stories, the sprint feature folder will use the Feature title inside the user-story workbook. The file name stays the working-folder stem. A workbook with no Feature title stops for the operator, and the worksheet name is the name they can confirm.
todos:
  - id: resolve-feature-title
    content: Read the Feature title inside the user-story workbook in sprint_output.resolve, and keep the file stem as the working directory
    status: pending
  - id: command-contract
    content: Update the Feature folder bullet in both generate-test-cases command files
    status: pending
  - id: tests
    content: Cover one Feature title, several titles, and no title in test_sprint_output.py
    status: pending
isProject: true
---

# Feature folder from the workbook Feature row

The public sprint folder is chosen in [`scripts/sprint_output.py`](scripts/sprint_output.py) `resolve_feature`. When the input is a user-story workbook, that function sets both `feature` and the working stem from the file name (`Lead_Scoring.csv` becomes `Sprints/Sprint_1/Lead_Scoring`). The Feature title is already read later by `extract-stories` as `nearest_feature_title`, from a `Work Item Type` of `Feature` and the title columns in [`docs/intake/msd-test-case-rulebook.yaml`](docs/intake/msd-test-case-rulebook.yaml): Title 2, then Title, Title 1, Title 3.

## Resolution order

For a supplied user-story workbook, `resolve` reads those Feature rows before any write:

- One distinct Feature title: `feature` is that title, passed through `sanitize_feature_name`. `67 - Lead Scoring & Qualification` stays readable. Characters illegal in a path are replaced.
- More than one distinct Feature title: exit 2, blocking. The question lists the titles. The run does not pick one.
- No Feature title: exit 2, blocking. The question names the worksheet tab for an xlsx, or the file stem for a csv, and asks the operator to confirm that name or give another. Silence is not a confirmation. Resume with `--feature-name` only after that answer.

`working_dir` stays `artifacts/intake/test_cases/<file stem>/`. Existing Lead Scoring folders are left where they are. A test-case workbook that already sits under `Sprints/Sprint_<n>/<feature>/` still keeps that folder. An explicit `--feature-name` or `--feature-id` with no workbook still names the folder, as it does now. The no-input question stays `What is the Feature ID?`.

## Contract

Update the Feature folder bullet in both [`.cursor/commands/generate-test-cases-from-user-stories.md`](.cursor/commands/generate-test-cases-from-user-stories.md) and [`.claude/commands/generate-test-cases-from-user-stories.md`](.claude/commands/generate-test-cases-from-user-stories.md): `<feature>` is the in-file Feature title, `<input-stem>` is the file stem, and a missing or conflicting Feature title is the blocking question above.

## Tests

Extend [`scripts/test_sprint_output.py`](scripts/test_sprint_output.py): one Feature title becomes the sprint folder while the working dir stays the file stem; two titles and zero titles exit 2; a csv with no Feature proposes the file stem in the question. Reuse the rulebook title bind so the folder matches `nearest_feature_title`.
