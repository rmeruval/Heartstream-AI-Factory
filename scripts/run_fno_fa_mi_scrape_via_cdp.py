#!/usr/bin/env python3
"""Print JSON payload for one FA mi-scrape batch (for manual CDP paste)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "artifacts" / "intake" / ".pipeline"


def main() -> None:
    batch_id = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    expr = (OUT_DIR / f"fa-mi-scrape-batch-{batch_id}.eval.txt").read_text(encoding="utf-8")
    payload = {
        "method": "Runtime.evaluate",
        "params": {"expression": expr, "awaitPromise": True, "returnByValue": True},
    }
    out = ROOT / "artifacts" / "intake" / ".pipeline" / f"fa-mi-scrape-batch-{batch_id}.cdp.json"
    out.write_text(json.dumps(payload), encoding="utf-8")
    print(out, len(expr))


if __name__ == "__main__":
    main()
