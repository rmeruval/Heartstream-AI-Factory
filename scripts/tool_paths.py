"""Locate a tool asset (config, template, skill file) in whichever tool tree exists.

The factory keeps identical assets in `.cursor/` and `.claude/` (see `scripts/tool_asset_parity.py`).
A checkout may keep only one of them. Scripts must not assume which, so they call `asset()`.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL_TREES = (".cursor", ".claude")


def asset(relative: str, root: Path | None = None) -> Path:
    """Return `<tree>/<relative>` for the first tree that has it. When neither has it, return the first tree's path."""
    base = root or ROOT
    for tree in TOOL_TREES:
        candidate = base / tree / relative
        if candidate.exists():
            return candidate
    return base / TOOL_TREES[0] / relative
