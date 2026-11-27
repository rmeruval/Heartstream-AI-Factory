#!/usr/bin/env python3
"""Claude-only entrypoint for the canonical user-story CSV writer.

Same behavior and arguments as scripts/ado_user_story_csv.py. The only differences:
  - GxP Impact accepts Yes, No, or Need Clarification (claude_gxp_validation.py).
  - `validate` calls .claude/scripts/validate-user-story-csv.py.

The shared writer is loaded from scripts/ and not modified. Cursor keeps calling
scripts/ado_user_story_csv.py.

Usage:
  python .claude/scripts/ado_user_story_csv.py write --json rows.json --out out.csv
  python .claude/scripts/ado_user_story_csv.py validate --csv out.csv
"""
from __future__ import annotations

import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SHARED = ROOT / "scripts"
for _p in (str(SHARED), str(HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import ado_user_story_csv_layout as _layout  # noqa: E402
import claude_gxp_validation as _gxp  # noqa: E402

_gxp.install(_layout)

_spec = importlib.util.spec_from_file_location("shared_ado_user_story_csv", SHARED / "ado_user_story_csv.py")
_shared = importlib.util.module_from_spec(_spec)
assert _spec and _spec.loader
_spec.loader.exec_module(_shared)

DEFAULT_RULEBOOK = _shared.DEFAULT_RULEBOOK
CLAUDE_VALIDATOR = HERE / "validate-user-story-csv.py"


def cmd_validate(args: argparse.Namespace) -> int:
    cmd = [sys.executable, str(CLAUDE_VALIDATOR), "--csv", args.csv, "--rulebook", args.rulebook]
    if args.report:
        cmd.extend(["--report", args.report])
    return subprocess.call(cmd)


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    w = sub.add_parser("write", help="Write CSV from row JSON using canonical layout writer")
    w.add_argument("--json", required=True)
    w.add_argument("--out", required=True)
    w.add_argument("--rulebook", default=str(DEFAULT_RULEBOOK))
    v = sub.add_parser("validate", help="Run full CSV validation (Claude validator)")
    v.add_argument("--csv", required=True)
    v.add_argument("--rulebook", default=str(DEFAULT_RULEBOOK))
    v.add_argument("--report")
    args = parser.parse_args()
    if args.command == "write":
        return _shared.cmd_write(args)
    return cmd_validate(args)


if __name__ == "__main__":
    sys.exit(main())
