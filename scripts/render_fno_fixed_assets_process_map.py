#!/usr/bin/env python3
"""Merge FA tour batches and render fixed-assets-process-map.md from JSON."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from tool_paths import asset  # noqa: E402

JSON_PATH = ROOT / "artifacts" / "intake" / "2026-10-30-fno-fixed-assets-process-map.json"
MD_PATH = asset("skills/fno-sitemap-map/fixed-assets-process-map.md")


def process_summary(p: dict) -> str:
    parts = []
    for key, label in [
        ("view", "View"),
        ("create", "Create"),
        ("update", "Update"),
        ("delete", "Delete"),
        ("post", "Post/process"),
        ("report", "Report/output"),
        ("other", "Other"),
    ]:
        items = p.get(key) or []
        if items:
            parts.append(f"**{label}:** {', '.join(items)}")
    return "; ".join(parts) if parts else "—"


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    lines = [
        "# Fixed assets — process map (HSUS)",
        "",
        "Observed **2026-10-30** at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`.",
        "Each row is one **leaf menu item**. Processes are action-pane commands grouped by intent; do not click **New**, **Delete**, **Post**, or task **OK** in unattended automation.",
        "",
        "| Menu path | `mi` | Page kind | View | Create | Update | Delete | Post | Report |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in data:
        if row.get("error"):
            lines.append(
                f"| {row['menuPath']} | — | error | — | — | — | — | — | {row['error']} |"
            )
            continue
        proc = row.get("processes") or {}
        lines.append(
            "| "
            + " | ".join(
                [
                    row["menuPath"],
                    row.get("mi") or "—",
                    row.get("pageKind") or "—",
                    ", ".join(proc.get("view") or []) or "—",
                    ", ".join(proc.get("create") or []) or "—",
                    ", ".join(proc.get("update") or []) or "—",
                    ", ".join(proc.get("delete") or []) or "—",
                    ", ".join(proc.get("post") or []) or "—",
                    ", ".join(proc.get("report") or []) or "—",
                ]
            )
            + " |"
        )
    lines.extend(["", "## Full action pane (by menu)", ""])
    for row in data:
        if row.get("error"):
            continue
        lines.append(f"### {row['menuPath']}")
        lines.append(f"- **Caption:** {row.get('pageCaption', '—')} (`mi={row.get('mi', '—')}`)")
        if row.get("columns"):
            lines.append(f"- **Columns:** {', '.join(row['columns'])}")
        lines.append(f"- **Processes:** {process_summary(row.get('processes') or {})}")
        ap = row.get("actionPane") or []
        if ap:
            lines.append(f"- **All commands:** {', '.join(ap)}")
        lines.append("")
    MD_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {MD_PATH} ({len(data)} rows)")


if __name__ == "__main__":
    main()
