#!/usr/bin/env python3
"""Run FA session scrape via Playwright (same-origin sessionStorage as signed-in tab).

Requires PLAYWRIGHT_CDP_URL or connects to default Chromium if F&O session exists.
For Cursor embedded browser, use MCP browser_navigate loop instead.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPE = ROOT / "artifacts" / "intake" / ".pipeline"


def main() -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright not installed", file=sys.stderr)
        return 1

    urls = json.loads((PIPE / "fa-session-urls.json").read_text(encoding="utf-8"))
    init = (PIPE / "fa-session-init.eval.txt").read_text(encoding="utf-8").strip()
    scrape = (PIPE / "fa-session-scrape-one.eval.txt").read_text(encoding="utf-8").strip()
    export = (PIPE / "fa-session-export.eval.txt").read_text(encoding="utf-8").strip()
    cdp_url = sys.argv[1] if len(sys.argv) > 1 else None

    with sync_playwright() as p:
        if cdp_url:
            browser = p.chromium.connect_over_cdp(cdp_url)
            context = browser.contexts[0]
            page = context.pages[0] if context.pages else context.new_page()
        else:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()

        page.goto(urls[0], wait_until="domcontentloaded", timeout=120_000)
        page.evaluate(init)
        for url in urls:
            page.goto(url, wait_until="domcontentloaded", timeout=120_000)
            time.sleep(3.5)
            page.evaluate(scrape)
        rows = page.evaluate(export)
        out = ROOT / "artifacts" / "intake" / "2026-10-30-fno-fixed-assets-process-map.json"
        out.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        mi_false = sum(1 for r in rows if not r.get("miMatch"))
        print(json.dumps({"row_count": len(rows), "miMatch_false": mi_false, "out": str(out)}))
        if not cdp_url:
            browser.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
