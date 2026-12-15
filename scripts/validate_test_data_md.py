#!/usr/bin/env python3
"""Validate feature and case test-data markdown against the classifier JSON.

Exit 0 when the files match the JSON and the split rules hold.
Exit 2 when a case repeats a prerequisite field, two feature rows share a
share key, a modification value is in the feature file, or an optional field
is included.

  python scripts/validate_test_data_md.py --json <payload.json> --feature-dir <dir>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from write_test_data_md import validate_written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate test-data markdown")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--feature-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    payload = json.loads(args.json.read_text(encoding="utf-8"))
    errors = validate_written(payload, args.feature_dir)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 2
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
