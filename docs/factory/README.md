# Factory docs

This checkout runs the four commands in `.cursor/PIPELINE.md` and `.claude/PIPELINE.md`.

| Command | Output |
|---------|--------|
| `/generate-user-stories-from-transcript` | User Story Excel + INVEST CSV |
| `/generate-test-cases-from-user-stories` | One test-case workbook per user story, plus a traceability workbook |
| `/evaluate-user-stories` | Comparison HTML |
| `/execute-test-steps-playwright` | Execution results workbook |

## Design notes

These files describe a product SDLC that is **not installed** in this checkout. Do not route work through the commands they name.

- [pipeline-phases/](pipeline-phases/) — BRD, implement, run-tests, eval, fix-issue
- [playwright-automation-mvp-plan.md](playwright-automation-mvp-plan.md)
- [agent-regulatory-body-and-ops-hub.md](agent-regulatory-body-and-ops-hub.md)
- [external-platform-observability.md](external-platform-observability.md)
- [lineage-map.md](lineage-map.md) — history of the 19-primary shrink
- [copilot-vs-cursor-comparison.md](copilot-vs-cursor-comparison.md)
