#!/usr/bin/env python3
"""Emit ordered MCP scrape steps as JSON lines (navigate, wait, scrape per URL).

Operator or agent consumes lines via cursor-ide-browser MCP. Not a CDP loop.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URLS = json.loads((ROOT / "artifacts/intake/.pipeline/fa-session-urls.json").read_text(encoding="utf-8"))
VIEW = "692c83"
WAIT = {
    "namespace": "cursor-ide-browser",
    "toolName": "browser_cdp",
    "arguments": {
        "method": "Runtime.evaluate",
        "viewId": VIEW,
        "params": {"expression": "new Promise(r=>setTimeout(r,3500))", "awaitPromise": True},
    },
}
SCRAPE = {
    "namespace": "cursor-ide-browser",
    "toolName": "browser_cdp",
    "arguments": {
        "method": "Runtime.evaluate",
        "viewId": VIEW,
        "params": {
            "expression": "eval(sessionStorage.getItem('__faScrapeOneExpr'))",
            "returnByValue": True,
        },
    },
}


def main() -> None:
    for url in URLS:
        print(
            json.dumps(
                {
                    "namespace": "cursor-ide-browser",
                    "toolName": "browser_navigate",
                    "arguments": {"url": url, "viewId": VIEW},
                }
            )
        )
        print(json.dumps(WAIT))
        print(json.dumps(SCRAPE))


if __name__ == "__main__":
    main()
