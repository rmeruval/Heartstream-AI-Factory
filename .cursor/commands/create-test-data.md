# /create-test-data

## Invocation

`/create-test-data` — read one public `Test Cases` workbook and write the test data for that feature. Shared records that must already exist go in the feature folder once. Each case folder holds only the values that case uses while its steps run.

## Objective

Write `<feature_dir>/prerequisite-test-data.md` and `<feature_dir>/<user-story-id>/<Test Case ID>/test-data.md`.

The feature file is the only place a record that must already exist is described. One record is written once when that one record is enough for every case that opens it. At execution, search for the key, use the record when it is found, and otherwise create it once from that file.

The case file is what execution reads. It does not create a new copy of a shared record. A case whose steps create the entity keeps those create fields in the case file. That new record is not added to the feature file.

This command does not open the browser, does not create application records, does not author Test Steps, and does not change `/execute-test-steps-playwright`. It replaces only `test-data.md` and the feature `prerequisite-test-data.md`. It does not remove `test-case-details.md` or `manual-checks.md`.

## Use Agents

- orchestrator-agent
- test-agent (mode `create-test-data`)

test-agent dispatches `test-data-case-reader`, `test-data-classifier`, and `test-data-md-writer`. `audit-trail-writer` and `harness-updater` stay on orchestrator-agent.

## Enforce Rules

00, 07, 09, 10, 11, 22, 31.

## Use Templates / Skills

`.cursor/skills/create-test-data/SKILL.md`

`.cursor/templates/prerequisite-test-data-template.md`

`.cursor/templates/test-data-md-template.md`

`.cursor/skills/d365-functional-test-cases/SKILL.md`

The sitemap skill for the case application comes from `docs/intake/d365-application-registry.yaml`. `Sales`, `Sales Hub`, `Customer Service Hub`, and `CRM` load `crm-sitemap-map`. `Finance and Operations` and `SCM` load `fno-sitemap-map`. A Dual-write workbook loads both sitemaps by case part.

`.cursor/skills/intake-safety/SKILL.md`

## Runtime Inputs

### Required

- `msd_e2e_excel` — `.xlsx` from `/generate-test-cases-from-user-stories`. The public sheet is `Test Cases`.

### Resolved, not typed

- `<feature_dir>` is `feature_dir` from `python scripts/sprint_output.py resolve --workbook <msd_e2e_excel> --json`. It is a folder in the test-suite clone, not in the factory.
- Application from `Application:` in `PreTest Setup / Test Data / Security Role`, resolved with `python scripts/resolve_d365_application_profile.py --pretest "<PreTest Setup>" --json`. `Sales`, `Sales Hub`, `Customer Service Hub`, and `CRM` match the CRM sitemap. `Finance and Operations` and `SCM` match the F&O sitemap. A Dual-write workbook uses `--DualWrite`.

## Procedure

1. Intake safety: convert the workbook to CSV under `artifacts/intake/.pipeline/`, then `python scripts/intake-safety-scan.py` on that CSV. Exit 2 stops. Exit 1 stops until redaction or a dated waiver.
2. Resolve the application profile from the Test Cases sheet. `python scripts/publish_sprint_content.py pull --application <CRM-or-FNO-or-DualWrite>`. Exit 2 stops the command before any test-data file is written. Do not discard uncommitted files in the clone. Sales, Sales Hub, Customer Service Hub, and CRM use `--application CRM` (branch `crm`). Finance and Operations and SCM use `--application FNO` (branch `fno`). A Dual-write workbook uses `--application DualWrite` (branch `dualwrite`). If the run cites both or neither, stop and ask which one. Do not pick. Do not use `main`. The commit author is the Git user name and email from Cursor on this machine, including the GitHub account linked there. The factory config does not store that name. If Git has no user name or email, exit 2 and ask the operator to set both in Cursor. Do not write a name into the config.
3. Resolve the feature folder. Exit 2 is blocking `missing_required_input`. Stop and ask **What is the Feature ID?** Do not invent a feature name.
4. Output-path gate before any write:
   `python scripts/output-path-gate.py --check <feature_dir>/prerequisite-test-data.md --json`
   and the same check for each existing `<feature_dir>/<user-story-id>/<Test Case ID>/test-data.md`.
   Exit 2 (CONFLICT) → stop and ask **new** vs **overwrite** once for that feature. Do not choose.
