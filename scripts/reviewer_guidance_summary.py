#!/usr/bin/env python3
"""Build one package-level Reviewer Guidance Summary from user-story rows JSON or working CSV."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from ado_user_story_csv_layout import (  # noqa: E402
    _FIT_GAP_RE,
    _guidance_bullets,
    consolidate_reviewer_guidance,
    normalize_fit_gap_classification,
    render_consolidated_reviewer_guidance_summary,
)


def _assessment_from_fit_gap_dict(raw: dict[str, Any]) -> dict[str, Any]:
    return {
        "classification": raw.get("classification") or raw.get("potential_classification"),
        "feasibility": raw.get("feasibility"),
        "clarification_required": raw.get("clarification_required"),
        "questions": raw.get("questions") or [],
    }


def assessments_from_rows_json(path: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    rows = payload if isinstance(payload, list) else payload.get("rows") or []
    out: list[dict[str, Any]] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        if str(row.get("Work Item Type") or "").strip() != "User Story":
            continue
        raw = row.get("fit_gap_assessment")
        if isinstance(raw, dict):
            out.append(_assessment_from_fit_gap_dict(raw))
    return out


def assessments_from_csv(path: Path) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if str(row.get("Work Item Type") or "").strip() != "User Story":
                continue
            parsed = _FIT_GAP_RE.search(row.get("Description") or "")
            if parsed is None:
                continue
            out.append(
                {
                    "classification": normalize_fit_gap_classification(
                        parsed.group("classification")
                    ),
                    "feasibility": parsed.group("feasibility"),
                    "clarification_required": parsed.group("clarification"),
                    "questions": _guidance_bullets(parsed.group("questions")),
                }
            )
    return out


def build_summary(
    *,
    rows_json: Path | None = None,
    csv_path: Path | None = None,
) -> tuple[dict[str, Any], str]:
    assessments: list[dict[str, Any]] = []
    if rows_json and rows_json.is_file():
        assessments = assessments_from_rows_json(rows_json)
    elif csv_path and csv_path.is_file():
        assessments = assessments_from_csv(csv_path)
    guidance = consolidate_reviewer_guidance(assessments)
    text = render_consolidated_reviewer_guidance_summary(guidance)
    return guidance, text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="User story rows JSON")
    parser.add_argument("--csv", type=Path, help="Working CSV (Fit-Gap in Description)")
    parser.add_argument("--out-md", type=Path, help="Optional artifact path")
    parser.add_argument("--quiet", action="store_true", help="Do not print summary to stdout")
    args = parser.parse_args(argv)
    if not args.json and not args.csv:
        print("FAIL: supply --json and/or --csv", file=sys.stderr)
        return 1
    _guidance, text = build_summary(rows_json=args.json, csv_path=args.csv)
    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        args.out_md.write_text(text, encoding="utf-8")
    if not args.quiet:
        print(text, end="" if text.endswith("\n") else "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
