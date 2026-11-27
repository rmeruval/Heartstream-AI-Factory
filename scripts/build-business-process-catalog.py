#!/usr/bin/env python3
"""Extract the Business Process Catalog workbook into the fit-gap lookup JSON.

Usage:
  python scripts/build-business-process-catalog.py
  python scripts/build-business-process-catalog.py --xlsx "Business Process Catalog JUL 2026.xlsx" --out docs/intake/business-process-catalog.json

Keeps End to end, Process area, Process, and Scenario rows. Drops System process,
Test case, and rows whose Catalog status is deprecated. Does not copy the catalog
Fit Gap Status column. A story run reads the JSON. It does not reopen the workbook.
This script does not classify a user story.
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_XLSX = ROOT / "Business Process Catalog JUL 2026.xlsx"
DEFAULT_JSON = ROOT / "docs" / "intake" / "business-process-catalog.json"

KEEP_TYPES = ("End to end", "Process area", "Process", "Scenario")
TITLE_COLUMN = {
    "End to end": "G",
    "Process area": "H",
    "Process": "I",
    "Scenario": "J",
}
HIERARCHY_KEYS = ("end_to_end", "process_area", "process", "scenario")
TYPE_TO_KEY = {
    "End to end": "end_to_end",
    "Process area": "process_area",
    "Process": "process",
    "Scenario": "scenario",
}


def _column(cell_ref: str) -> str:
    return "".join(ch for ch in cell_ref if ch.isalpha())


def _text(value: str) -> str:
    return (value or "").strip()


def read_sheet_rows(xlsx_path: Path) -> list[dict[str, str]]:
    with zipfile.ZipFile(xlsx_path) as workbook:
        shared = ET.fromstring(workbook.read("xl/sharedStrings.xml"))
        strings: list[str] = []
        for item in shared.findall("m:si", NS):
            strings.append("".join((node.text or "") for node in item.findall(".//m:t", NS)))
        sheet = ET.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
    rows: list[dict[str, str]] = []
    for row in sheet.findall("m:sheetData/m:row", NS):
        data: dict[str, str] = {}
        for cell in row.findall("m:c", NS):
            ref = cell.get("r") or ""
            kind = cell.get("t")
            node = cell.find("m:v", NS)
            if node is None or node.text is None:
                value = ""
            elif kind == "s":
                value = strings[int(node.text)]
            else:
                value = node.text
            data[_column(ref)] = _text(value)
        rows.append(data)
    return rows


def _deprecated(status: str) -> bool:
    return status.startswith("65")


def _level_ids(sequence_id: str) -> dict[str, str]:
    parts = sequence_id.split(".")
    levels = {"end_to_end": "", "process_area": "", "process": "", "scenario": ""}
    if not parts or not parts[0]:
        return levels
    levels["end_to_end"] = f"{parts[0]}.00.000.000"
    if len(parts) >= 2:
        levels["process_area"] = f"{parts[0]}.{parts[1]}.000.000"
    if len(parts) >= 3:
        levels["process"] = f"{parts[0]}.{parts[1]}.{parts[2]}.000"
    if len(parts) >= 4:
        levels["scenario"] = sequence_id
    return levels


def _parent_id(work_item_type: str, sequence_id: str, by_id: dict[str, dict]) -> str:
    levels = _level_ids(sequence_id)
    order = {
        "Scenario": ("process", "process_area", "end_to_end"),
        "Process": ("process_area", "end_to_end"),
        "Process area": ("end_to_end",),
        "End to end": (),
    }
    for key in order[work_item_type]:
        candidate = levels[key]
        if candidate and candidate != sequence_id and candidate in by_id:
            return candidate
    return ""


def _hierarchy(node: dict, by_id: dict[str, dict]) -> dict[str, dict[str, str]]:
    levels = _level_ids(node["process_sequence_id"])
    own_key = TYPE_TO_KEY[node["work_item_type"]]
    levels[own_key] = node["process_sequence_id"]
    hierarchy: dict[str, dict[str, str]] = {}
    for key in HIERARCHY_KEYS:
        sequence_id = levels[key]
        if key == own_key:
            hierarchy[key] = {
                "process_sequence_id": node["process_sequence_id"],
                "title": node["title"],
            }
            continue
        parent = by_id.get(sequence_id)
        if parent is None or TYPE_TO_KEY[parent["work_item_type"]] != key:
            continue
        hierarchy[key] = {
            "process_sequence_id": parent["process_sequence_id"],
            "title": parent["title"],
        }
    return hierarchy


def build_catalog(rows: list[dict[str, str]], source_name: str) -> dict:
    header_index = None
    for index, row in enumerate(rows[:5]):
        if row.get("B") == "Process sequence ID" and row.get("E") == "Work item type":
            header_index = index
            break
    if header_index is None:
        print("FAIL: Process sequence ID header not found", file=sys.stderr)
        sys.exit(1)

    nodes: list[dict] = []
    seen: set[str] = set()
    for row in rows[header_index + 1 :]:
        work_item_type = row.get("E", "")
        if work_item_type not in KEEP_TYPES:
            continue
        if _deprecated(row.get("R", "")):
            continue
        sequence_id = row.get("B", "")
        title = row.get(TITLE_COLUMN[work_item_type], "")
        if not sequence_id or not title or sequence_id in seen:
            continue
        seen.add(sequence_id)
        nodes.append(
            {
                "process_sequence_id": sequence_id,
                "work_item_type": work_item_type,
                "title": title,
                "parent_sequence_id": "",
                "application_family": row.get("Z", ""),
                "description": row.get("Q", ""),
                "hierarchy": {},
            }
        )

    by_id = {node["process_sequence_id"]: node for node in nodes}
    for node in nodes:
        node["parent_sequence_id"] = _parent_id(node["work_item_type"], node["process_sequence_id"], by_id)
        node["hierarchy"] = _hierarchy(node, by_id)

    counts = {name: sum(1 for node in nodes if node["work_item_type"] == name) for name in KEEP_TYPES}
    return {
        "schema_version": "1.0",
        "catalog_id": "business-process-catalog-jul-2026",
        "source_workbook": source_name,
        "source_sheet": "Sheet",
        "match_types": ["Process area", "Process", "Scenario"],
        "node_count": len(nodes),
        "counts": counts,
        "nodes": nodes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xlsx", type=Path, default=DEFAULT_XLSX)
    parser.add_argument("--out", type=Path, default=DEFAULT_JSON)
    args = parser.parse_args()
    if not args.xlsx.is_file():
        print(f"FAIL: xlsx not found: {args.xlsx}", file=sys.stderr)
        sys.exit(1)
    catalog = build_catalog(read_sheet_rows(args.xlsx), args.xlsx.name)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    counts = catalog["counts"]
    print(
        f"PASS {args.out} nodes={catalog['node_count']} "
        f"end_to_end={counts['End to end']} process_area={counts['Process area']} "
        f"process={counts['Process']} scenario={counts['Scenario']}"
    )


if __name__ == "__main__":
    main()
