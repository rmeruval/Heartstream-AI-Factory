#!/usr/bin/env python3
"""Single CDP script to scrape all FA menu items via mi= navigation."""
from __future__ import annotations

import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "artifacts" / "intake" / ".pipeline" / "fixed-assets-mi-candidates.json"
OUT = ROOT / "artifacts" / "intake" / ".pipeline" / "fa-mi-scrape-all.eval.txt"


if __name__ == "__main__":
    mod = runpy.run_path(str(ROOT / "scripts" / "build_fno_fa_mi_scrape_batches.py"))
    batch_expression = mod["batch_expression"]
    entries = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    expr = batch_expression(entries, 0, 0, len(entries))
    OUT.write_text(expr, encoding="utf-8")
    print(OUT, len(expr), "entries", len(entries))
