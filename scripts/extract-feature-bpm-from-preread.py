#!/usr/bin/env python3
"""Extract the slide 2 feature table from a pre-read PowerPoint deck.

Writes only under artifacts/intake/.pipeline. Does not write artifacts/work-items/SOW.json.

Exit 0 when a topic table is written. Exit 1 when slide 2 has no feature table.
Exit 2 when the deck or the output path is unusable.

A feature table has a header cell BPM, Feature, or Topic. Workshop and Annexure ID
are optional. A Duration column is not copied into Annexure ID. An empty Workshop
cell stays empty.
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
TOPIC_HEADERS = {"bpm", "feature", "topic", "feature bpm"}
WORKSHOP_HEADERS = {"workshop", "workshop code", "code"}
ANNEXURE_HEADERS = {"annexure id", "annexure id1", "annexure"}


def _cell_text(cell: ET.Element) -> str:
    return "".join((node.text or "") for node in cell.iter(A + "t")).strip()


def _header_index(headers: list[str], names: set[str]) -> int | None:
    for index, header in enumerate(headers):
        if header in names:
            return index
    return None


def rows_from_slide_xml(xml_bytes: bytes) -> list[dict[str, str]]:
    """Return feature rows from slide XML, or an empty list when no topic table exists."""
    root = ET.fromstring(xml_bytes)
    for table in root.iter(A + "tbl"):
        parsed = _rows_from_table(table)
        if parsed:
            return parsed
    return []


def _rows_from_table(table: ET.Element) -> list[dict[str, str]]:
    grid: list[list[str]] = []
    for tr in table.findall(A + "tr"):
        grid.append([_cell_text(cell) for cell in tr.findall(A + "tc")])
    if not grid:
        return []
    headers = [cell.strip().lower() for cell in grid[0]]
    topic_at = _header_index(headers, TOPIC_HEADERS)
    if topic_at is None:
        return []
    workshop_at = _header_index(headers, WORKSHOP_HEADERS)
    annexure_at = _header_index(headers, ANNEXURE_HEADERS)
    rows: list[dict[str, str]] = []
    for cells in grid[1:]:
        if topic_at >= len(cells):
            continue
        topic = cells[topic_at].strip()
        if not topic or topic.lower() in TOPIC_HEADERS:
            continue
        workshop = cells[workshop_at].strip() if workshop_at is not None and workshop_at < len(cells) else ""
        annexure = cells[annexure_at].strip() if annexure_at is not None and annexure_at < len(cells) else ""
        rows.append({"Workshop": workshop, "Annexure ID": annexure, "BPM": topic})
    return rows


def pipeline_output(path: Path) -> bool:
    parts = [part.lower() for part in path.parts]
    for index in range(len(parts) - 2):
        if parts[index : index + 3] == ["artifacts", "intake", ".pipeline"]:
            return True
    return False


def extract(pptx: Path) -> list[dict[str, str]]:
    with zipfile.ZipFile(pptx) as package:
        names = set(package.namelist())
        if "ppt/slides/slide2.xml" not in names:
            return []
        return rows_from_slide_xml(package.read("ppt/slides/slide2.xml"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path, help="Pre-read .pptx")
    parser.add_argument("--out", type=Path, required=True, help="artifacts/intake/.pipeline/<date>-feature-bpm.json")
    args = parser.parse_args(argv)

    if not pipeline_output(args.out):
        print(
            "FAIL: feature BPM output must be under artifacts/intake/.pipeline",
            file=sys.stderr,
        )
        return 2
    if not args.pptx.is_file():
        print(f"FAIL: pre-read not found: {args.pptx}", file=sys.stderr)
        return 2

    try:
        rows = extract(args.pptx)
    except (zipfile.BadZipFile, ET.ParseError, KeyError) as exc:
        print(f"FAIL: could not read slide 2: {exc}", file=sys.stderr)
        return 2

    if not rows:
        print("FAIL: slide 2 has no feature table", file=sys.stderr)
        return 1

    payload = {
        "source_path": str(args.pptx),
        "source_locator": "Slide 2 table",
        "rows": rows,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.out} ({len(rows)} feature row(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
