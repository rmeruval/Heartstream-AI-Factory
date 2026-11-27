#!/usr/bin/env python3
"""Write the clarification history and acceptance-criterion coverage matrix.

The report lists each Open DQ question, the operator response, and the test-case
titles written for that locator. It also lists each AC token and the cases that
validate it. It does not answer or waive a row.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

_AC_CASE = re.compile(r"\b(AC\d+)\.(\d+)\b")


def _load_items(path: Path | None) -> list[dict[str, Any]]:
    if path is None or not path.is_file():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, dict) and isinstance(payload.get("items"), list):
        return [item for item in payload["items"] if isinstance(item, dict)]
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]
    return []


def _load_payload(path: Path | None) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if path is None or not path.is_file():
        return [], []
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, list):
        return [case for case in payload if isinstance(case, dict)], []
    if not isinstance(payload, dict):
        return [], []
    cases = payload.get("cases") if isinstance(payload.get("cases"), list) else []
    gaps = payload.get("gaps") if isinstance(payload.get("gaps"), list) else []
    return (
        [case for case in cases if isinstance(case, dict)],
        [gap for gap in gaps if isinstance(gap, dict)],
    )


def _load_cases(path: Path | None) -> list[dict[str, Any]]:
    cases, _gaps = _load_payload(path)
    return cases


def _titles_for_item(item: dict[str, Any], cases: list[dict[str, Any]]) -> list[str]:
    explicit = item.get("resulting_test_case_ids") or []
    if isinstance(explicit, list) and explicit:
        return [str(value) for value in explicit if str(value).strip()]
    locator = str(item.get("source_locator") or "").strip()
    if not locator:
        return []
    titles: list[str] = []
    for case in cases:
        case_locator = str(case.get("source_locator") or "")
        if locator and locator in case_locator:
            title = str(case.get("test_case_title") or case.get("title") or "").strip()
            if title:
                titles.append(title)
    return titles


def _coverage_rows(cases: list[dict[str, Any]]) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    for case in cases:
        story = str(case.get("user_story_id") or case.get("source_story_title") or "").strip()
        title = str(case.get("test_case_title") or case.get("title") or "").strip()
        path = str(case.get("path_type") or "").strip()
        ac_ids = [str(token).strip() for token in (case.get("ac_ids") or []) if str(token).strip()]
        if not ac_ids:
            blob = " ".join(
                str(case.get(key) or "")
                for key in ("test_case_id", "trace_token", "description", "test_case_description", "test_case_title")
            )
            match = _AC_CASE.search(blob)
            if match:
                ac_ids = [match.group(1)]
        if not ac_ids:
            ac_ids = [""]
        for ac_id in ac_ids:
            rows.append((story, ac_id, path, title))
    return rows


def render_report(
    items: list[dict[str, Any]],
    cases: list[dict[str, Any]],
    gaps: list[dict[str, Any]] | None = None,
) -> str:
    lines = ["# Clarification and coverage", ""]
    lines.append("## Questions")
    lines.append("")
    if not items:
        lines.append("No Open DQ rows.")
        lines.append("")
    for item in items:
        lines.append(f"### {item.get('id') or 'DQ'}")
        lines.append("")
        lines.append(f"Question: {item.get('question') or ''}")
        lines.append("")
        response = item.get("answer")
        lines.append(f"Response: {'' if response is None else response}")
        lines.append("")
        lines.append(f"Status: {item.get('status') or ''}")
        lines.append("")
        titles = _titles_for_item(item, cases)
        shown = ", ".join(titles) if titles else "(none yet)"
        lines.append(f"Test cases: {shown}")
        lines.append("")
    lines.append("## Requirement Gaps")
    lines.append("")
    lines.append("| Gap ID | Category | Description | Impact | Information Required | Status |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    if not gaps:
        lines.append("| | | | | | |")
    for gap in gaps or []:
        lines.append(
            "| {gap_id} | {category} | {description} | {impact} | {information_required} | {status} |".format(
                gap_id=gap.get("gap_id") or "",
                category=gap.get("category") or "",
                description=gap.get("description") or "",
                impact=gap.get("impact") or "",
                information_required=gap.get("information_required") or "",
                status=gap.get("status") or "",
            )
        )
    lines.append("")
    lines.append("## Scope Clarifications")
    lines.append("")
    if not gaps:
        lines.append("No scope clarifications.")
        lines.append("")
    for gap in gaps or []:
        lines.append(f"- {gap.get('gap_id') or 'GAP'}: {gap.get('question') or gap.get('information_required') or ''}")
    lines.append("")
    lines.append("## Coverage")
    lines.append("")
    lines.append("| User story | Acceptance criterion | Path | Test case |")
    lines.append("| --- | --- | --- | --- |")
    coverage = _coverage_rows(cases)
    if not coverage:
        lines.append("| | | | |")
    for story, ac_id, path, title in coverage:
        lines.append(f"| {story} | {ac_id} | {path} | {title} |")
    lines.append("")
    return "\n".join(lines)


def write_report(register: Path | None, rows_json: Path | None, out: Path) -> Path:
    _cases, gaps = _load_payload(rows_json)
    text = render_report(_load_items(register), _cases, gaps)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the MSD clarification and coverage report.")
    parser.add_argument("--register", type=Path, default=None)
    parser.add_argument("--rows-json", type=Path, default=None)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    path = write_report(args.register, args.rows_json, args.out)
    print(json.dumps({"wrote": str(path)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
