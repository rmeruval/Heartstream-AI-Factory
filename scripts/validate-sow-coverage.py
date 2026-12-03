#!/usr/bin/env python3
"""Validate that every feature-catalog topic is a story set or an explicit exclusion.

Usage:
  python scripts/validate-sow-coverage.py \\
    --sow artifacts/intake/.pipeline/<date>-feature-bpm.json \\
    --ledger artifacts/intake/user_stories/<date>-sow-coverage-ledger.json \\
    --json artifacts/intake/user_stories/<date>-user-story-rows.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from tool_paths import asset  # noqa: E402

SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from open_dq_enforcement import add_register_arguments, attach_open_dq_gate, write_blocked  # noqa: E402
from workflow_status_report import emit_workflow_status  # noqa: E402
from sow_coverage import (  # noqa: E402
    DEFAULT_AFFINITY_MARGIN,
    DEFAULT_AFFINITY_MIN_OTHER,
    ledger_rows,
    load_json,
    sow_rows,
    validate_sow_coverage,
)


def _affinity_thresholds() -> tuple[float, float]:
    config_path = asset("config.yaml")
    margin = DEFAULT_AFFINITY_MARGIN
    minimum = DEFAULT_AFFINITY_MIN_OTHER
    if not config_path.is_file():
        return margin, minimum
    try:
        import yaml
    except ImportError:
        return margin, minimum
    data = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    block = ((data.get("work_item_mapping") or {}).get("sow_affinity") or {})
    if not isinstance(block, dict):
        return margin, minimum
    try:
        margin = float(block.get("winner_margin", margin))
        minimum = float(block.get("min_other_score", minimum))
    except (TypeError, ValueError):
        return DEFAULT_AFFINITY_MARGIN, DEFAULT_AFFINITY_MIN_OTHER
    return margin, minimum


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sow", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    add_register_arguments(parser)
    args = parser.parse_args()

    for label, path in (("SOW", args.sow), ("ledger", args.ledger), ("rows JSON", args.json)):
        if not path.is_file():
            print(f"FAIL: {label} not found: {path}", file=sys.stderr)
            sys.exit(1)

    sow_document = load_json(args.sow)
    if not isinstance(sow_document, dict):
        print("FAIL: SOW JSON must be an object", file=sys.stderr)
        sys.exit(1)
    story_document = load_json(args.json)
    if not isinstance(story_document, list):
        print("FAIL: rows JSON must be a list", file=sys.stderr)
        sys.exit(1)

    margin, minimum = _affinity_thresholds()
    findings, critical = validate_sow_coverage(
        sow_rows(sow_document),
        ledger_rows(load_json(args.ledger)),
        story_document,
        affinity_margin=margin,
        affinity_min_other=minimum,
    )
    report = {
        "status": "PASS" if critical == 0 else "FAIL",
        "sow_row_count": len(sow_rows(sow_document)),
        "finding_count": len(findings),
        "critical_count": critical,
        "findings": findings,
        "sow": str(args.sow),
        "ledger": str(args.ledger),
        "rows_json": str(args.json),
    }
    code = attach_open_dq_gate(
        report,
        register=args.register,
        no_require_register=args.no_require_register,
    )
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    if critical:
        for finding in findings:
            print(f"FAIL: {finding}", file=sys.stderr)
    if code == 2:
        write_blocked(report)
        sys.exit(2)
    emit_workflow_status(report)
    if code == 1:
        sys.exit(1)

    print(f"PASS: {report['sow_row_count']} SOW topic(s) covered")
    sys.exit(0)


if __name__ == "__main__":
    main()
