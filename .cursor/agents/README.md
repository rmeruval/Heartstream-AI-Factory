# Agents

<!-- cursor-only -->
Flat catalog: one `*-agent.md` per primary (plus this README). Orchestrator plus 4 primaries. Specs live in this folder. Do not spawn a primary that has no file here.
<!-- /cursor-only -->

| Agent | Commands |
|-------|----------|
| orchestrator-agent | Routes every slash command. Does not write stories. |
| business-analyst-agent | `/generate-user-stories-from-transcript` Phases 0–4 |
| work-item-mapping-agent | Phase 5 of that command, after CSV PASS. Not its own public command. |
| test-agent | `/generate-test-cases-from-user-stories` (`from-user-story-excel`); `/execute-test-steps-playwright` (`execute-playwright-steps`); `/create-test-data` (`create-test-data`) |
| user-story-evaluation-agent | `/evaluate-user-stories` (`compare-csv`) |

`msd-test-case-user-story-author` plans one scenario per user story. `msd-test-case-business-process-author` is retired and must not be spawned.
