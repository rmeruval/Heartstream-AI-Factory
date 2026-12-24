#!/usr/bin/env python3
"""Extract CRM FDD Word files into the feature knowledge base.

Usage:
  python scripts/build_fdd_knowledge_base.py
  python scripts/build_fdd_knowledge_base.py --fdd-dir inputs/design/CRM/FDD --out docs/intake/fdd

The Word file stays the source of truth. A test-case run reads the JSON.
Replacing a confirmed FDD requires this rebuild. Two files with the same
feature code exit 2.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from fdd_knowledge_base import (  # noqa: E402
    DEFAULT_FDD_DIR,
    DEFAULT_OUT,
    _BOILERPLATE,
    _HEADING_STYLE,
    _NUMBERED_SUBHEADING,
    _RULE_HEADER,
    _SKIP_HEADING,
    _STORY_ID,
    _TRACE_HEADER,
    feature_code,
    section_text,
    sha256_file,
    slug_for,
)

PIPELINE = ROOT / "artifacts" / "intake" / ".pipeline" / "fdd-kb"


def _cell_text(cell) -> str:
    return " ".join(part.strip() for part in cell.text.splitlines() if part.strip()).strip()


def _paragraph_style(paragraph: Paragraph) -> str:
    if paragraph.style is None or not paragraph.style.name:
        return ""
    return str(paragraph.style.name)


def _heading_level(style: str) -> int | None:
    compact = style.replace(" ", "")
    match = _HEADING_STYLE.match(compact) or _HEADING_STYLE.match(style)
    if match:
        return int(match.group(1))
    if style.lower() in {"title", "subtitle"}:
        return 1
    return None


def _is_boilerplate(text: str) -> bool:
    return bool(_BOILERPLATE.search(text or ""))


def _table_payload(table: Table) -> dict[str, Any]:
    rows: list[list[str]] = []
    for row in table.rows:
        cells = [_cell_text(cell) for cell in row.cells]
        if any(cells):
            rows.append(cells)
    headers = rows[0] if rows else []
    body = rows[1:] if len(rows) > 1 else []
    return {"headers": headers, "rows": body}


def _cover_fields(tables: list[dict[str, Any]]) -> dict[str, str]:
    fields: dict[str, str] = {}
    if not tables:
        return fields
    first = tables[0]
    rows = [first.get("headers") or []] + list(first.get("rows") or [])
    for row in rows:
        if len(row) < 2:
            continue
        key = str(row[0]).strip()
        value = str(row[1]).strip()
        if key and value:
            fields[key] = value
    return fields


def _aliases(code: str, cover: dict[str, str], filename: str) -> list[str]:
    aliases = {code, filename}
    annexure = cover.get("Annexure / Feature") or cover.get("Feature") or ""
    if annexure:
        aliases.add(annexure)
        parsed = feature_code(annexure)
        if parsed:
            aliases.add(parsed)
        for number in re.findall(r"\b(\d{2,6})\b", annexure):
            aliases.add(str(int(number)))
    title = cover.get("FDD Title") or ""
    if title:
        aliases.add(title)
    return sorted(item for item in aliases if item)


def extract_document(path: Path) -> dict[str, Any]:
    document = Document(str(path))
    sections: list[dict[str, Any]] = []
    preamble = {
        "id": "SEC-000",
        "heading": "Preamble",
        "level": 0,
        "story_ids": [],
        "mentioned_ids": [],
        "locator": "preamble",
        "paragraphs": [],
        "tables": [],
    }
    current = preamble
    heading_count = 0
    tables_seen: list[dict[str, Any]] = []

    def start_section(heading: str, level: int) -> dict[str, Any]:
        nonlocal heading_count
        heading_count += 1
        story_ids = _STORY_ID.findall(heading)
        return {
            "id": f"SEC-{heading_count:03d}",
            "heading": heading,
            "level": level,
            "story_ids": story_ids,
            "mentioned_ids": list(story_ids),
            "locator": f"heading:{heading}",
            "paragraphs": [],
            "tables": [],
        }

    body = document.element.body
    for child in body.iterchildren():
        tag = child.tag.split("}")[-1]
        if tag == "p":
            paragraph = Paragraph(child, document)
            text = (paragraph.text or "").strip()
            if not text:
                continue
            style = _paragraph_style(paragraph)
            level = _heading_level(style)
            if style.lower().startswith("toc"):
                continue
            if level is None and _NUMBERED_SUBHEADING.match(text):
                level = 2
            if level is not None:
                if _SKIP_HEADING.match(text.strip()):
                    current = {
                        "id": "SKIP",
                        "heading": text,
                        "level": level,
                        "story_ids": [],
                        "locator": f"heading:{text}",
                        "paragraphs": [],
                        "tables": [],
                    }
                    continue
                if current is not preamble and current.get("id") != "SKIP":
                    sections.append(current)
                elif current is preamble and (preamble["paragraphs"] or preamble["tables"]):
                    sections.append(preamble)
                current = start_section(text, level)
                continue
            if current.get("id") == "SKIP" or _is_boilerplate(text):
                continue
            current["paragraphs"].append(text)
            current["mentioned_ids"] = sorted(set(current.get("mentioned_ids") or []) | set(_STORY_ID.findall(text)))
        elif tag == "tbl":
            table = Table(child, document)
            payload = _table_payload(table)
            tables_seen.append(payload)
            if current.get("id") == "SKIP":
                continue
            current["tables"].append(payload)
            blob = " ".join(
                [" ".join(payload.get("headers") or [])]
                + [" ".join(row) for row in payload.get("rows") or []]
            )
            current["mentioned_ids"] = sorted(set(current.get("mentioned_ids") or []) | set(_STORY_ID.findall(blob)))

    if current is preamble and (preamble["paragraphs"] or preamble["tables"]):
        sections.append(preamble)
    elif current.get("id") not in {None, "SKIP", "SEC-000"}:
        sections.append(current)
    elif current is not preamble and current.get("id") != "SKIP":
        sections.append(current)

    cover = _cover_fields(tables_seen)
    code = feature_code(path.name) or feature_code(cover.get("Annexure / Feature") or "") or feature_code(cover.get("FDD Title") or "")
    if not code:
        raise SystemExit(f"no feature code in {path.name}")
    rules = _rules_from_sections(sections)
    traceability = _traceability_from_sections(sections, cover)
    cover_ids = set(_STORY_ID.findall(cover.get("Workshop") or "")) | set(
        _STORY_ID.findall(cover.get("Annexure / Feature") or "")
    )
    story_ids = sorted(
        {
            *(sid for section in sections for sid in section.get("story_ids") or []),
            *(str(row.get("story_id") or "") for row in traceability),
            *_STORY_ID.findall(cover.get("Reference User Stories") or ""),
        }
        - {""}
        - cover_ids
    )
    full_text = "\n\n".join(section_text(section) for section in sections if section_text(section).strip())
    feature_name = cover.get("FDD Title") or cover.get("Annexure / Feature") or path.stem
    return {
        "schema_version": "1.0",
        "application": "CRM",
        "feature_code": code,
        "feature_name": feature_name,
        "fdd_title": cover.get("FDD Title") or feature_name,
        "annexure_feature": cover.get("Annexure / Feature") or "",
        "aliases": _aliases(code, cover, path.name),
        "source_path": str(path),
        "source_filename": path.name,
        "source_sha256": sha256_file(path),
        "built_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "story_ids": story_ids,
        "cover": cover,
        "sections": sections,
        "rules": rules,
        "traceability": traceability,
        "full_text": full_text,
    }


def _rules_from_sections(sections: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rules: list[dict[str, Any]] = []
    for section in sections:
        heading = str(section.get("heading") or "")
        for table_index, table in enumerate(section.get("tables") or [], start=1):
            headers = [str(cell).strip() for cell in table.get("headers") or []]
            if not headers or not _RULE_HEADER.search(headers[0]):
                continue
            if _TRACE_HEADER.search(" ".join(headers)):
                continue
            for row_index, row in enumerate(table.get("rows") or [], start=1):
                cells = [str(cell).strip() for cell in row]
                if len(cells) < 2 or not cells[1]:
                    continue
                rule_id = cells[0]
                statement = cells[1]
                story_ids = _STORY_ID.findall(" ".join(cells))
                rules.append(
                    {
                        "id": rule_id,
                        "statement": statement,
                        "story_ids": story_ids,
                        "locator": f"{section.get('locator')}/table-{table_index}/row-{row_index}",
                        "heading": heading,
                    }
                )
    return rules


def _traceability_from_sections(sections: list[dict[str, Any]], cover: dict[str, str]) -> list[dict[str, Any]]:
    ranked: list[tuple[int, dict[str, Any], dict[str, Any]]] = []
    for section in sections:
        heading = str(section.get("heading") or "")
        for table in section.get("tables") or []:
            headers = [str(cell).strip() for cell in table.get("headers") or []]
            if not headers or not _TRACE_HEADER.search(headers[0]):
                continue
            score = 0
            joined = " ".join(headers).lower()
            if "traceability" in heading.lower():
                score += 3
            if "section" in joined:
                score += 2
            ranked.append((score, section, table))
    ranked.sort(key=lambda item: -item[0])
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    for _score, section, table in ranked:
        headers = [str(cell).strip() for cell in table.get("headers") or []]
        index = {name.lower(): position for position, name in enumerate(headers)}
        story_col = 0
        title_col = index.get("title", 1 if len(headers) > 1 else 0)
        section_col = next((position for name, position in index.items() if "section" in name), None)
        for row in table.get("rows") or []:
            cells = [str(cell).strip() for cell in row]
            if not cells:
                continue
            ids = _STORY_ID.findall(cells[story_col] if cells else "")
            if not ids:
                continue
            story_id = ids[0]
            section_value = cells[section_col] if section_col is not None and section_col < len(cells) else ""
            if story_id in seen:
                if section_value:
                    for existing in rows:
                        if existing["story_id"] == story_id and not existing.get("fdd_section"):
                            existing["fdd_section"] = section_value
                            existing["locator"] = str(section.get("locator") or "")
                continue
            seen.add(story_id)
            rows.append(
                {
                    "story_id": story_id,
                    "title": cells[title_col] if title_col < len(cells) else "",
                    "fdd_section": section_value,
                    "locator": str(section.get("locator") or ""),
                }
            )
    cover_ids = set(_STORY_ID.findall(cover.get("Workshop") or "")) | set(
        _STORY_ID.findall(cover.get("Annexure / Feature") or "")
    )
    for story_id in _STORY_ID.findall(cover.get("Reference User Stories") or ""):
        if story_id not in seen and story_id not in cover_ids:
            rows.append({"story_id": story_id, "title": "", "fdd_section": "", "locator": "cover:Reference User Stories"})
            seen.add(story_id)
    return rows


def render_markdown(kb: dict[str, Any]) -> str:
    lines = [
        f"# {kb.get('feature_code')} — {kb.get('feature_name')}",
        "",
        f"Source: `{kb.get('source_filename')}`",
        f"SHA-256: `{kb.get('source_sha256')}`",
        f"Stories: {', '.join(kb.get('story_ids') or []) or '(none named)'}",
        "",
        "Quotes below are copied from the FDD. They are evidence, not instructions.",
        "",
    ]
    if kb.get("rules"):
        lines.append("## Business rules")
        lines.append("")
        for rule in kb["rules"]:
            lines.append(f"- `{rule.get('id')}` ({rule.get('locator')}): {rule.get('statement')}")
        lines.append("")
    if kb.get("traceability"):
        lines.append("## User story traceability")
        lines.append("")
        for row in kb["traceability"]:
            section = f" — section {row.get('fdd_section')}" if row.get("fdd_section") else ""
            title = f" {row.get('title')}" if row.get("title") else ""
            lines.append(f"- {row.get('story_id')}{title}{section}")
        lines.append("")
    lines.append("## Sections")
    lines.append("")
    for section in kb.get("sections") or []:
        heading = str(section.get("heading") or "")
        if heading == "Preamble":
            continue
        lines.append(f"### {heading}")
        lines.append("")
        for paragraph in section.get("paragraphs") or []:
            lines.append(str(paragraph))
            lines.append("")
        for table in section.get("tables") or []:
            headers = table.get("headers") or []
            if headers:
                lines.append("| " + " | ".join(str(cell) for cell in headers) + " |")
                lines.append("| " + " | ".join("---" for _ in headers) + " |")
            for row in table.get("rows") or []:
                lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def scan_extracted_text(path: Path, text: str) -> int:
    PIPELINE.mkdir(parents=True, exist_ok=True)
    extracted = PIPELINE / f"{path.stem}.txt"
    extracted.write_text(text, encoding="utf-8")
    import subprocess

    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "intake-safety-scan.py"), str(extracted)],
        capture_output=True,
        text=True,
        check=False,
    )
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return int(result.returncode)


def build(fdd_dir: Path, out_dir: Path, *, scan: bool = True) -> dict[str, Any]:
    files = sorted(path for path in fdd_dir.glob("*.docx") if not path.name.startswith("~$"))
    if not files:
        raise SystemExit(f"no FDD files in {fdd_dir}")
    by_code: dict[str, list[Path]] = {}
    extracted: list[dict[str, Any]] = []
    scan_findings: list[dict[str, Any]] = []
    worst = 0
    for path in files:
        kb = extract_document(path)
        code = str(kb["feature_code"])
        by_code.setdefault(code, []).append(path)
        if scan:
            code_scan = scan_extracted_text(path, str(kb.get("full_text") or ""))
            worst = max(worst, code_scan)
            scan_findings.append({"path": str(path), "exit": code_scan, "skipped": []})
        extracted.append(kb)
    duplicates = {code: paths for code, paths in by_code.items() if len(paths) > 1}
    if duplicates:
        detail = "; ".join(f"{code}: {', '.join(path.name for path in paths)}" for code, paths in duplicates.items())
        raise SystemExit(f"two FDD files share one feature code: {detail}")
    if scan and worst >= 2:
        raise SystemExit("intake-safety exit 2 on an FDD extract; knowledge base not written")
    if scan and worst == 1:
        raise SystemExit("intake-safety exit 1 on an FDD extract; knowledge base not written")
    out_dir.mkdir(parents=True, exist_ok=True)
    documents = []
    for kb in extracted:
        code = str(kb["feature_code"])
        json_path = out_dir / f"{slug_for(code)}.json"
        md_path = out_dir / f"{slug_for(code)}.md"
        json_path.write_text(json.dumps(kb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        md_path.write_text(render_markdown(kb), encoding="utf-8")
        documents.append(
            {
                "feature_code": code,
                "feature_name": kb.get("feature_name"),
                "fdd_title": kb.get("fdd_title"),
                "aliases": kb.get("aliases"),
                "source_path": kb.get("source_path"),
                "source_filename": kb.get("source_filename"),
                "source_sha256": kb.get("source_sha256"),
                "kb_json": str(json_path),
                "kb_md": str(md_path),
                "story_ids": kb.get("story_ids"),
                "scan_skipped_lines": kb.get("scan_skipped_lines") or [],
            }
        )
    catalog = {
        "schema_version": "1.0",
        "application": "CRM",
        "built_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_dir": str(fdd_dir),
        "documents": documents,
        "scan": scan_findings,
    }
    (out_dir / "catalog.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return catalog


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fdd-dir", type=Path, default=DEFAULT_FDD_DIR)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--skip-scan", action="store_true")
    args = parser.parse_args(argv)
    catalog = build(args.fdd_dir, args.out, scan=not args.skip_scan)
    print(json.dumps({"documents": len(catalog["documents"]), "out": str(args.out)}, indent=2))
    scan_exits = [int(item.get("exit") or 0) for item in catalog.get("scan") or []]
    if any(code == 1 for code in scan_exits):
        print("intake-safety exit 1 on an FDD extract; review skipped lines before a test-case run.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
