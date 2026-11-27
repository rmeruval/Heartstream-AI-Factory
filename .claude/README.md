# Claude factory index

Governance: root [`CLAUDE.md`](../CLAUDE.md). Cursor keeps its own governance copy under `.cursor/`; this tree does not replicate it. Operator map: [`PIPELINE.md`](PIPELINE.md).

| Path | Role |
|------|------|
| `../CLAUDE.md` | Always-on factory governance |
| PIPELINE.md | The seven public commands |
| AGENTS.md | Catalog pointer |
| EXECUTION-OPTIONS.md | When to run each command |
| config.yaml | Paths, thresholds, and script names for those commands |
| scope.yaml | Agent write allowlists |
| mcp.json.example | Figma + Playwright |
| agents/ commands/ rules/ skills/ templates/ hooks/ | Factory runtime (agents are flat `*.md`, no domain subfolders) |
