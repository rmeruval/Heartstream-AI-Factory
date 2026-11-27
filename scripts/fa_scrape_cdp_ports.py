#!/usr/bin/env python3
"""Try Playwright CDP connect on common local ports; scrape all FA URLs if session has entries."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPE = ROOT / "artifacts" / "intake" / ".pipeline"
URLS = json.loads((PIPE / "fa-session-urls.json").read_text(encoding="utf-8"))
SCRAPE = (PIPE / "fa-session-scrape-one.eval.txt").read_text(encoding="utf-8").strip()
EXPORT = "(function(){ window.__faProcessMap = Object.values(JSON.parse(sessionStorage.getItem('__faProcessMap')||'{}')); return JSON.stringify(window.__faProcessMap); })()"
OUT = PIPE / "fa-process-map-export.json"
PORTS = [44888, 55605, 9222, 9333]


def try_port(port: int) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("no playwright", file=sys.stderr)
        return False
    cdp = f"http://127.0.0.1:{port}"
    try:
        with sync_playwright() as p:
            browser = p.chromium.connect_over_cdp(cdp, timeout=5000)
            ctx = browser.contexts[0]
            page = next(
                (pg for pg in ctx.pages if "heartstreamworkshop" in (pg.url or "")),
                ctx.pages[0] if ctx.pages else None,
            )
            if not page:
                return False
            ent = page.evaluate(
                "() => JSON.parse(sessionStorage.getItem('__faEntries')||'[]').length"
            )
            print(port, "entries", ent, page.url[:80])
            if ent != 73:
                return False
            for url in URLS:
                mi_done = page.evaluate(
                    """(url) => {
                      const mi = new URL(url).searchParams.get('mi');
                      return !!JSON.parse(sessionStorage.getItem('__faProcessMap')||'{}')[mi];
                    }""",
                    url,
                )
                if mi_done:
                    continue
                page.goto(url, wait_until="domcontentloaded", timeout=120_000)
                page.wait_for_timeout(3000)
                if not page.title():
                    page.wait_for_timeout(3000)
                page.evaluate(SCRAPE)
            rows = json.loads(page.evaluate(EXPORT))
            OUT.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print("exported", len(rows), OUT)
            return True
    except Exception as e:
        print(port, "fail", type(e).__name__, str(e)[:120])
        return False


def main() -> int:
    if len(sys.argv) > 1:
        return 0 if try_port(int(sys.argv[1])) else 1
    for port in PORTS:
        if try_port(port):
            return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
