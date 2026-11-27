#!/usr/bin/env python3
"""Claude-only copy of scripts/validate-user-story-csv.py.

Identical rules and exit codes to the shared validator, except GxP Impact accepts
`Yes`, `No`, or `Need Clarification` (see claude_gxp_validation.py), and each
`Requires Validation` row must have its DQ-GXP-VAL row in the Open DQ register
when a register is checked.

The shared script and shared layout module are imported, not modified. Cursor keeps
calling `scripts/validate-user-story-csv.py`.

A blank GxP Impact with a `Pending question:` reason passes only when the Open DQ
register holds an open gxp_impact_decision row for that story (pending_findings).

Usage:
  python .claude/scripts/validate-user-story-csv.py --csv <csv> --report <json>

Exit 0 shape PASS and Open DQ gate exit 0 (COMPLETE). Exit 1 shape FAIL. Exit 2 BLOCKED.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SCRIPTS = ROOT / "scripts"
for _p in (str(SCRIPTS), str(HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import ado_user_story_csv_layout as _layout  # noqa: E402
import claude_gxp_validation as _gxp  # noqa: E402

_gxp.install(_layout)  # in-process only; the shared file is unchanged

from ado_user_story_csv_layout import validate_row_content, validate_structure  # noqa: E402
from open_dq_enforcement import (  # noqa: E402
    add_register_arguments,
    attach_open_dq_gate,
    register_paths,
    write_blocked,
)
from workflow_status_report import emit_workflow_status  # noqa: E402

DEFAULT_RULEBOOK = ROOT / "docs" / "intake" / "user-story-csv-rulebook.yaml"


def load_rulebook(path: Path) -> dict:
    if yaml is None:
        print("FAIL: PyYAML required (pip install pyyaml)", file=sys.stderr)
        sys.exit(1)
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        print("FAIL: rulebook root must be a mapping", file=sys.stderr)
        sys.exit(1)
    return data


def read_csv_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            return [], []
        headers = list(reader.fieldnames)
        rows = [{k: (v or "").strip() for k, v in row.items()} for row in reader]
    return headers, rows


def load_registers(explicit: str | None, no_require_register: bool) -> list[dict]:
    payloads: list[dict] = []
    for path in register_paths(explicit, no_require_register=no_require_register) or []:
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue  # the gate reports an unreadable register
        if isinstance(data, dict):
            payloads.append(data)
    return payloads


def validate(
    rulebook: dict,
    headers: list[str],
    rows: list[dict[str, str]],
    registers: list[dict] | None = None,
) -> dict:
    findings: list[str] = []
    critical = 0

    expected_cols = rulebook.get("csv", {}).get("column_order", [])
    if headers != expected_cols:
        findings.append(f"header mismatch: expected {expected_cols!r}, got {headers!r}")
        critical += 1

    allowed_types = set(rulebook.get("work_item_types", {}).get("allowed", []))

    struct_f, struct_c = validate_structure(rulebook, rows, row_offset=2)
    findings.extend(struct_f)
    critical += struct_c

    content_f, content_c = validate_row_content(rulebook, rows, row_offset=2)
    findings.extend(content_f)
    critical += content_c

    pending_f = _gxp.pending_findings(rows, registers or [], row_offset=2)
    findings.extend(pending_f)
    critical += len(pending_f)

    if registers:
        reg_f = _gxp.register_findings(rows, registers, row_offset=2)
        findings.extend(reg_f)
        critical += len(reg_f)

    for idx, row in enumerate(rows, start=2):
        wit = row.get("Work Item Type", "")
        if not wit:
            continue
        if wit not in allowed_types:
            findings.append(f"row {idx}: disallowed Work Item Type '{wit}'")
            critical += 1

        task_type = row.get("Task Type1", "")
        allowed_task = rulebook.get("task_type1", {}).get("allowed_values", [])
        if task_type and task_type not in allowed_task:
            findings.append(f"row {idx}: Task Type1 '{task_type}' not in allowed list")

        for col in rulebook.get("workshop_governance_columns", {}).get("columns", []):
            val = row.get(col, "")
            if val and val not in rulebook.get("workshop_governance_columns", {}).get(
                "yes_no_values", ["Yes", ""]
            ):
                findings.append(f"row {idx}: column '{col}' must be Yes or empty, got '{val}'")

    extra_cols = set(headers) - set(expected_cols)
    if extra_cols:
        findings.append(f"unexpected columns: {sorted(extra_cols)}")
        critical += 1

    warnings = [f for f in findings if "should use" in f]
    errors = [f for f in findings if f not in warnings]
    if critical > 0 or errors:
        status = "FAIL"
    elif warnings:
        status = "PASS_WITH_WARNINGS"
    else:
        status = "PASS"

    return {
        "status": status,
        "critical": critical,
        "findings": findings,
        "row_count": len(rows),
        "rulebook_id": rulebook.get("rulebook_id"),
        "gxp_allowed_values": list(_gxp.ALLOWED),
        "validator": ".claude/scripts/validate-user-story-csv.py",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True, help="Generated user story CSV to validate")
    parser.add_argument("--rulebook", default=str(DEFAULT_RULEBOOK))
    parser.add_argument("--report", help="Optional JSON report path")
    add_register_arguments(parser)
    args = parser.parse_args()

    csv_path = Path(args.csv).resolve()
    rulebook_path = Path(args.rulebook).resolve()
    if not rulebook_path.is_file():
        print(f"FAIL: rulebook not found: {rulebook_path}", file=sys.stderr)
        return 1
    if not csv_path.is_file():
        print(f"FAIL: csv not found: {csv_path}", file=sys.stderr)
        return 1

    rulebook = load_rulebook(rulebook_path)
    headers, rows = read_csv_rows(csv_path)
    registers = load_registers(args.register, args.no_require_register)
    result = validate(rulebook, headers, rows, registers)
    result["csv"] = str(csv_path)
    result["rulebook"] = str(rulebook_path)
    code = attach_open_dq_gate(
        result,
        register=args.register,
        no_require_register=args.no_require_register,
    )

    if args.report:
        out = Path(args.report)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(json.dumps(result, indent=2))
    if code == 2:
        write_blocked(result)
    else:
        emit_workflow_status(result)
    return code


if __name__ == "__main__":
    sys.exit(main())