5. test-data-case-reader loads the `Test Cases` sheet. Return Test Case ID, title, application, pretest, and integer `Test Step` rows. A case with no `Application:` is non-blocking and is skipped. A blocked shell is kept so its case file can record the blocked status. Do not author steps. Do not search the sheet for a `TS`, `BS`, or `PS` label.
6. test-data-classifier splits each runnable case.
   - A record the steps open, update, verify, or delete, or that Pretest Setup says already exists, is a prerequisite. List only fields the sitemap marks required, plus conditions the case states. Share one feature-file row when the cases need the same entity in the same prior state and no case in that set closes, deactivates, or deletes it. A conflicting condition, or a case that closes, deactivates, or deletes the record, gets its own row in the same feature file. Do not copy that row into the case folder.
   - Values the steps type, select, or save stay in the case file. A case that creates the entity stores the required fields plus the fields the case asks for. Those values stay in the case file.
   - Keep a value already in `2) Test Data`, including `(tester data, not a story fact)`. A required field with no value gets one concrete tester value with that same label. A shared record reuses that value. Omit a field the sitemap does not mark required and the case does not name. When the sitemap marks no required field for that entity, record non-blocking `required_field_uncited` and do not invent the set. Other records are still written. Prerequisite categories come from the resolved profile: legal entity or company, security role, journal name, main account, vendor, customer, bank, asset, dimensions, currency, period, workflow approver, Dual-write map or table, warehouse, item, BOM. Do not invent account numbers or optional fields.
7. test-data-md-writer runs `python scripts/write_test_data_md.py --json artifacts/intake/test_data/<input-stem>/<date>-test-data.json --feature-dir <feature_dir>`. The script writes the feature file and each case file from that JSON. Do not hand-author the markdown.
8. `python scripts/validate_test_data_md.py --json artifacts/intake/test_data/<input-stem>/<date>-test-data.json --feature-dir <feature_dir>`. Exit 2 fails the run. A case file that repeats a prerequisite create field fails. Two feature rows with the same share key fail. A modification value in the feature file fails. An optional field fails.
9. Ask **Should I push Sprints and Business_Sub_Process to the test-suite repo branch <crm or fno or dualwrite>?** Only **Yes** runs `python scripts/publish_sprint_content.py push --application <CRM-or-FNO-or-DualWrite> --command create-test-data`. Silence is not yes. **No** leaves the new files unpushed in the clone. A failed push is non-blocking. Keep the markdown. Record `content_repo_push_failed` with `blocking: false`.
10. Audit `artifacts/audit/<YYYY-MM-DD>-orchestrator-agent-create-test-data.md`. harness-updater updates the harness when the gate exits 0. Orchestrator does not write `docs/harness/**`.

## Definition of Done

- [ ] Intake-safety exit 0, or exit 1 with a recorded waiver
- [ ] Output-path gate CLEAR, or CONFLICT resolved by **new** or **overwrite**
- [ ] `prerequisite-test-data.md` is in the feature folder
- [ ] Each case has `test-data.md` with execution values only
- [ ] A shared record appears once in the feature file and is not repeated as create fields in a case file
- [ ] A case that creates the entity does not add that new record to the feature file
- [ ] A blocked shell adds nothing to the feature file
- [ ] `scripts/validate_test_data_md.py` exit 0
- [ ] No browser was started and no application record was created
- [ ] Audit written
- [ ] Harness updated

## Next command

> ✅ `/create-test-data` complete.
> **Next command:** `/execute-test-steps-playwright`

`COMPLETE` requires the gate exit 0. An open blocking row blocks the banner.
