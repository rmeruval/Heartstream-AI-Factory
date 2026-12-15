---
name: Prerequisite test data
overview: Add /create-test-data. Shared prerequisite records are written once in the feature folder and reused when one record can serve several cases. Each test case folder holds only the values that case uses during execution.
todos:
  - id: command-wiring
    content: Register /create-test-data on orchestrator, test-agent mode create-test-data, PIPELINE, config, model routing, hooks, and the public-command lists in both .cursor and .claude
    status: pending
  - id: specialists
    content: Add test-data-case-reader, test-data-classifier, and test-data-md-writer specialists, plus the create-test-data skill and markdown templates for the feature file and the case file
    status: pending
  - id: writer-validator
    content: Write one shared prerequisite-test-data.md in the feature folder and a case test-data.md that contains only execution values, with a validator that rejects a per-case copy of a shared record
    status: pending
isProject: false
---

# Add /create-test-data

## What this command does

`/create-test-data` reads a public `Test Cases` workbook and writes two places under `Sprints/Sprint_1/<feature>/`:

- `prerequisite-test-data.md` in the feature folder. This is the only place a record that must already exist is described. One record is written once when that one record is enough for every case that opens it.
- `<Test Case ID>/test-data.md` in each case folder. This file holds only the values that case uses while its steps run. Execution reads this file. It does not create a new record for each case from this file.

[scripts/sprint_output.py](scripts/sprint_output.py) `pack-cases` already writes a flat `test-data.md` in each case folder. This command replaces that file. It does not open the browser, does not create application records, does not author Test Steps, and does not change `/execute-test-steps-playwright`. The feature file states the availability rule: at execution, search for the key; use the record when it is found; otherwise create it once from that feature file.

Catalog stays orchestrator plus the four primaries. The new command is a mode of **test-agent**. Specialists are not primaries.

## Where each value goes

Classification uses the case text. Pretest Setup and Step Action decide the kind. Field names come from the case or from a required mark in the resolved sitemap skill.

**Feature folder, shared prerequisite.** A record the steps open, update, verify, or delete, or that Pretest Setup says already exists. The feature file lists only that entity's required fields plus conditions the case states. Cases that can use the same record share one row. The row names every Test Case ID that uses it.

Share when the cases need the same entity in the same prior state, and no case in that set closes, deactivates, or deletes it. Give a case its own row in the same feature file when its condition conflicts with the others, such as Status = Inactive beside Status = Active, or a case that closes the opportunity. That separate row is still not copied into the case folder.

**Case folder, execution only.** Values the steps type, select, or save while that case runs.

- A case that creates the entity stores the required fields plus the fields the case asks for. Those values stay in the case file. They are not copied into the feature file, because the steps create the record.
- A case that opens a shared record stores the key it must open, as a reference to the feature file, plus the fields it then changes. It does not repeat the prerequisite create fields.

Opportunity on the observed Sales form in [`.cursor/skills/crm-sitemap-map/SKILL.md`](.cursor/skills/crm-sitemap-map/SKILL.md) is the example. Summary marks Topic, Currency, and Company required. The header marks Owner required. Contact is included only when the case asks for it. Budget, forecast, and the other unmarked fields stay out. Topic is the sitemap name for the name the case uses to identify the opportunity.

A lookup value such as Company stays a field on the opportunity row. A separate account record is written in the feature file only when the case says that account must already exist. Several cases that name the same account share that one account row.

A value already in `2) Test Data` is kept, including the `(tester data, not a story fact)` label. A required field with no value in the case gets one concrete tester value, labeled the same way. The same shared record reuses that value. It is not given a new value per case. A field with no sitemap required mark and no mention in the case is omitted. When the sitemap does not mark any required field for that entity, that record is not given invented fields. It is recorded as non-blocking `required_field_uncited`, and the other records are still written.

A blocked shell gets a case `test-data.md` that records the blocked status and adds nothing to the feature file.

```mermaid
flowchart TD
  workbook[Test Cases workbook]
  reader[test-data-case-reader]
  classify[test-data-classifier]
  featureFile[Feature prerequisite-test-data.md]
  caseFile[Case test-data.md execution values only]
  workbook --> reader --> classify
  classify --> featureFile
  classify --> caseFile
```

## Feature file

`Sprints/Sprint_1/<feature>/prerequisite-test-data.md`, written by the script from the classifier JSON.

```markdown
# Prerequisite test data

Feature: data (19)

At execution, search for each key. Use the record when it is found. Create it from the fields below when it is not found. Create each record once for this feature.

## Opportunity HS-OPP-116767
Used by: TC-116767-001, TC-116767-002
- Topic = HS-OPP-116767 (required, tester data, not a story fact)
- Currency = US Dollar (required, tester data, not a story fact)
- Company = HS Test Account (required, tester data, not a story fact)
- Owner = Alex Tester (required, tester data, not a story fact)

## Contact Jordan Hale
Used by: TC-116767-001
- Last Name = Hale (required, tester data, not a story fact)
- First Name = Jordan (asked by this case, tester data, not a story fact)
```

