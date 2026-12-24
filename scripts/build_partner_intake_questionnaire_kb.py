#!/usr/bin/env python3
"""Extract the partner intake questionnaire workbook into docs/intake/questionnaire.

Usage:
  python scripts/build_partner_intake_questionnaire_kb.py
  python scripts/build_partner_intake_questionnaire_kb.py --workbook PATH

The Excel file stays the source of truth. A test-case run reads the JSON.
Replacing the workbook requires this rebuild. Two workbooks in the folder exit 2.
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from partner_intake_questionnaire_kb import (  # noqa: E402
    CATALOG_NAME,
    DEFAULT_DIR,
    DEFAULT_OUT,
    DICTIONARY_PATH,
    KB_JSON,
    KB_MD,
    apply_resolutions,
    find_workbook,
    resolutions_path,
    sha256_file,
)

PIPELINE = ROOT / "artifacts" / "intake" / ".pipeline" / "partner-intake-questionnaire"


def _cell(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def scan_workbook(workbook: Path) -> int:
    """Convert each sheet to CSV and run intake-safety before the workbook is read."""
    PIPELINE.mkdir(parents=True, exist_ok=True)
    book = load_workbook(workbook, data_only=True, read_only=True)
    paths: list[Path] = []
    for name in book.sheetnames:
        safe = "".join(ch if ch.isalnum() or ch in " ._-" else "_" for ch in name)
        path = PIPELINE / f"{safe}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            for row in book[name].iter_rows(values_only=True):
                writer.writerow(["" if value is None else str(value) for value in row])
        paths.append(path)
    book.close()
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "intake-safety-scan.py"), *[str(path) for path in paths]],
        capture_output=True,
        text=True,
        check=False,
    )
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return int(result.returncode)


def _sheet_rows(book: Any, name: str) -> list[list[str]]:
    if name not in book.sheetnames:
        raise SystemExit(f"Workbook is missing sheet {name}")
    rows: list[list[str]] = []
    for row in book[name].iter_rows(values_only=True):
        rows.append([_cell(value) for value in row])
    return rows


def _readme(rows: list[list[str]]) -> dict[str, str]:
    data = {"title": rows[0][0] if rows and rows[0] else ""}
    for row in rows[1:]:
        if len(row) >= 2 and row[0]:
            data[row[0]] = row[1]
    return data


def _questions(rows: list[list[str]]) -> list[dict[str, str]]:
    questions: list[dict[str, str]] = []
    for row in rows[1:]:
        if len(row) < 12 or not row[1]:
            continue
        questions.append(
            {
                "section": row[0],
                "id": row[1],
                "label": row[2],
                "label_length": row[3],
                "type": row[4],
                "options": row[5],
                "required": row[6],
                "required_when": row[7],
                "shown_when": row[8],
                "help_text": row[9],
                "validation": row[10],
                "d365_field": row[11],
                "sheet": "Questions",
            }
        )
    return questions


def _rules(rows: list[list[str]]) -> list[dict[str, str]]:
    rules: list[dict[str, str]] = []
    for row in rows[1:]:
        if len(row) < 6 or not row[0]:
            continue
        rules.append(
            {
                "number": row[0],
                "rule_type": row[1],
                "condition": row[2],
                "effect": row[3],
                "questions": row[4],
                "ado": row[5],
                "sheet": "Rules",
            }
        )
    return rules


def _picklists(rows: list[list[str]]) -> list[dict[str, str]]:
    values: list[dict[str, str]] = []
    for row in rows[1:]:
        if len(row) < 5 or not row[0]:
            continue
        values.append(
            {
                "question": row[0],
                "label": row[1],
                "parent_value": row[2],
                "order": row[3],
                "option_value": row[4],
                "length": row[5] if len(row) > 5 else "",
                "sheet": "Picklists",
            }
        )
    return values


def _open_items(rows: list[list[str]]) -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    for row in rows[1:]:
        if len(row) < 2 or not row[0]:
            continue
        items.append(
            {
                "item": row[0],
                "question": row[1],
                "proposed": row[2] if len(row) > 2 else "",
                "owner": row[3] if len(row) > 3 else "",
                "ado": row[4] if len(row) > 4 else "",
                "sheet": "Open Items",
            }
        )
    return items


def _dictionary_conflicts(questions: list[dict[str, str]]) -> list[dict[str, str]]:
    """Record disagreements with the CRM Case dictionary. Do not pick a side."""
    if not DICTIONARY_PATH.is_file():
        return []
    book = load_workbook(DICTIONARY_PATH, data_only=True, read_only=True)
    if "17.Case (Incident)" not in book.sheetnames:
        book.close()
        return []
    dictionary: dict[str, dict[str, str]] = {}
    rows = list(book["17.Case (Incident)"].iter_rows(values_only=True))
    book.close()
    for row in rows[6:]:
        values = [_cell(value) for value in row]
        if len(values) < 10:
            continue
        label = values[1]
        if not label:
            continue
        dictionary[label.lower()] = {
            "b2b": values[1],
            "display": values[2],
            "logical": values[3],
            "description": values[4],
            "mandatory": values[5],
            "data_type": values[6],
            "additional": values[7],
            "validations": values[9],
        }
    conflicts: list[dict[str, str]] = []
    by_id = {row["id"]: row for row in questions}

    brief = dictionary.get("brief summary")
    q10 = by_id.get("Q10")
    if brief and q10 and "150" in (q10.get("validation") or "") and "200" in (brief.get("description") or ""):
        conflicts.append(
            {
                "id": "QC-001",
                "topic": "Brief summary length",
                "statement": (
                    "Questionnaire Q10 validation is 'Maximum 150 characters'. "
                    "Dictionary Case row Brief summary description says 'Maximum 200 characters' "
                    "and Additional Data says 'Max length: 150'."
                ),
                "disposition": "BLOCKED_CONFLICT",
            }
        )

    serial = dictionary.get("device serial number")
    q05 = by_id.get("Q05")
    if serial and q05 and "lookup" in (serial.get("data_type") or "").lower() and "long text" in (q05.get("type") or "").lower():
        conflicts.append(
            {
                "id": "QC-002",
                "topic": "Device serial number control",
                "statement": (
                    "Questionnaire Q05 is Long text, one serial number per line. "
                    "Dictionary Case row Device Serial Number is a Lookup to Install Base."
                ),
                "disposition": "BLOCKED_CONFLICT",
            }
        )

    partner = dictionary.get("your reference (service case / ticket no.)")
    q03 = by_id.get("Q03")
    if partner and q03 and q03.get("required") == "C" and "non mandatory" in (partner.get("validations") or "").lower():
        conflicts.append(
            {
                "id": "QC-003",
                "topic": "Partner reference mandatory",
                "statement": (
                    "Questionnaire Q03 is conditionally required when Q01 = Incident / Corrective Maintenance. "
                    "Dictionary Case row Your reference says Non Mandatory in Dynamics CRM but editable."
                ),
                "disposition": "BLOCKED_CONFLICT",
            }
        )

    age = dictionary.get("patient age band")
    q47a = by_id.get("Q47a")
    if age and q47a and "to be confirmed" in (q47a.get("options") or "").lower() and "child" in (age.get("additional") or "").lower():
        conflicts.append(
            {
                "id": "QC-004",
                "topic": "Patient age band and sex lists",
                "statement": (
                    "Questionnaire Q47a and Q47b say the Veeva Age Category and Patient's Sex values "
                    "are to be confirmed. Dictionary Case rows Patient age band and Patient sex list "
                    "Child(Under 18), Adult, Older Adult (65+), Unknown and Male, Female, Unknown."
                ),
                "disposition": "BLOCKED_CONFLICT",
            }
        )

    additional_ids = ("Q18", "Q35", "Q36", "Q41", "Q43", "Q44", "Q45", "Q50")
    dedicated = []
    for qid in additional_ids:
        question = by_id.get(qid)
        if not question:
            continue
        label = (question.get("label") or "").lower()
        match = dictionary.get(label)
        if match and match.get("logical") and "additional details" in (question.get("d365_field") or "").lower():
            dedicated.append(f"{qid} dictionary logical name {match['logical']}")
    if dedicated:
        conflicts.append(
            {
                "id": "QC-005",
                "topic": "Additional Details storage",
                "statement": (
                    "Questionnaire rule 25 stores Q18, Q35, Q36, Q41, Q43, Q44, Q45 and Q50 as "
                    "labelled lines in one Additional Details field. The dictionary Case sheet "
                    "gives dedicated fields for those questions: " + "; ".join(dedicated) + "."
                ),
                "disposition": "BLOCKED_CONFLICT",
            }
        )
    return conflicts


def _markdown(kb: dict[str, Any]) -> str:
    lines = [
        "# Partner intake questionnaire build rules",
        "",
        f"Source: `{kb.get('source_path')}`",
        f"Status: {kb.get('document_status')}",
        f"SHA-256: `{kb.get('source_sha256')}`",
        "",
        str(kb.get("purpose") or ""),
        "",
        str(kb.get("scope") or ""),
        "",
        str(kb.get("out_of_scope") or ""),
        "",
        "## Questions",
        "",
    ]
    for row in kb.get("questions") or []:
        lines.append(
            f"- {row.get('id')} {row.get('label')} — required {row.get('required')}; "
            f"shown when {row.get('shown_when')}; D365 {row.get('d365_field')}"
        )
    lines.extend(["", "## Rules", ""])
    for row in kb.get("rules") or []:
        lines.append(f"- Rule {row.get('number')} ({row.get('rule_type')}): {row.get('effect')}")
    lines.extend(["", "## Open items", ""])
    for row in kb.get("open_items") or []:
        lines.append(f"- {row.get('item')}: {row.get('question')}")
    lines.extend(["", "## Conflicts", ""])
    conflicts = kb.get("conflicts") or []
    if not conflicts:
        lines.append("- None recorded.")
    for row in conflicts:
        disposition = row.get("disposition") or "BLOCKED_CONFLICT"
        lines.append(
            f"- {row.get('id')} [{disposition}] {row.get('topic')}: {row.get('statement')}"
        )
        if row.get("governing_fact"):
            lines.append(f"  Governing fact: {row.get('governing_fact')}")
        if row.get("note"):
            lines.append(f"  Note: {row.get('note')}")
    lines.append("")
    return "\n".join(lines)


def build(workbook: Path, out_dir: Path, *, scan: bool = True) -> dict[str, Any]:
    if scan:
        code = scan_workbook(workbook)
        if code != 0:
            raise SystemExit(code)
    book = load_workbook(workbook, data_only=True, read_only=True)
    readme = _readme(_sheet_rows(book, "Read Me"))
    questions = _questions(_sheet_rows(book, "Questions"))
    rules = _rules(_sheet_rows(book, "Rules"))
    picklists = _picklists(_sheet_rows(book, "Picklists"))
    open_items = _open_items(_sheet_rows(book, "Open Items"))
    book.close()
    kb = {
        "schema_version": "1.0",
        "source_path": str(workbook.relative_to(ROOT)).replace("\\", "/"),
        "source_sha256": sha256_file(workbook),
        "document_status": "DRAFT",
        "title": readme.get("title") or "",
        "purpose": readme.get("Purpose") or "",
        "ado_system_of_record": readme.get("Status") or "",
        "scope": readme.get("Scope") or "",
        "out_of_scope": readme.get("Out of scope (covered by ADO stories)") or "",
        "questions": questions,
        "rules": rules,
        "picklists": picklists,
        "open_items": open_items,
        "conflicts": _dictionary_conflicts(questions),
    }
    kb = apply_resolutions(kb, out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / KB_JSON).write_text(json.dumps(kb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / KB_MD).write_text(_markdown(kb), encoding="utf-8")
    resolutions = resolutions_path(out_dir)
    catalog = {
        "schema_version": "1.0",
        "application": "CRM",
        "source_path": kb["source_path"],
        "source_sha256": kb["source_sha256"],
        "resolutions_sha256": sha256_file(resolutions) if resolutions.is_file() else "",
        "document_status": "DRAFT",
        "knowledge_base": KB_JSON,
        "human_copy": KB_MD,
    }
    (out_dir / CATALOG_NAME).write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    return kb


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path)
    parser.add_argument("--folder", type=Path, default=DEFAULT_DIR)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)
    workbook = args.workbook or find_workbook(args.folder)
    if workbook is None or not workbook.is_file():
        print("Partner intake questionnaire workbook is missing.", file=sys.stderr)
        return 2
    kb = build(workbook, args.out)
    print(
        json.dumps(
            {
                "questions": len(kb["questions"]),
                "rules": len(kb["rules"]),
                "picklists": len(kb["picklists"]),
                "open_items": len(kb["open_items"]),
                "conflicts": len(kb["conflicts"]),
                "out": str(args.out),
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
