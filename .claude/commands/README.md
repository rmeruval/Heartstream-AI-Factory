# Commands (focused kit)

| Command | Primary agent(s) |
|---------|------------------|
| `/generate-user-stories-from-transcript` | business-analyst-agent → **work-item-mapping-agent** (after CSV PASS); INVEST scorecard in Phase 4; then package approval. If the Feature title already exists, ask Push new, Review, or Cancel before any Azure DevOps create |
| `/expand-test-coverage` | quality-agent → test-agent (`from-transcript`): transcript → Epic/Feature match → rulebook test-case CSV |
| `/process-work-items-csv` | work-item-csv-agent (CSV → JSON) |
| `/evaluate-user-stories` | user-story-evaluation-agent (manual CSV vs generated CSV vs transcript → HTML) |
| `/generate-html-for-user-stories` | user-story-evaluation-agent `source-traceability-html` (manual + AI each vs sources → two HTML reports) |
| `/generate-test-cases-from-user-stories` | test-agent (`from-user-story-excel`): User Story Excel → one test-case workbook per user story via MSD rulebook |
| `/execute-test-steps-playwright` | test-agent (`execute-playwright-steps`): one application flag (`--CRM`, `--FNO`, or a later registry key) plus a user-story test-case workbook. Runs that application's existing `PS` rows after an explicit yes. Each case is one user story. Writes Status and Actual Result on the register, then asks before any Azure DevOps upload. |

Rules, templates, skills, and scripts are limited to what these commands and their agents load.
