#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
print(json.load((ROOT / "artifacts/intake/.pipeline/fa-scrape-expression.json").open(encoding="utf-8"))["expression"])
