# Agents

Flat catalog: one `*.md` per agent. This folder holds the orchestrator plus 6 primaries (`*-agent.md`) and the leaf specialists (converted from `.cursor/subagents/`). Do not spawn a primary that has no file here.

Primaries are read by the main session as procedure for a slash command. They are never invoked via the Agent tool (see `CLAUDE.md` section 3). Leaf specialists are invoked only through the Agent tool, by explicit name, and are never a slash command's own primary.

| Agent | Commands |
|-------|----------|
| orchestrator-agent | Routes every slash command. Does not write stories. |
| business-analyst-agent | `/generate-user-stories-from-transcript` Phases 0–4 |
| work-item-mapping-agent | Phase 5 of that command, after CSV PASS. Not its own public command. |
| test-agent | `/generate-test-cases-from-user-stories` (`from-user-story-excel`); `/expand-test-coverage` (`from-transcript`); `/execute-test-steps-playwright` (`execute-playwright-steps`) |
| quality-agent | `/expand-test-coverage` coordinator. Does not write cases. |
| work-item-csv-agent | `/process-work-items-csv` |
| user-story-evaluation-agent | `/evaluate-user-stories`; `/generate-html-for-user-stories` (`source-traceability-html`) |

`msd-test-case-user-story-author` plans one scenario per user story. `msd-test-case-business-process-author` is retired and must not be spawned.
