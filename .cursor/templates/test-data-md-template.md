# Case test data template

Used by `/create-test-data`. One file: `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/test-data.md`.

`scripts/write_test_data_md.py` writes this file from JSON. Do not hand-author it.

```markdown
# <title>

Test Case ID: TC-...
Application: Sales Hub
Use: existing

## Record opened
Opportunity Topic = HS-OPP-116767
Defined in ../../prerequisite-test-data.md. This file does not create that record.

## Used during execution
- Contact 1 = Jordan Hale (tester data, not a story fact)
```

`Use: create` has `## Record opened` of `None.` and the create fields under `## Used during execution`.

`Use: blocked` has no execution values. The sentence is `None. This case is blocked. No records are added to the feature file.`

JSON object `cases[]`:

- `test_case_id`, `user_story_id`, `title`, `application`
- `use` — `existing`, `create`, or `blocked`
- `blocked` — true only for a blocked shell
- `record_opened` — null, or `entity`, `field`, `value`, `prerequisite_id`
- `creates` — null, or `entity`, `key_field`, `key_value` for the record the steps create
- `execution_fields[]` — `name`, `value`, `role` (`required`, `asked`, or `execution`), optional `note`

An execution field name must not repeat a field on the prerequisite the case opens.
