# Factory docs

This checkout runs the six commands in `.cursor/PIPELINE.md`.

| Command | Output |
|---------|--------|
| `/generate-user-stories-from-transcript` | User Story Excel + INVEST CSV |
| `/generate-test-cases-from-user-stories` | MSD E2E workbook |
| `/expand-test-coverage` | Test-case CSV matched to `epic.json` and `feature.json` |
| `/process-work-items-csv` | One JSON per ADO CSV |
| `/evaluate-user-stories` | Comparison HTML |
| `/generate-html-for-user-stories` | Two source-traceability HTMLs |

## Design notes

These files describe a product SDLC that is **not installed** in this checkout. Do not route work through the commands they name.

- [pipeline-phases/](pipeline-phases/) — BRD, implement, run-tests, eval, fix-issue
- [playwright-automation-mvp-plan.md](playwright-automation-mvp-plan.md)
- [agent-regulatory-body-and-ops-hub.md](agent-regulatory-body-and-ops-hub.md)
- [external-platform-observability.md](external-platform-observability.md)
- [lineage-map.md](lineage-map.md) — history of the 19-primary shrink
- [copilot-vs-cursor-comparison.md](copilot-vs-cursor-comparison.md)
