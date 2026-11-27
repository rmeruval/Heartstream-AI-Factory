#!/usr/bin/env python3
"""Print scrape-one CDP expression (for MCP browser_cdp)."""
from pathlib import Path

print((Path(__file__).resolve().parents[1] / "artifacts/intake/.pipeline/fa-session-scrape-one.eval.txt").read_text(encoding="utf-8").strip())
