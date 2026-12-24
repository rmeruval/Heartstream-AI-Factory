#!/usr/bin/env python3
"""CRM functional-design knowledge base.

The Word files in inputs/design/CRM/FDD stay the source of truth. This module
extracts each confirmed FDD into docs/intake/fdd so a test-case run can look up
the matching feature and story without inventing a business fact.

A story run reads the JSON. Rebuild when a Word file is replaced:

    python scripts/build_fdd_knowledge_base.py
    python scripts/lookup_fdd_knowledge.py --feature-title "67 - Lead Scoring & Qualification" --story-id 110464
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FDD_DIR = ROOT / "inputs" / "design" / "CRM" / "FDD"
DEFAULT_OUT = ROOT / "docs" / "intake" / "fdd"
CATALOG_NAME = "catalog.json"

_STORY_ID = re.compile(r"\b(\d{5,7})\b")
_BPM = re.compile(r"OOB[\s_\-]*BPM[\s_\-]*(\d+)", re.I)
_BPM_SHORT = re.compile(r"\bBPM[\s_\-]*(\d+)\b", re.I)
_LEADING_NUMBER = re.compile(r"^\s*(\d+)\b")
_HEADING_STYLE = re.compile(r"^heading\s*(\d+)$", re.I)
_SECTION_NUMBER = re.compile(r"^(\d+(?:\.\d+)*)\b")
_WORD = re.compile(r"[A-Za-z0-9]+")
_STOP = frozenset(
    """
    a an the and or for with from that this user can may must shall not cannot
    before after into only than greater less equal have has been were was are
    when where what which who how its their they them then will would should
    each all any such fdd sdd oob bpm docx version
    """.split()
)
_SKIP_HEADING = re.compile(
    r"^(contents|sign[- ]?off|copyright and confidentiality)$",
    re.I,
)
_BOILERPLATE = re.compile(
    r"\b(copyright|all rights reserved|written permission|sign[- ]?off|"
    r"document control|revision history|version history|document history|"
    r"distribution list|confidential(?:ity)? notice|registered service mark)\b",
    re.I,
)
_FEATURE_WIDE = re.compile(
    r"\b(functional scope|systems and responsibilities|functional requirements|"
    r"business rules|security|access|out of scope|assumptions|dependencies|"
    r"open decisions|integration points|to-be process|reporting and audit|"
    r"regional variations)\b",
    re.I,
)
_RULE_HEADER = re.compile(r"\b(rule|requirement)\b", re.I)
_TRACE_HEADER = re.compile(r"(user story|story id)", re.I)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def feature_code(text: str) -> str | None:
    label = Path(text.replace("\\", "/")).name if ("/" in text.replace("\\", "/") or text.lower().endswith(".docx")) else text
    bpm = _BPM.search(label)
    if bpm:
        return f"OOB_BPM_{int(bpm.group(1))}"
    leading = _LEADING_NUMBER.match(label)
    if leading:
        return str(int(leading.group(1)))
    short = _BPM_SHORT.search(label)
    if short:
        number = int(short.group(1))
        if number >= 100:
            return str(number)
        return f"OOB_BPM_{number}"
    return None


def tokens(text: str) -> set[str]:
    found: set[str] = set()
    for word in _WORD.findall((text or "").lower()):
        if word in _STOP or word.isdigit() or len(word) < 4:
            continue
        if re.fullmatch(r"v\d+", word):
            continue
        found.add(word)
    return found


def slug_for(code: str) -> str:
    return code.replace("/", "-")


def catalog_path(out_dir: Path | None = None) -> Path:
    return (out_dir or DEFAULT_OUT) / CATALOG_NAME


def load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit(f"{path} must be a JSON object")
    return payload


def load_catalog(out_dir: Path | None = None) -> dict[str, Any]:
    path = catalog_path(out_dir)
    if not path.is_file():
        return {"schema_version": "1.0", "application": "CRM", "documents": []}
    return load_json(path)


def kb_json_path(code: str, out_dir: Path | None = None) -> Path:
    return (out_dir or DEFAULT_OUT) / f"{slug_for(code)}.json"


def load_kb(code: str, out_dir: Path | None = None) -> dict[str, Any] | None:
    path = kb_json_path(code, out_dir)
    if not path.is_file():
        return None
    return load_json(path)


def match_document(feature_title: str, catalog: dict[str, Any] | None = None) -> dict[str, Any] | None:
    """Return the catalog row for this feature. Do not borrow another feature."""
    catalog = catalog if catalog is not None else load_catalog()
    documents = [row for row in catalog.get("documents") or [] if isinstance(row, dict)]
    code = feature_code(feature_title)
    if code:
        coded = [row for row in documents if row.get("feature_code") == code]
        if len(coded) == 1:
            return coded[0]
        if len(coded) > 1:
            return None
        aliases = [
            row
            for row in documents
            if code in {str(item) for item in (row.get("aliases") or [])}
        ]
        if len(aliases) == 1:
            return aliases[0]
    title_tokens = tokens(feature_title)
    if len(title_tokens) < 2:
        return None
    matched = []
    for row in documents:
        names = " ".join(
            str(row.get(field) or "")
            for field in ("feature_name", "fdd_title", "source_filename")
        )
        if title_tokens <= tokens(names) or title_tokens <= tokens(str(row.get("source_filename") or "")):
            matched.append(row)
    if len(matched) == 1:
        return matched[0]
    return None


def load_kb_for_feature(feature_title: str, out_dir: Path | None = None) -> dict[str, Any] | None:
    row = match_document(feature_title, load_catalog(out_dir))
    if row is None:
        return None
    code = str(row.get("feature_code") or "")
    if not code:
        return None
    return load_kb(code, out_dir)


def load_kb_for_docx(path: Path, out_dir: Path | None = None) -> dict[str, Any] | None:
    catalog = load_catalog(out_dir)
    resolved = str(path.resolve()) if path.exists() else str(path)
    name = path.name
    digest = sha256_file(path) if path.is_file() else ""
    for row in catalog.get("documents") or []:
        if not isinstance(row, dict):
            continue
        source = str(row.get("source_path") or "")
        if Path(source).name == name or source == resolved or str(row.get("source_sha256") or "") == digest:
            code = str(row.get("feature_code") or "")
            kb = load_kb(code, out_dir) if code else None
            if kb and digest and str(kb.get("source_sha256") or "") != digest:
                return None
            return kb
    code = feature_code(name)
    if not code:
        return None
    kb = load_kb(code, out_dir)
    if kb and digest and str(kb.get("source_sha256") or "") != digest:
        return None
    return kb


_NUMBERED_SUBHEADING = re.compile(r"^\d+(?:\.\d+)+\s+\S")


def section_text(section: dict[str, Any], story_id: str = "") -> str:
    lines = [str(section.get("heading") or "").strip()]
    active_ids = {str(item) for item in (section.get("story_ids") or [])}
    for paragraph in section.get("paragraphs") or []:
        text = str(paragraph).strip()
        if not text:
            continue
        named = set(_STORY_ID.findall(text))
        if _NUMBERED_SUBHEADING.match(text) and named:
            active_ids = named
        if story_id and named and story_id not in named:
            continue
        if story_id and active_ids and story_id not in active_ids and not named:
            continue
        lines.append(text)
    heading_ids = {str(item) for item in (section.get("story_ids") or [])}
    for table in section.get("tables") or []:
        headers = [str(cell).strip() for cell in table.get("headers") or []]
        rows = list(table.get("rows") or [])
        if story_id and story_id not in heading_ids:
            filtered = []
            for row in rows:
                blob = " ".join(str(cell) for cell in row)
                named = set(_STORY_ID.findall(blob))
                if named and story_id not in named:
                    continue
                filtered.append(row)
            rows = filtered
            if not rows:
                continue
        if any(headers):
            lines.append(" | ".join(headers))
        for row in rows:
            cells = [str(cell).strip() for cell in row]
            if any(cells):
                lines.append(" | ".join(cells))
    return "\n".join(line for line in lines if line)


def passages_for_story(kb: dict[str, Any], story: dict[str, Any]) -> list[dict[str, Any]]:
    """Cited passages that belong to this story. Quotes stay verbatim."""
    story_id = str(story.get("id") or story.get("us_ref") or "").strip()
    story_tokens = tokens(
        " ".join(
            str(story.get(field) or "")
            for field in ("title", "description", "acceptance_criteria")
        )
    )
    trace_sections = _trace_sections(kb, story_id)
    kept: list[dict[str, Any]] = []
    seen: set[str] = set()
    for section in kb.get("sections") or []:
        if not isinstance(section, dict):
            continue
        heading = str(section.get("heading") or "")
        locator = str(section.get("locator") or heading)
        if heading == "Preamble" or locator == "preamble":
            continue
        ids = {str(item) for item in (section.get("story_ids") or [])}
        mentioned = {str(item) for item in (section.get("mentioned_ids") or [])} | ids
        if story_id and ids and story_id not in ids:
            continue
        text = section_text(section, story_id)
        if not text.strip() or text.strip() == heading:
            continue
        reason = ""
        if story_id and story_id in ids:
            reason = "story_id"
        elif story_id and story_id in mentioned:
            reason = "story_id"
        elif _section_matches_trace(heading, locator, trace_sections):
            reason = "traceability"
        elif _FEATURE_WIDE.search(heading) and story_tokens and len(story_tokens & tokens(text)) >= 2:
            reason = "feature_rule"
        elif story_tokens and len(story_tokens & tokens(text)) >= 3 and not ids:
            reason = "vocabulary"
        if not reason:
            continue
        if locator in seen:
            continue
        seen.add(locator)
        kept.append(
            {
                "locator": locator,
                "heading": heading,
                "reason": reason,
                "story_ids": sorted(ids),
                "text": text,
                "source_path": str(kb.get("source_path") or ""),
                "feature_code": str(kb.get("feature_code") or ""),
            }
        )
    for rule in kb.get("rules") or []:
        if not isinstance(rule, dict):
            continue
        statement = str(rule.get("statement") or "").strip()
        rule_id = str(rule.get("id") or "").strip()
        locator = str(rule.get("locator") or rule_id)
        if not statement or locator in seen:
            continue
        ids = {str(item) for item in (rule.get("story_ids") or [])}
        reason = ""
        if story_id and story_id in ids:
            reason = "story_id"
        elif story_tokens and len(story_tokens & tokens(statement)) >= 3:
            reason = "vocabulary"
        elif not ids and story_tokens and len(story_tokens & tokens(statement)) >= 2:
            reason = "feature_rule"
        if not reason:
            continue
        seen.add(locator)
        kept.append(
            {
                "locator": locator,
                "heading": rule_id or "Business rule",
                "reason": reason,
                "story_ids": sorted(ids),
                "text": f"{rule_id}: {statement}" if rule_id else statement,
                "source_path": str(kb.get("source_path") or ""),
                "feature_code": str(kb.get("feature_code") or ""),
            }
        )
    return kept


def text_for_story(kb: dict[str, Any], story: dict[str, Any]) -> str:
    passages = passages_for_story(kb, story)
    if passages:
        return "\n\n".join(item["text"] for item in passages)
    return str(kb.get("full_text") or "")


def lookup(
    *,
    feature_title: str,
    story: dict[str, Any] | None = None,
    query: str = "",
    out_dir: Path | None = None,
) -> dict[str, Any]:
    kb = load_kb_for_feature(feature_title, out_dir)
    if kb is None:
        return {
            "matched": False,
            "feature_title": feature_title,
            "passages": [],
            "question_answers": [],
        }
    story = story or {}
    passages = passages_for_story(kb, story) if story else [
        {
            "locator": str(section.get("locator") or ""),
            "heading": str(section.get("heading") or ""),
            "reason": "feature",
            "text": section_text(section),
            "source_path": str(kb.get("source_path") or ""),
            "feature_code": str(kb.get("feature_code") or ""),
        }
        for section in kb.get("sections") or []
        if isinstance(section, dict)
    ]
    answers = answer_query(query, passages) if query.strip() else []
    return {
        "matched": True,
        "feature_title": feature_title,
        "feature_code": kb.get("feature_code"),
        "feature_name": kb.get("feature_name"),
        "source_path": kb.get("source_path"),
        "source_sha256": kb.get("source_sha256"),
        "passages": passages,
        "question_answers": answers,
    }


def answer_query(query: str, passages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return FDD passages that share the question's vocabulary. Do not invent an answer."""
    query_tokens = tokens(query)
    if len(query_tokens) < 2:
        return []
    scored: list[tuple[int, dict[str, Any]]] = []
    for passage in passages:
        text = str(passage.get("text") or "")
        shared = query_tokens & tokens(text)
        if len(shared) < 2:
            continue
        scored.append((len(shared), {**passage, "shared_tokens": sorted(shared)}))
    scored.sort(key=lambda item: (-item[0], str(item[1].get("locator") or "")))
    return [item[1] for item in scored[:8]]


