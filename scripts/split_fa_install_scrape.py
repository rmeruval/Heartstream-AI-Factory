#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "artifacts" / "intake" / ".pipeline" / "fa-session-install-scrape.eval.txt"
OUT = ROOT / "artifacts" / "intake" / ".pipeline"


def js_string(s: str) -> str:
    return json.dumps(s)


def main() -> None:
    s = INSTALL.read_text(encoding="utf-8")
    n = 3
    size = (len(s) + n - 1) // n
    for i in range(n):
        chunk = s[i * size : (i + 1) * size]
        if i == 0:
            expr = f"window.__faScrapePageSrc={js_string(chunk)};"
        else:
            expr = f"window.__faScrapePageSrc+={js_string(chunk)};"
        (OUT / f"fa-session-install-chunk-{i}.eval.txt").write_text(expr, encoding="utf-8")
    final = "eval(window.__faScrapePageSrc); window.__faScrapePageSrc=undefined; ({installed: typeof window.__faScrapePage})"
    (OUT / "fa-session-install-chunk-final.eval.txt").write_text(final, encoding="utf-8")
    print(len(s), size)


if __name__ == "__main__":
    main()
