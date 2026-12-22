---
name: create-test-data
description: >-
  Write shared prerequisite test data in the feature folder and execution-only
  test data in each test case folder. Use for /create-test-data. Do not open
  the browser. Do not create application records. Do not author Test Steps.
---

# Create test data for a user-story test-case workbook

`/create-test-data` reads the public `Test Cases` sheet and writes two markdown files. It does not run `/execute-test-steps-playwright`.

## Outputs

- `Sprints/Sprint_1/<feature>/prerequisite-test-data.md` — records that must already exist. One row is shared when one record can serve every case that opens it.
- `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/test-data.md` — values that case types, selects, or saves while its steps run.
- `artifacts/intake/test_data/<input-stem>/<date>-test-data.json` — the JSON the writer consumes.

## Split

Prerequisite goes in the feature file when Pretest Setup says the record already exists, or a step opens, updates, verifies, or deletes it, and no step creates that same record.

Share a row when the cases need the same entity in the same prior state and none of those cases closes, deactivates, or deletes it. A different prior state, or a close, deactivate, or delete, is its own row in the same feature file. The case file names the key and does not repeat the create fields.

A case that creates the entity stores the sitemap-required fields plus the fields the case asks for in the case file. That new record is not a feature-file row. A parent the case says must already exist stays a feature-file row.

Required fields are the ones the resolved sitemap marks required. Resolve the application from `docs/intake/d365-application-registry.yaml`. `Sales`, `Sales Hub`, `Customer Service Hub`, and `CRM` use `crm-sitemap-map`. `Finance and Operations` and `SCM` use `fno-sitemap-map`. A Dual-write workbook uses both sitemaps by case part. Prerequisite categories come from the profile: legal entity or company, security role, journal name, main account, vendor, customer, bank, asset, dimensions, currency, period, workflow approver, Dual-write map or table, warehouse, item, BOM. Opportunity on the Sales form includes Topic, Currency, Company, and Owner when those marks are present. Contact is included only when the case asks for it. Omit every other field. Do not invent account numbers.

Keep a value already written in `2) Test Data`. A required field with no value gets one tester value labeled `(tester data, not a story fact)`. A shared record reuses that value. When the sitemap marks no required field for the entity, open non-blocking `required_field_uncited` and do not invent the set.

A blocked shell gets a case file that records the blocked status and adds nothing to the feature file.

## Write

The classifier returns the JSON. `python scripts/write_test_data_md.py` writes the markdown. `python scripts/validate_test_data_md.py` must exit 0. Do not hand-author the files.

A case file fails validation when its execution lines repeat a prerequisite create field. The feature file fails when two rows share a share key, when a modification field is stored there, or when a field role is `optional`.
