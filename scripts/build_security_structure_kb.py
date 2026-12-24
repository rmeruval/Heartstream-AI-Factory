#!/usr/bin/env python3
"""Extract the CRM Security Structure Design workbook into docs/intake/security.

Usage:
  python scripts/build_security_structure_kb.py
  python scripts/build_security_structure_kb.py --workbook "inputs/design/CRM/SEC/UST-SP-HS - Security Structure Design - Draft.xlsx"

The Excel file stays the source of truth. Only visible sheets are read.
A hidden sheet is not a source. A test-case run reads the JSON.
Replacing the workbook requires this rebuild. Two workbooks in the folder exit 2.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from security_structure_kb import (  # noqa: E402
    CATALOG_NAME,
    DEFAULT_OUT,
    DEFAULT_SEC_DIR,
    KB_JSON,
    KB_MD,
    KB_SCHEMA_VERSION,
    PERSONA_ALIASES,
    VISIBLE_SHEETS,
    find_workbook,
    match_personas,
    sha256_file,
)

V2_PRIVS = ("create", "read", "write", "delete", "assign", "share")

V2_MATRIX_ROLES = (
    ("Strategic Account Manager", 2),
    ("District Manager", 8),
    ("Inside Sales Representative", 14),
    ("Sales Leader", 20),
    ("NA Sales Read", 26),
    ("EMEAI Sales Read", 32),
    ("Customer Service User", 38),
    ("Customer Service Manager", 44),
    ("Marketing User", 50),
    ("CRM Administrator", 56),
)

# Visible v2 matrix groups these personas on one column set.
V2_ROLE_COPIES = {
    "Sales Leader": ("Commercial Operations",),
    "District Manager": ("Partner Account Manager",),
    "Customer Service User": ("Service Representative",),
    "Customer Service Manager": ("Service Manager",),
    "Marketing User": ("Marketing Manager",),
}

_UNSETTLED = re.compile(r"\b(tbc|tbd|assumed|to be defined|to confirm|proposed)\b", re.I)


def _cell(value: Any) -> str:
    if value is None:
        return ""
    return str(value).replace("\xa0", " ").strip()


def _sheet_is_visible(workbook, name: str) -> bool:
    if name not in workbook.sheetnames:
        return False
    state = str(getattr(workbook[name], "sheet_state", "visible") or "visible")
    return state == "visible"


def _visible_sheet_names(workbook) -> list[str]:
    return [name for name in workbook.sheetnames if _sheet_is_visible(workbook, name)]


def _hidden_sheet_names(workbook) -> list[str]:
    return [name for name in workbook.sheetnames if not _sheet_is_visible(workbook, name)]


def _sheet_rows(workbook, name: str) -> list[list[str]]:
    if name not in VISIBLE_SHEETS or not _sheet_is_visible(workbook, name):
        return []
    sheet = workbook[name]
    rows: list[list[str]] = []
    for row in sheet.iter_rows(values_only=True):
        rows.append([_cell(value) for value in row])
    return rows


def _personas_v2(rows: list[list[str]]) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    header_at = None
    for index, row in enumerate(rows):
        if row and row[0] == "Sr No":
            header_at = index
            break
    if header_at is None:
        return found
    for row in rows[header_at + 1 :]:
        if len(row) < 3 or not row[0].isdigit():
            continue
        for persona in _canonical_personas(row[1]):
            found.append(
                {
                    "persona": persona,
                    "raw_persona": row[1],
                    "security_role": row[2],
                    "department": row[3] if len(row) > 3 else "",
                    "placement": row[4] if len(row) > 4 else "",
                    "access_scope": row[5] if len(row) > 5 else "",
                    "sheet": "v2 Personas",
                }
            )
    return found


def _canonical_personas(raw: str) -> list[str]:
    text = re.sub(r"\s+", " ", raw or "").strip()
    found = match_personas(text)
    if found:
        return found
    return [text] if text else []


def _persona_records(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    names: list[str] = []
    by_name: dict[str, dict[str, str]] = {}
    for row in rows:
        if row["persona"] not in names:
            names.append(row["persona"])
        by_name.setdefault(row["persona"], row)
    records: list[dict[str, Any]] = []
    for name in names:
        row = by_name[name]
        role = row.get("security_role") or ""
        records.append(
            {
                "persona": name,
                "aliases": list(PERSONA_ALIASES.get(name, (name.lower(),))),
                "raw_persona": row.get("raw_persona") or "",
                "security_role": role,
                "department": row.get("department") or "",
                "placement": row.get("placement") or "",
                "access_scope": row.get("access_scope") or "",
                "sheet": row.get("sheet") or "v2 Personas",
                "v2_raw_persona": row.get("raw_persona") or "",
                "v2_security_role": role,
                "v2_department": row.get("department") or "",
                "v2_placement": row.get("placement") or "",
                "v2_access_scope": row.get("access_scope") or "",
                "role_conflict": False,
                "unsettled": bool(
                    _UNSETTLED.search(
                        " ".join(
                            str(row.get(key) or "")
                            for key in ("raw_persona", "security_role", "placement", "access_scope")
                        )
                    )
                ),
            }
        )
    return records


def _matrix_privileges(rows: list[list[str]]) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    notes_index = None
    header_row = 3
    data_start = 5
    if rows and header_row < len(rows):
        for index, cell in enumerate(rows[header_row]):
            if cell.lower() == "notes":
                notes_index = index
    for row in rows[data_start:]:
        if len(row) < 2 or not row[1]:
            continue
        entity = row[1]
        module = row[0]
        notes = row[notes_index] if notes_index is not None and notes_index < len(row) else ""
        unsettled = ""
        if entity.lower() == "return order":
            unsettled = "Return Order privilege cells are blank or misaligned on the v2 matrix."
        elif _UNSETTLED.search(notes):
            unsettled = notes
        for persona, start in V2_MATRIX_ROLES:
            record = {
                "version": "v2",
                "sheet": "v2 Security Matrix",
                "module": module,
                "entity": entity,
                "persona": persona,
                "notes": notes,
                "unsettled": unsettled,
            }
            for offset, privilege in enumerate(V2_PRIVS):
                index = start + offset
                record[privilege] = row[index] if index < len(row) else ""
            copies = [persona]
            copies.extend(V2_ROLE_COPIES.get(persona, ()))
            for copy_name in copies:
                item = dict(record)
                item["persona"] = copy_name
                found.append(item)
    return found


def _entities(rows: list[list[str]]) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    if not rows:
        return found
    for row in rows[1:]:
        if not row or not row[0]:
            continue
        found.append(
            {
                "entity": row[0],
                "plural": row[1] if len(row) > 1 else "",
                "description": row[2] if len(row) > 2 else "",
                "sheet": "Entities",
            }
        )
    return found


def _business_units(rows: list[list[str]]) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    header_at = None
    for index, row in enumerate(rows):
        if row and row[0] == "Level":
            header_at = index
            break
    if header_at is None:
        return found
    for row in rows[header_at + 1 :]:
        if len(row) < 2 or not row[1]:
            continue
        found.append(
            {
                "level": row[0],
                "name": row[1],
                "parent": row[2] if len(row) > 2 else "",
                "users": row[3] if len(row) > 3 else "",
                "access_principle": row[4] if len(row) > 4 else "",
                "sheet": "v2 Business Units",
            }
        )
    return found


def _access_principles(rows: list[list[str]]) -> list[str]:
    principles: list[str] = []
    capture = False
    for row in rows:
        joined = " ".join(cell for cell in row if cell)
        if "How access works" in joined:
            capture = True
            continue
        if not capture:
            continue
        text = " ".join(cell for cell in row if cell and not cell.isdigit())
        if text:
            principles.append(text)
    return principles


def _visible_open_points(
    *,
    personas: list[dict[str, Any]],
    business_units: list[dict[str, str]],
    privileges: list[dict[str, str]],
    principles: list[str],
    structure_rows: list[list[str]],
    matrix_rows: list[list[str]],
) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    next_id = 1

    def add(item: str, design: str, sheet: str) -> None:
        nonlocal next_id
        found.append(
            {
                "id": str(next_id),
                "type": "visible-unsettled",
                "item": item,
                "discussion": "",
                "design": design,
                "status": "Open",
                "sheet": sheet,
            }
        )
        next_id += 1

    for row in personas:
        blob = " ".join(
            str(row.get(key) or "")
            for key in ("raw_persona", "security_role", "placement", "access_scope")
        )
        if _UNSETTLED.search(blob):
            add(
                str(row.get("persona") or ""),
                blob,
                "v2 Personas",
            )
    for row in business_units:
        blob = " ".join(str(row.get(key) or "") for key in ("name", "users", "access_principle"))
        if _UNSETTLED.search(blob):
            add(str(row.get("name") or ""), blob, "v2 Business Units")
    seen_notes: set[str] = set()
    for row in privileges:
        notes = str(row.get("notes") or "")
        if notes and _UNSETTLED.search(notes) and notes not in seen_notes:
            seen_notes.add(notes)
            add(str(row.get("entity") or ""), notes, "v2 Security Matrix")
        unsettled = str(row.get("unsettled") or "")
        if unsettled and unsettled not in seen_notes and str(row.get("entity") or "") == "Return Order":
            seen_notes.add(unsettled)
            add("Return Order", unsettled, "v2 Security Matrix")
    for row in matrix_rows[:5]:
        joined = " ".join(cell for cell in row if cell)
        if _UNSETTLED.search(joined) and joined not in {item["design"] for item in found}:
            add("Matrix header", joined, "v2 Security Matrix")
    for text in principles:
        if _UNSETTLED.search(text):
            add("Access principle", text, "v2 BU Structure")
    for row in structure_rows:
        joined = " ".join(cell for cell in row if cell)
        if _UNSETTLED.search(joined) and "How access works" not in joined:
            if joined not in {item["design"] for item in found}:
                add("BU structure", joined, "v2 BU Structure")
    return found


def _conflicts(privileges: list[dict[str, str]]) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    for row in privileges:
        if row.get("entity") != "Account":
            continue
        notes = str(row.get("notes") or "")
        write = str(row.get("write") or "")
        persona = row.get("persona")
        if persona in {"Strategic Account Manager", "District Manager", "Partner Account Manager"}:
            if write.lower() == "none" and re.search(r"edit Accounts in own region", notes, re.I):
                found.append(
                    {
                        "kind": "matrix_note",
                        "persona": persona,
                        "entity": "Account",
                        "privilege": "write",
                        "statement": (
                            f"v2 Security Matrix Account Write for {persona} is None, "
                            "and the same row notes say SAM / DM edit Accounts in own region."
                        ),
                    }
                )
        if persona == "Inside Sales Representative":
            if write.lower() == "none" and re.search(r"Inside Sales edit Accounts across all of NA", notes, re.I):
                found.append(
                    {
                        "kind": "matrix_note",
                        "persona": persona,
                        "entity": "Account",
                        "privilege": "write",
                        "statement": (
                            "v2 Security Matrix Account Write for Inside Sales is None, "
                            "and the same row notes say Inside Sales edit Accounts across all of NA."
                        ),
                    }
                )
    seen: set[str] = set()
    unique: list[dict[str, str]] = []
    for row in found:
        statement = row["statement"]
        if statement in seen:
            continue
        seen.add(statement)
        unique.append(row)
    return unique


def _markdown(kb: dict[str, Any]) -> str:
    lines = [
        "# CRM security structure",
        "",
        f"Source: `{kb.get('source_path')}`",
        f"SHA-256: `{kb.get('source_sha256')}`",
        f"Status: {kb.get('document_status')}",
        f"Built: {kb.get('built_at')}",
        "",
        "The workbook is a Draft. Only visible sheets are used. A hidden sheet is not a source. A conflict is not resolved here.",
        "",
        "## Visible sheets",
        "",
    ]
    for name in kb.get("sheets_used") or []:
        lines.append(f"- {name}")
    lines.extend(["", "## Access principles", ""])
    for item in kb.get("access_principles") or []:
        lines.append(f"- {item}")
    lines.extend(["", "## Personas", ""])
    lines.append("| Persona | Security role | Placement | Access scope | Unsettled |")
    lines.append("|---|---|---|---|---|")
    for row in kb.get("personas") or []:
        lines.append(
            "| {persona} | {role} | {placement} | {scope} | {unsettled} |".format(
                persona=row.get("persona"),
                role=row.get("security_role") or "",
                placement=(row.get("placement") or "").replace("\n", " "),
                scope=(row.get("access_scope") or "").replace("\n", " "),
                unsettled="Yes" if row.get("unsettled") else "No",
            )
        )
    lines.extend(["", "## Business units", ""])
    for row in kb.get("business_units") or []:
        lines.append(
            "- {name} (parent {parent}): {users}. {principle}".format(
                name=row.get("name"),
                parent=row.get("parent") or "(root)",
                users=(row.get("users") or "").replace("\n", " "),
                principle=(row.get("access_principle") or "").replace("\n", " "),
            )
        )
    lines.extend(["", "## Conflicts", ""])
    for row in kb.get("conflicts") or []:
        lines.append(f"- {row.get('statement')}")
    lines.extend(["", "## Visible unsettled items", ""])
    for row in kb.get("open_points") or []:
        lines.append(
            f"- {row.get('id')} [{row.get('sheet')}] {row.get('item')}: {row.get('design')}"
        )
    lines.append("")
    return "\n".join(lines)


PIPELINE = ROOT / "artifacts" / "intake" / ".pipeline" / "security-structure"


def scan_workbook(workbook: Path) -> int:
    """Convert each visible sheet to CSV and run intake-safety before the workbook is read."""
    PIPELINE.mkdir(parents=True, exist_ok=True)
    book = load_workbook(workbook, data_only=True, read_only=True)
    paths: list[Path] = []
    for name in _visible_sheet_names(book):
        if name not in VISIBLE_SHEETS:
            continue
        safe = "".join(ch if ch.isalnum() or ch in " ._-" else "_" for ch in name)
        path = PIPELINE / f"{safe}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            for row in book[name].iter_rows(values_only=True):
                writer.writerow(["" if value is None else str(value) for value in row])
        paths.append(path)
    book.close()
    if not paths:
        print("No visible security-structure sheets were found.", file=sys.stderr)
        return 2
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "intake-safety-scan.py"), *[str(path) for path in paths]],
        capture_output=True,
        text=True,
        check=False,
    )
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return int(result.returncode)


def build(workbook: Path, out_dir: Path, *, scan: bool = True) -> dict[str, Any]:
    if scan:
        code = scan_workbook(workbook)
        if code != 0:
            raise SystemExit(code)
    book = load_workbook(workbook, data_only=True, read_only=True)
    visible = _visible_sheet_names(book)
    hidden = _hidden_sheet_names(book)
    missing = [name for name in VISIBLE_SHEETS if name not in visible]
    if missing:
        book.close()
        raise SystemExit(
            "Visible security-structure sheets are missing: " + ", ".join(missing)
        )
    persona_rows = _personas_v2(_sheet_rows(book, "v2 Personas"))
    personas = _persona_records(persona_rows)
    matrix_rows = _sheet_rows(book, "v2 Security Matrix")
    privileges = _matrix_privileges(matrix_rows)
    entities = _entities(_sheet_rows(book, "Entities"))
    business_units = _business_units(_sheet_rows(book, "v2 Business Units"))
    structure_rows = _sheet_rows(book, "v2 BU Structure")
    principles = _access_principles(structure_rows)
    open_points = _visible_open_points(
        personas=personas,
        business_units=business_units,
        privileges=privileges,
        principles=principles,
        structure_rows=structure_rows,
        matrix_rows=matrix_rows,
    )
    book.close()
    kb = {
        "schema_version": KB_SCHEMA_VERSION,
        "visible_sheets_only": True,
        "application": "CRM",
        "document_status": "Draft",
        "source_path": str(workbook.as_posix()),
        "source_filename": workbook.name,
        "source_sha256": sha256_file(workbook),
        "built_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "personas": personas,
        "privileges": privileges,
        "entities": entities,
        "business_units": business_units,
        "open_points": open_points,
        "access_principles": principles,
        "conflicts": _conflicts(privileges),
        "sheets_used": list(VISIBLE_SHEETS),
        "sheets_hidden": hidden,
        "sheets_visible": visible,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / KB_JSON).write_text(json.dumps(kb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / KB_MD).write_text(_markdown(kb), encoding="utf-8")
    catalog = {
        "schema_version": KB_SCHEMA_VERSION,
        "visible_sheets_only": True,
        "application": "CRM",
        "source_path": kb["source_path"],
        "source_sha256": kb["source_sha256"],
        "document_status": "Draft",
        "knowledge_base": KB_JSON,
        "human_copy": KB_MD,
        "sheets_used": list(VISIBLE_SHEETS),
    }
    (out_dir / CATALOG_NAME).write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    return kb


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path)
    parser.add_argument("--sec-dir", type=Path, default=DEFAULT_SEC_DIR)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)
    workbook = args.workbook or find_workbook(args.sec_dir)
    if workbook is None or not workbook.is_file():
        print("CRM security structure workbook is missing.", file=sys.stderr)
        return 2
    kb = build(workbook, args.out)
    print(
        json.dumps(
            {
                "personas": len(kb["personas"]),
                "privileges": len(kb["privileges"]),
                "conflicts": len(kb["conflicts"]),
                "open_points": len(kb["open_points"]),
                "sheets_used": kb["sheets_used"],
                "out": str(args.out),
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
