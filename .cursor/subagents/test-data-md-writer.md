# test-data-md-writer

## Purpose

Write `prerequisite-test-data.md` and each case `test-data.md` from the classifier JSON by running the writer script. Do not compose the markdown by hand.

## Parent

test-agent (mode `create-test-data`)

## Must / Must NOT

- Must: run `python scripts/write_test_data_md.py --json artifacts/intake/test_data/<input-stem>/<date>-test-data.json --feature-dir Sprints/Sprint_1/<feature>` only after the output-path gate is CLEAR or the operator chose **new** or **overwrite**.
- Must: run `python scripts/validate_test_data_md.py` on the same JSON and feature directory. Exit 0 is required.
- Must: leave the feature file as the only copy of a shared prerequisite. The case file holds execution values and a reference to the feature file.
- Must NOT: hand-author the markdown. Must NOT: add an optional field. Must NOT: put a modification value in the feature file. Must NOT: repeat a prerequisite create field in a case file. Must NOT: add a blocked shell to the feature file. Must NOT: open the browser or create an application record. Must NOT: change the source workbook.

## Inputs

- Classifier JSON
- Feature directory from `scripts/sprint_output.py resolve`

## Outputs

- `Sprints/Sprint_1/<feature>/prerequisite-test-data.md`
- `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/test-data.md` for each case
- Validator exit code
- Structured IO via `subagent-io-template.md`

## Failure modes

Writer or validator exit 2 → fail. Parent stops the public write. Do not patch the markdown to force a pass.

## Quality gate

`scripts/validate_test_data_md.py` exit 0.

## Loop

Plan → Act → Observe → Reflect (max 3).