## Case file

`Sprints/Sprint_1/<feature>/<Test Case ID>/test-data.md` lists only what that case uses while the steps run.

A case that opens the shared opportunity and then adds contacts:

```markdown
# {title}

Test Case ID: TC-116767-001
Application: Sales Hub
Use: existing

## Record opened
Opportunity Topic = HS-OPP-116767
Defined in ../prerequisite-test-data.md. This file does not create that record.

## Used during execution
- Contact 1 = Jordan Hale (tester data, not a story fact)
- Contact 2 = Riley Chen (tester data, not a story fact)
```

A case that creates the opportunity during the steps has no feature-file row for that new opportunity. Its case file holds Topic, Currency, Company, Owner, and Contact when the case asks for Contact. `Use: create`. **Record opened** says none.

## Workflow

Same gates as the other public commands.

1. Orchestrator loads [`.cursor/commands/create-test-data.md`](.cursor/commands/create-test-data.md) and routes **test-agent** mode `create-test-data`.
2. Required input is the MSD workbook. Application comes from `Application:` on the case. `Sales` uses `crm-sitemap-map`. `Finance and Operations` uses `fno-sitemap-map`. A missing workbook is blocking `missing_required_input`. A case with no `Application:` is non-blocking and is skipped.
3. Intake-safety on a CSV copy of the workbook. Exit 2 stops. Exit 1 stops until redaction or a dated waiver.
4. `python scripts/sprint_output.py resolve --workbook <xlsx> --json` for `<feature>`. Exit 2 asks for the Feature ID and does not invent a folder name.
5. Output-path gate on `Sprints/Sprint_1/<feature>/prerequisite-test-data.md` and on each `Sprints/Sprint_1/<feature>/<Test Case ID>/test-data.md`. Those case files already exist under `data (19)`, so the first run stops and asks **new** or **overwrite** once for that feature. Do not choose.
6. **test-data-case-reader** returns Test Case ID, title, application, pretest, and integer steps. It does not author steps.
7. **test-data-classifier** marks each record as shared prerequisite or execution-only, merges records that one row can serve, and keeps a conflicting record as its own feature-file row.
8. **test-data-md-writer** runs `scripts/write_test_data_md.py`, which writes the feature file, each case `test-data.md`, and the working JSON `artifacts/intake/test_data/<input-stem>/<date>-test-data.json`.
9. `scripts/validate_test_data_md.py` fails when a case file repeats a prerequisite create field, when two feature rows could have been one shared record, when a modification value is in the feature file, or when an optional field is included.
10. Audit `artifacts/audit/<date>-orchestrator-agent-create-test-data.md`. Harness-updater runs when the gate exits 0. Next command is `/execute-test-steps-playwright`.

## Files to add or update

Both `.cursor` and `.claude` copies stay aligned.

- New command, skill [`.cursor/skills/create-test-data/SKILL.md`](.cursor/skills/create-test-data/SKILL.md), and templates for the feature file and the case file
- [`.cursor/agents/test-agent.md`](.cursor/agents/test-agent.md) mode `create-test-data`
- [`.cursor/agents/orchestrator-agent.md`](.cursor/agents/orchestrator-agent.md) route row
- Specialists [`.cursor/subagents/test-data-case-reader.md`](.cursor/subagents/test-data-case-reader.md), [`.cursor/subagents/test-data-classifier.md`](.cursor/subagents/test-data-classifier.md), [`.cursor/subagents/test-data-md-writer.md`](.cursor/subagents/test-data-md-writer.md), plus the subagent README
- [`.cursor/PIPELINE.md`](.cursor/PIPELINE.md), [`.cursor/commands/README.md`](.cursor/commands/README.md), [`.cursor/agents/README.md`](.cursor/agents/README.md), [`.cursor/config.yaml`](.cursor/config.yaml) `pipeline.commands` and a `create_test_data` block, [`.cursor/model-routing.yaml`](.cursor/model-routing.yaml) `tier_by_command`
- [`.cursor/hooks/scaffold-from-command.mjs`](.cursor/hooks/scaffold-from-command.mjs) ensures `artifacts/intake/test_data` for this command
- Public-command bullets in rules 01, 07, 09, 10, and 11, [`.cursor/rules/cursor-factory-governance.mdc`](.cursor/rules/cursor-factory-governance.mdc), [`.cursorrules`](.cursorrules), [CLAUDE.md](CLAUDE.md), [`.cursor/EXECUTION-OPTIONS.md`](.cursor/EXECUTION-OPTIONS.md), and [`.cursor/templates/plan-as-input-protocol.md`](.cursor/templates/plan-as-input-protocol.md)
- [scripts/write_test_data_md.py](scripts/write_test_data_md.py), [scripts/validate_test_data_md.py](scripts/validate_test_data_md.py), and their tests

`docs/harness/decisions.md` stays untouched. Only harness-updater appends a decision when the command completes.

## Out of scope

No change to `/execute-test-steps-playwright`, the results workbook, or evidence screenshots. No `.spec.ts`. No sample-load template. No fifth primary agent.
