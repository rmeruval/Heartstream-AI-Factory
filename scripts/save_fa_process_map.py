#!/usr/bin/env python3
"""Write FA process map JSON from stdin or file."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "artifacts" / "intake" / "2026-10-30-fno-fixed-assets-process-map.json"


def main() -> None:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    raw = src.read_text(encoding="utf-8") if src else sys.stdin.read()
    data = json.loads(raw)
    if not isinstance(data, list):
        raise SystemExit("Expected JSON array")
    DEFAULT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    mism = sum(1 for r in data if r.get("miMatch") is False)
    err = sum(1 for r in data if r.get("error"))
    print(f"Wrote {DEFAULT} rows={len(data)} miMismatch={mism} errors={err}")


if __name__ == "__main__":
    main()
