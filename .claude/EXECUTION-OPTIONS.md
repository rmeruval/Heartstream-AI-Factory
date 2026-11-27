# Execution options

This checkout runs the seven commands in `.claude/PIPELINE.md`. There is no product implement spine in `.claude/commands/`. `/execute-test-steps-playwright` runs existing `PS` rows for one registered application, then asks before any browser run. A supplied steps markdown is not a step source.

| Command | When |
|---------|------|
| `/generate-user-stories-from-transcript` | Transcript + MoM + prerequisites are ready |
| `/generate-test-cases-from-user-stories` | A User Story Excel is ready |
| `/expand-test-coverage` | A transcript plus `epic.json` and `feature.json` are ready |
| `/process-work-items-csv` | An ADO CSV export is ready |
| `/evaluate-user-stories` | A manual CSV, a generated CSV, and the transcript are ready |
| `/generate-html-for-user-stories` | Both CSVs plus transcript, MoM, pre-read, and `SOW.json` are ready |
| `/execute-test-steps-playwright` | An MSD E2E workbook is ready and the invocation names one registered application, such as `--CRM` or `--FNO` |

Each command stops on intake-safety exit 1 or 2, and on an existing public output until the operator chooses **new** or **overwrite**.
