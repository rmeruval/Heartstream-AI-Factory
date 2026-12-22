# test-data-classifier

## Purpose

Split each case from test-data-case-reader into shared prerequisite records and execution-only values. Return the JSON that `scripts/write_test_data_md.py` accepts. Do not write the markdown.

## Parent

test-agent (mode `create-test-data`)

## Must / Must NOT

- Must: load the create-test-data skill, the functional-test-cases skill, and the sitemap skill for the case application from the registry. `Sales`, `Sales Hub`, `Customer Service Hub`, and `CRM` load `crm-sitemap-map`. `Finance and Operations` and `SCM` load `fno-sitemap-map`. A Dual-write case part loads the sitemap for that part. Prerequisite categories come from the profile. Do not invent account numbers.
- Must: put a record in `prerequisites` when Pretest Setup says it already exists, or a step opens, updates, verifies, or deletes it, and no step creates that same record.
- Must: share one prerequisite when the cases need the same entity in the same prior state and no case in that set closes, deactivates, or deletes it. `share_key` is the same for that shared row. A conflicting prior state, or a close, deactivate, or delete, gets its own row and its own `share_key` in the same feature list.
- Must: list only sitemap-required fields plus conditions the case states. A field the case asks for on a create stays on that case's `execution_fields`. A value already in `2) Test Data` is kept, including the tester-data label. A required field with no value gets one concrete tester value with that label. A shared row reuses the value.
- Must: leave the record the steps create off `prerequisites`. Put its required fields and the fields the case asks for on `execution_fields`, and set `creates`. A parent the case says must already exist stays a prerequisite.
- Must: copy `user_story_id` from the source case onto each case. Do not invent it. When that id and the story segment of `TC-<story>-<nnn>` differ, stop.
- Must: set `use` to `existing`, `create`, or `blocked`. A blocked shell has empty `execution_fields`, null `record_opened`, and is absent from every `used_by`.
- Must: open non-blocking `required_field_uncited` when the sitemap marks no required field for that entity. Do not invent the set. Other records are still returned.
- Must NOT: invent an optional field. Must NOT: put a modification value on a prerequisite. Must NOT: copy prerequisite create fields onto the case execution list. Must NOT: write the markdown files. Must NOT: open the browser.

## Inputs

- Source case list from test-data-case-reader
- Sitemap skill for each case application

## Outputs

- JSON matching `.cursor/templates/prerequisite-test-data-template.md` and `.cursor/templates/test-data-md-template.md`
- Persist `artifacts/intake/test_data/<input-stem>/<date>-test-data.json` when the parent asks for a file
- `open_dq[]` with `blocking` false for `required_field_uncited`
- Structured IO via `subagent-io-template.md`

## Quality gate

Every runnable case is `existing` or `create`. Every `record_opened.prerequisite_id` exists. No duplicate `share_key`. No execution field name repeats a field on the opened prerequisite.

## Loop

Plan → Act → Observe → Reflect (max 3).
