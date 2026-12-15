# Prerequisite test data template

Used by `/create-test-data`. One file: `Sprints/Sprint_1/<feature>/prerequisite-test-data.md`.

`scripts/write_test_data_md.py` writes this file from JSON. Do not hand-author it.

```markdown
# Prerequisite test data

Feature: <feature>

At execution, search for each key. Use the record when it is found. Create it from the fields below when it is not found. Create each record once for this feature.

## <Entity> <key>
Used by: TC-..., TC-...
- <Field> = <value> (required, tester data, not a story fact)
```

A field line uses `required` or `asked by this case`. A modification value does not appear here.

JSON object `prerequisites[]`:

- `id` — stable id the case `record_opened.prerequisite_id` uses
- `heading` — `##` title, entity plus key
- `entity`, `key_field`, `key_value`
- `share_key` — same key means the rows must be one record. A different prior state uses a different share key
- `used_by` — Test Case IDs that open this record. A blocked case is absent
- `fields[]` — `name`, `value`, `role` (`required` or `asked`), optional `note`