def kb_is_current(kb: dict[str, Any] | None, source: Path) -> bool:
    if not kb or not source.is_file():
        return False
    return str(kb.get("source_sha256") or "") == sha256_file(source)


def catalog_is_current(fdd_dir: Path | None = None, out_dir: Path | None = None) -> bool:
    folder = fdd_dir or DEFAULT_FDD_DIR
    catalog = load_catalog(out_dir)
    documents = [row for row in catalog.get("documents") or [] if isinstance(row, dict)]
    files = sorted(path for path in folder.glob("*.docx") if not path.name.startswith("~$")) if folder.is_dir() else []
    if not files or len(files) != len(documents):
        return False
    by_name = {str(row.get("source_filename") or ""): row for row in documents}
    for path in files:
        row = by_name.get(path.name)
        if row is None:
            return False
        kb = load_kb(str(row.get("feature_code") or ""), out_dir)
        if not kb_is_current(kb, path):
            return False
    return True


def ensure_current(fdd_dir: Path | None = None, out_dir: Path | None = None) -> bool:
    """Rebuild the knowledge base when a Word file is new or replaced. Return True when current."""
    folder = fdd_dir or DEFAULT_FDD_DIR
    target = out_dir or DEFAULT_OUT
    if catalog_is_current(folder, target):
        return True
    if not folder.is_dir():
        return False
    from build_fdd_knowledge_base import build

    build(folder, target, scan=True)
    return catalog_is_current(folder, target)


def _trace_sections(kb: dict[str, Any], story_id: str) -> set[str]:
    found: set[str] = set()
    if not story_id:
        return found
    for row in kb.get("traceability") or []:
        if not isinstance(row, dict):
            continue
        if str(row.get("story_id") or "").strip() != story_id:
            continue
        raw = str(row.get("fdd_section") or "")
        for part in re.split(r"[;,]", raw):
            cleaned = part.strip()
            if cleaned:
                found.add(cleaned)
    return found


def _section_matches_trace(heading: str, locator: str, trace_sections: set[str]) -> bool:
    if not trace_sections:
        return False
    number = ""
    match = _SECTION_NUMBER.match(heading.strip())
    if match:
        number = match.group(1)
    for item in trace_sections:
        if item == number or heading.startswith(item) or locator.startswith(item):
            return True
        if number and (number == item or number.startswith(item + ".") or item.startswith(number + ".")):
            return True
    return False
