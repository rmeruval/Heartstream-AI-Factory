---
name: Prerequisite execution gate
overview: Change `/execute-test-steps-playwright` so it checks the feature prerequisite records in the application before any test step, asks before creating a missing record, and then runs each case with only that case's test-data values.
todos:
  - id: command-contract
    content: Add the prerequisite check, create question, and per-case test-data rule to the execute command, skill, agent, and matching rules in .cursor and .claude
    status: pending
  - id: reader
    content: Add execution_test_data.py plus a test that lists prerequisite keys and case execution fields, and treats signed-in Sales as CRM
    status: pending
isProject: true
---

# Prerequisite check before Playwright execution

`/execute-test-steps-playwright` currently runs `Step Action` text and never reads [`prerequisite-test-data.md`](Sprints/Sprint_1/Lead_Scoring/prerequisite-test-data.md) or the case [`test-data.md`](Sprints/Sprint_1/Lead_Scoring/110467/TC-110467-001/test-data.md). `/create-test-data` stays a file writer and still does not open the browser. The new behavior belongs on the execute command.

## Order

```mermaid
flowchart TD
  runSet[Build CRM run set]
  files[Read feature prerequisites and each case test-data.md]
  checkAsk[Ask to open the browser and check keys]
  search[Search each key]
  createAsk[Ask to create the missing records]
  create[Create each missing record once]
  execAsk[Ask to execute the steps]
  run[Run steps with that case test data]
  runSet --> files --> checkAsk
  checkAsk -->|No| stop[No results workbook]
  checkAsk -->|Yes| search
  search -->|all found| execAsk
  search -->|any missing| createAsk
  createAsk -->|No| skip[Skip cases that open a missing record]
  createAsk -->|Yes| create --> execAsk
  skip --> execAsk
  execAsk -->|Yes| run
```

Silence is not yes at either new question or the existing execute question.

- A case with `Use: existing` needs the record named under `Record opened`. The feature file is the only create source for that record. Search by its key, for example Lead Topic `HS-LEAD-S1-OPEN`.
- A case with `Use: create` has no feature-file row. Its values stay in that case file and are typed when the steps run.
- A blocked shell stays unrun and is not a reason to create a record.
- If the feature file is missing while any selected case opens an existing record, stop and ask the operator to run `/create-test-data`. Do not invent fields.
- **No** to the create question does not create the record and drops every selected case that opens a missing key. Cases that only create their own record can still be offered in the execute question.
- **Yes** creates each missing record once, using only the fields on that feature-file row, then asks the existing execute question.
- During a step that says `using Test Data` or `named in Test Data`, use the value from that case's `test-data.md`. Do not type another case's values, and do not retype a field the case file says is defined in the feature file.

The Lead Scoring sheets say `signed in to Sales` and do not contain the label `Application:`. The reader will treat that signed-in sentence as `Sales`, which already matches `--CRM`. Without that, the new gate never sees these cases.

## Files

Update the procedure in both copies so the always-on rules do not contradict the command:

- [`.cursor/commands/execute-test-steps-playwright.md`](.cursor/commands/execute-test-steps-playwright.md) and [`.claude/commands/execute-test-steps-playwright.md`](.claude/commands/execute-test-steps-playwright.md)
- [`.cursor/skills/playwright-steps-from-msd-cases/SKILL.md`](.cursor/skills/playwright-steps-from-msd-cases/SKILL.md) and the `.claude` copy
- [`.cursor/agents/test-agent.md`](.cursor/agents/test-agent.md) mode `execute-playwright-steps`, and the `.claude` agent
- [`.cursor/subagents/playwright-case-reader.md`](.cursor/subagents/playwright-case-reader.md)
- The execute paragraphs in `.cursorrules`, [`.cursor/rules/cursor-factory-governance.mdc`](.cursor/rules/cursor-factory-governance.mdc), and rules 07, 09, and 11 under `.cursor/rules` and `.claude/rules`

Add `scripts/execution_test_data.py` that, given the workbook and feature folder, returns the selected cases, the prerequisite rows they open, and each case's execution fields. The agent uses that list for the check, the create question, and the step values. A small test covers one shared lead, one create-only case, and a blocked shell that adds no row.

No browser run and no Dynamics records in this change. The Azure DevOps approval gate stays after the results workbook.
