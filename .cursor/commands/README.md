# Commands (focused kit)

| Command | Primary agent(s) |
|---------|------------------|
| `/generate-user-stories-from-transcript` | business-analyst-agent → **work-item-mapping-agent** (after CSV PASS); INVEST scorecard in Phase 4; then package approval. If the Feature title already exists, ask Push new, Review, or Cancel before any Azure DevOps create |
| `/evaluate-user-stories` | user-story-evaluation-agent (manual CSV vs generated CSV vs transcript → HTML) |
| `/generate-test-cases-from-user-stories` | test-agent (`from-user-story-excel`): User Story Excel → one test-case workbook per user story via MSD rulebook |
| `/execute-test-steps-playwright` | test-agent (`execute-playwright-steps`): one application flag (`--CRM`, `--FNO`, or a later registry key) plus a user-story test-case workbook. Runs that application's integer `Test Step` rows after an explicit yes. Each case is one user story. Writes the results workbook, then asks before any Azure DevOps upload. |
| `/create-test-data` | test-agent (`create-test-data`): one user-story test-case workbook. Writes shared prerequisite records once in the feature folder and execution-only values in each case folder under the user story id. |

Rules, templates, skills, and scripts are limited to what these commands and their agents load.
