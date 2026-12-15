# Execution options

This checkout runs the five commands in `.cursor/PIPELINE.md`. There is no product implement spine in `.cursor/commands/`. `/execute-test-steps-playwright` runs integer `Test Step` rows on the public Test Cases sheet for one registered application, then asks before any browser run. A supplied steps markdown is not a step source.

| Command | When |
|---------|------|
| `/generate-user-stories-from-transcript` | Transcript + MoM + prerequisites are ready |
| `/generate-test-cases-from-user-stories` | A User Story Excel is ready |
| `/evaluate-user-stories` | A manual CSV, a generated CSV, and the transcript are ready |
| `/execute-test-steps-playwright` | An MSD E2E workbook is ready and the invocation names one registered application, such as `--CRM` or `--FNO` |
| `/create-test-data` | An MSD E2E workbook is ready and the run should write shared prerequisite data plus per-case execution data |

Each command stops on intake-safety exit 1 or 2, and on an existing public output until the operator chooses **new** or **overwrite**.
