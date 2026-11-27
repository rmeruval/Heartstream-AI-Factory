#!/usr/bin/env python3
"""List FA session URLs not yet in sessionStorage __faProcessMap (for MCP resume)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URLS = json.loads((ROOT / "artifacts/intake/.pipeline/fa-session-urls.json").read_text(encoding="utf-8"))


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: fa_scrape_missing_urls.py <keys.json array or file>", file=sys.stderr)
        return 2
    arg = sys.argv[1]
    p = Path(arg)
    keys = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else json.loads(arg)
    have = set(keys)
    missing = [u for u in URLS if u.split("mi=")[1] not in have]
    json.dump(missing, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
