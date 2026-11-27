# Cursor drop-in (core)

Governance: root [`.cursorrules`](../.cursorrules). Cursor also loads [`rules/cursor-factory-governance.mdc`](rules/cursor-factory-governance.mdc) (`alwaysApply`). Operator map: [`PIPELINE.md`](PIPELINE.md).

| Path | Role |
|------|------|
| `../.cursorrules` | Always-on factory governance |
| PIPELINE.md | The four public commands |
| AGENTS.md | Catalog pointer |
| EXECUTION-OPTIONS.md | When to run each command |
| config.yaml | Paths, thresholds, and script names for those commands |
| scope.yaml | Agent write allowlists |
| mcp.json.example | Figma + Playwright |
| agents/ commands/ subagents/ rules/ skills/ templates/ hooks/ | Factory runtime (agents and subagents are flat `*.md`, no domain subfolders) |
