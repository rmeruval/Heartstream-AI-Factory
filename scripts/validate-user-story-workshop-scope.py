#!/usr/bin/env python3
"""Validate User Story rows against workshop prerequisite knowledge base.

Usage:
  python scripts/validate-user-story-workshop-scope.py \\
    --json artifacts/intake/user_stories/<date>-user-story-rows.json \\
    --knowledge-base artifacts/intake/user_stories/<date>-workshop-prerequisite-knowledge-base.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from open_dq_enforcement import add_register_arguments, attach_open_dq_gate, write_blocked  # noqa: E402
from workflow_status_report import emit_workflow_status  # noqa: E402
from workshop_prerequisite_scope import (  # noqa: E402
    load_knowledge_base,
    validate_user_story_rows,
)


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--knowledge-base", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    parser.add_argument(
        "--require-mom",
        action="store_true",
        help=(
            "Require mom_source_path and mom_support on each User Story. "
            "corroborated also requires mom_locator and mom_excerpt. "
            "silent forbids those two fields."
        ),
    )
    parser.add_argument(
        "--require-excerpts",
        action="store_true",
        help="Require transcript_excerpt, and mom_excerpt when corroborated, to be spans of the source files",
    )
    parser.add_argument(
        "--transcript",
        type=Path,
        help="Normalized transcript text used to verify transcript_excerpt",
    )
    parser.add_argument(
        "--mom",
        type=Path,
        action="append",
        default=[],
        help="Normalized MoM text used to verify mom_excerpt. Repeat for multiple files.",
    )
    parser.add_argument(
        "--prerequisite",
        type=Path,
        action="append",
        default=[],
        help=(
            "Normalized prerequisite or pre-read text. When it lists process steps, "
            "the knowledge base must include in_scope_modules. Repeat for multiple files."
        ),
    )
    add_register_arguments(parser)
    args = parser.parse_args()

    if not args.json.is_file():
        print(f"FAIL: rows JSON not found: {args.json}", file=sys.stderr)
        sys.exit(1)
    if not args.knowledge_base.is_file():
        print(f"FAIL: knowledge base not found: {args.knowledge_base}", file=sys.stderr)
        sys.exit(1)

    rows = json.loads(args.json.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        print("FAIL: rows JSON must be a list", file=sys.stderr)
        sys.exit(1)

    transcript_text: str | None = None
    if args.transcript is not None:
        if not args.transcript.is_file():
            print(f"FAIL: transcript text not found: {args.transcript}", file=sys.stderr)
            sys.exit(1)
        transcript_text = _read_text(args.transcript)

    mom_parts: list[str] = []
    for mom_path in args.mom:
        if not mom_path.is_file():
            print(f"FAIL: MoM text not found: {mom_path}", file=sys.stderr)
            sys.exit(1)
        mom_parts.append(_read_text(mom_path))
    mom_text = "\n".join(mom_parts) if mom_parts else None

    prerequisite_parts: list[str] = []
    for prerequisite_path in args.prerequisite:
        if not prerequisite_path.is_file():
            print(f"FAIL: prerequisite text not found: {prerequisite_path}", file=sys.stderr)
            sys.exit(1)
        prerequisite_parts.append(_read_text(prerequisite_path))
    prerequisite_text = "\n".join(prerequisite_parts) if prerequisite_parts else None

    kb = load_knowledge_base(args.knowledge_base)
    findings, critical = validate_user_story_rows(
        rows,
        kb,
        require_mom_fields=args.require_mom,
        require_excerpts=args.require_excerpts,
        transcript_text=transcript_text,
        mom_text=mom_text,
        prerequisite_text=prerequisite_text,
    )
    story_count = sum(
        1 for r in rows if isinstance(r, dict) and r.get("Work Item Type") == "User Story"
    )

    report = {
        "status": "PASS" if critical == 0 else "FAIL",
        "user_story_count": story_count,
        "finding_count": len(findings),
        "critical_count": critical,
        "findings": findings,
        "knowledge_base": str(args.knowledge_base),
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
        for f in findings:
            print(f"FAIL: {f}", file=sys.stderr)
    if code == 2:
        write_blocked(report)
        sys.exit(2)
    emit_workflow_status(report)
    if code == 1:
        sys.exit(1)

    print(f"PASS: {story_count} User Story row(s) aligned with prerequisite scope")
    sys.exit(0)


if __name__ == "__main__":
    main()
