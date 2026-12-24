#!/usr/bin/env python3
"""Cursor-only requirement layer for /generate-test-cases-from-user-stories.

Reads user stories and optional SDD, FDD, TDD, customization, existing test
asset, process diagram, release note, code repo, ADO comment, and attachment files.
Writes a gap register, a clarification register, and a derived-rule register.
Does not modify those source files, and does not merge clarifications back
into a user story, description, or acceptance criteria.

Claude commands do not call this script.
"""
from __future__ import annotations

import argparse
import functools
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS = ROOT / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from msd_test_case_xlsx import acceptance_bullets  # noqa: E402
import open_dq_register  # noqa: E402
import oob_recipes  # noqa: E402
import fdd_knowledge_base  # noqa: E402
import security_structure_kb  # noqa: E402
import partner_intake_questionnaire_kb  # noqa: E402

COMMAND = "/generate-test-cases-from-user-stories"
SOURCE_TYPES = (
    "US",
    "AC",
    "SDD",
    "FDD",
    "TDD",
    "CUST",
    "ASSET",
    "DIAG",
    "REL",
    "ADO",
    "CQ",
    "BR",
    "OOB",
    "STD",
    "SEC",
    "QNR",
)
IMMUTABLE_FIELDS = ("id", "title", "description", "acceptance_criteria")
GAP_KINDS = (
    "missing_definition",
    "missing_condition",
    "missing_approval",
    "missing_validation",
    "missing_exception",
    "missing_alternate_flow",
    "missing_security",
    "missing_audit",
    "missing_integration",
    "missing_business_rule",
    "ambiguity",
    "contradiction",
    "unsettled_scope",
    "example_only_list",
)
# Full-step gaps withhold Act. Missing FDD and missing exception text do not.
NON_WITHHOLDING_KINDS = frozenset(
    {
        "missing_exception",
        "missing_exception_evidence",
        "design_document_missing_fdd",
        "design_document_unmatched",
    }
)

_AC_LEADING = re.compile(r"^(?:[-*•]|\d+[.)])\s+")
_SENTENCE = re.compile(r"(?<=[.!?])\s+")
_MODAL = re.compile(
    r"\b(must|shall|cannot|can't|must not|may not|only when|only if|is required|is not allowed|may only|not allowed)\b",
    re.I,
)
_NEGATION = re.compile(r"\b(not|cannot|can't|must not|may not|not allowed)\b", re.I)
_BANNED_QUESTION = re.compile(r"what rule governs when .+ is allowed\?", re.I)
_CLASSIFIED = re.compile(
    r"^(?:A|An|The)\s+(?P<subject>[A-Za-z][\w]*)\s+(?:is|are)\s+(?:classified|considered|known|referred to)\s+as\s+(?:an?\s+)?[\"']?(?P<term>[^\"'.]+)",
    re.I,
)
_DEFINED = re.compile(r"\b(means|defined as|definition is|criteria are|criteria is)\b", re.I)
_VALIDATION_REF = re.compile(
    r"\b(qualification criteria|validation rules?|thresholds?|(?:is|are|to be)\s+qualified)\b",
    re.I,
)
_CLICK_STEP = re.compile(r"\b(click|clicks|select|selects|open|opens)\b", re.I)
_THRESHOLD = re.compile(r"\b(greater than|less than|equal to|at least|at most)\b|\d", re.I)
_ELIGIBILITY = re.compile(
    r"\b(?P<subject>.{3,80}?)\s+may be\s+(?P<verb>reactivated|reinstated|overridden|waived)\b",
    re.I,
)
_ELIGIBILITY_WORD = re.compile(r"\b(eligib\w*|reactivat\w*|reinstat\w*)\b", re.I)
_CONDITION = re.compile(r"\b(when|if|only when|only if|criteria)\b", re.I)
_SECURITY_EVIDENCE = re.compile(
    r"\b("
    r"roles?|permissions?|authori[sz]ation|authori[sz]ed|"
    r"visibility|ownership|security|restrict\w*|privileged|privileges?|"
    r"assignable role|approval authority|assignment restriction"
    r")\b",
    re.I,
)
_ACCESS_WORD = re.compile(r"\baccess\b", re.I)
_NAV_ACCESS = re.compile(r"\baccess(?:es|ed|ing)?\s+the\b", re.I)
_SECURITY_DEFINED = re.compile(
    r"\b([A-Z][\w]+(?:\s+[A-Z][\w]+){0,4})\s+role\s+(?:is|are)\s+authorized\b",
    re.I,
)
_GENERIC_ACTOR = re.compile(
    r"\b(?:an?\s+)?(?:authorized|permitted|approved)\s+users?\b",
    re.I,
)
_ACTOR_IDENTITY = re.compile(
    r"\b(?:permission sets?|permissions?|security groups?|approval authority|assignable roles?|assignment restrictions?|roles?)\b",
    re.I,
)
_ACTION_VERB = re.compile(r"\b(create|view|update|assign|delete|scrap|approve|reactivate)\w*\b", re.I)
_GEO_TOPIC = re.compile(r"\bgeograph\w*\b", re.I)
_GEO_ASSIGN = re.compile(r"\b(assign\w*|district manager)\b", re.I)
_GEO_ATTR = re.compile(
    r"\b(zip|postal|postcode|state|country|city|county|territory|latitude|longitude|coverage)\b|"
    r"\bfor that geography\b",
    re.I,
)
_NAMED_LIST = re.compile(
    r"\b[A-Za-z][\w/-]*(?:,\s+[A-Za-z][\w/-]*)+,\s+and\s+[A-Za-z]",
    re.I,
)
_PASSIVE_RESULT = re.compile(
    r"\b(?:is|are|was|were|be)\s+(?P<verb>checked|validated|blocked|denied|rejected|approved|assigned|routed|scored|calculated|restricted|prevented)\b",
    re.I,
)
_OBSERVABLE_RESULT = re.compile(
    r"\b(error|message|warning|notification|alert|dialog|toast|displays?|shows?|appears?|highlighted|confirmation)\b"
    r"|\breceives?\s+(?:a|an)\s+(?:validation\s+)?(?:error|message|warning)\b",
    re.I,
)
_WEIGHT_DEFINED = re.compile(
    r"\b(?:greater than|less than|at least|at most|below\s+\d+|weight(?:ing)?\s+(?:of\s+)?\d+)\b|\d+\s*\+",
    re.I,
)
_TIER_VALUES = re.compile(r"\btier\s*\d+\b|\b(gold|silver|bronze|platinum)\b", re.I)
_APPROVAL = re.compile(r"\b(approval|approved by|requires approval|pending approval|is approved)\b", re.I)
_REJECTION = re.compile(r"\b(reject\w*|denied|declin\w*|not approved)\b", re.I)
_SYNC = re.compile(r"\b(synchron\w*|integrat\w*)\b", re.I)
_SYNC_PARTIES = re.compile(
    r"(?P<left>[A-Z][\w.]*(?:\s+[A-Z0-9][\w.]*)*)\s+to\s+(?P<right>[A-Z][\w.]*(?:\s+[A-Z0-9][\w.]*)*)",
)
_DATA = re.compile(r"\b(data element|fields?|attributes?|columns?|payload)\b", re.I)
_FAILURE = re.compile(r"\b(fail\w*|error|retry|unsuccessful)\b", re.I)
_DUPLICATE = re.compile(r"\bduplicate\s+(?P<noun>[A-Za-z][\w]*)\b", re.I)
_OUTCOME = re.compile(r"\b(merge|reject|notify|block|skip|ignore|cancel)\w*\b", re.I)
_CUES: tuple[tuple[str, re.Pattern[str], str], ...] = (
    ("missing_approval", re.compile(r"\bapprov", re.I), "approval"),
    ("missing_validation", re.compile(r"\bvalidat", re.I), "validation"),
    ("missing_exception", re.compile(r"\b(exception|error|fail(?:s|ed|ure)?|reject(?:s|ed|ion)?)\b", re.I), "the exception"),
    ("missing_alternate_flow", re.compile(r"\b(alternate|alternative|otherwise)\b", re.I), "the alternate flow"),
    ("missing_security", re.compile(r"\b(permission|security role|not authori[sz]ed|unauthori[sz]ed)\b", re.I), "permission"),
    ("missing_audit", re.compile(r"\b(audit|compliance)\b", re.I), "the audit requirement"),
    ("missing_integration", re.compile(r"\b(integrat(?:e|ion|ed)|interface)\b", re.I), "the integration"),
    (
        "missing_business_rule",
        re.compile(r"\b(calculat(?:e|ion)|formula|threshold|greater than|less than|equal to)\b", re.I),
        "the calculation or threshold",
    ),
)
_WHEN_IN_SCOPE = re.compile(
    r"\bwhen\s+(?:the\s+)?(?P<subject>.+?)\s+is\s+in\s+scope\b",
    re.I,
)
_EXAMPLE_CUE = re.compile(r"(?:e\.g\.|eg\.|\bfor example\b)", re.I)
_AGREED_LIST = re.compile(r"\b(?:agreed|key kpis?|kpis?)\b", re.I)
_STOP = frozenset(
    """
    a an the and or for with from that this user can may must shall not cannot
    before after into only than greater less equal have has been were was are
    when where what which who how its their they them then than into onto per
    will would should into via each all any such
    """.split()
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    if path.is_dir():
        digest.update(str(path.resolve()).encode("utf-8"))
        return digest.hexdigest()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def _read_text(path: Path) -> str:
    if path.is_dir():
        names = sorted(
            item.name
            for item in path.iterdir()
            if item.is_file() and item.suffix.lower() in {".md", ".txt", ".json", ".csv"}
        )
        listing = ", ".join(names[:40])
        return (
            f"Code repository path supplied as read-only evidence: {path}. "
            f"Top-level text files: {listing or '(none)'}. "
            "No business rule is taken from the repository unless a cited file is also supplied."
        )
    if path.suffix.lower() == ".docx":
        return _drop_scan_hit_lines(path, _docx_text(path))
    if path.suffix.lower() in {".xlsx", ".xlsm"}:
        return _drop_scan_hit_lines(path, _xlsx_text(path))
    if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".vsdx", ".vsd"}:
        return f"Binary supplement supplied as read-only evidence: {path.name}."
    return _drop_scan_hit_lines(path, path.read_text(encoding="utf-8"))


def _xlsx_text(path: Path) -> str:
    """Read every sheet of a workbook as cited cell text. The source file stays unmodified."""
    from openpyxl import load_workbook

    book = load_workbook(path, data_only=True, read_only=True)
    lines: list[str] = []
    for name in book.sheetnames:
        lines.append(f"Sheet {name}")
        for row in book[name].iter_rows(values_only=True):
            cells = [str(value).strip() for value in row if value is not None and str(value).strip()]
            if cells:
                lines.append(" | ".join(cells))
    book.close()
    return "\n".join(lines)


# Lines that `scripts/intake-safety-scan.py` flags are left out of the corpus. The rest of the file is
# read. The source file is never modified. Each skipped line is recorded by number and label only.
SCAN_SKIPPED: dict[str, list[dict[str, Any]]] = {}
_SCAN_PATTERNS: list[tuple[re.Pattern[str], str, str]] | None = None


def _scan_patterns() -> list[tuple[re.Pattern[str], str, str]]:
    global _SCAN_PATTERNS
    if _SCAN_PATTERNS is None:
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            "intake_safety_scan", Path(__file__).resolve().parent / "intake-safety-scan.py"
        )
        if spec is None or spec.loader is None:
            raise SystemExit("cannot load scripts/intake-safety-scan.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        patterns: list[tuple[re.Pattern[str], str, str]] = []
        for rx, label in module.INJECTION:
            patterns.append((re.compile(rx, re.IGNORECASE), label, "injection"))
        for rx, label in module.PII:
            patterns.append((re.compile(rx), label, "pii"))
        _SCAN_PATTERNS = patterns
    return _SCAN_PATTERNS


def _drop_scan_hit_lines(path: Path, text: str) -> str:
    """Drop each line the intake-safety scan flags. Keep every other line."""
    kept: list[str] = []
    skipped: list[dict[str, Any]] = []
    for number, line in enumerate(text.split("\n"), start=1):
        hit = next(((label, kind) for rx, label, kind in _scan_patterns() if rx.search(line)), None)
        if hit:
            skipped.append({"line": number, "label": hit[0], "class": hit[1]})
        else:
            kept.append(line)
    if skipped:
        SCAN_SKIPPED[str(path)] = skipped
    return "\n".join(kept)


def _docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as package:
        xml = package.read("word/document.xml")
    root = ElementTree.fromstring(xml)
    chunks: list[str] = []
    for node in root.iter():
        if node.tag.endswith("}t") and node.text:
            chunks.append(node.text)
        elif node.tag.endswith("}p"):
            chunks.append("\n")
    return re.sub(r"\n{3,}", "\n\n", "".join(chunks)).strip()


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit(f"{path} must be a JSON object")
    return payload


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _stories_of(payload: dict[str, Any]) -> list[dict[str, Any]]:
    stories = payload.get("stories")
    if not isinstance(stories, list):
        raise SystemExit("source stories JSON must contain a stories array")
    return [dict(story) for story in stories if isinstance(story, dict)]


def _immutable(story: dict[str, Any]) -> dict[str, str]:
    return {field: str(story.get(field) or "") for field in IMMUTABLE_FIELDS}


@functools.lru_cache(maxsize=64)
def _sentences_tuple(cleaned: str) -> tuple[str, ...]:
    return tuple(part.strip() for part in _SENTENCE.split(cleaned) if part.strip())


def _sentences(text: str) -> list[str]:
    """Split once per distinct text. An SDD in the context is searched for every story sentence."""
    cleaned = str(text or "").strip()
    if not cleaned:
        return []
    return list(_sentences_tuple(cleaned))


def _tokens(text: str) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z0-9]+", text.lower())
        if len(token) > 3 and token not in _STOP
    }


def _pad(prefix: str, number: int) -> str:
    return f"{prefix}-{number:03d}"


def _us_ref(story: dict[str, Any], index: int) -> str:
    story_id = str(story.get("id") or "").strip()
    if story_id:
        return story_id
    return _pad("US", index)


def _safe_id(value: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-")
    return cleaned or "ITEM"


def file_hash_manifest(paths: list[Path]) -> dict[str, Any]:
    files = []
    for path in paths:
        if path.is_dir():
            files.append(
                {
                    "path": str(path),
                    "sha256": _sha256(path),
                    "bytes": 0,
                }
            )
            continue
        if not path.is_file():
            raise SystemExit(f"input is not a file: {path}")
        files.append(
            {
                "path": str(path),
                "sha256": _sha256(path),
                "bytes": path.stat().st_size,
            }
        )
    return {"schema_version": "1.0", "files": files}


def _supplement_from_text(source_type: str, supplement_id: str, path: Path, text: str) -> dict[str, Any]:
    return {
        "id": supplement_id,
        "source_type": source_type,
        "path": str(path),
        "sha256": _sha256(path) if path.exists() else "",
        "text": text,
    }


def _ado_supplements(path: Path) -> list[dict[str, Any]]:
    raw = path.read_text(encoding="utf-8")
    stripped = raw.strip()
    if stripped.startswith("{") or stripped.startswith("["):
        payload = json.loads(stripped)
        rows = payload if isinstance(payload, list) else [payload]
        supplements = []
        for index, row in enumerate(rows, start=1):
            if isinstance(row, str):
                text = row.strip()
            elif isinstance(row, dict):
                text = str(row.get("text") or row.get("comment") or row.get("body") or "").strip()
            else:
                text = ""
            if text:
                supplements.append(_supplement_from_text("ADO", _pad("ADO", index), path, text))
        return supplements
    return [_supplement_from_text("ADO", "ADO-001", path, raw)]


def _consultant_supplements(path: Path) -> list[dict[str, Any]]:
    from msd_test_case_xlsx import extract_stories
    from msd_test_case_xlsx_layout import load_rulebook

    payload = extract_stories(
        path,
        load_rulebook(ROOT / "docs" / "intake" / "user-story-csv-rulebook.yaml"),
        load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"),
    )
    supplements = []
    for index, story in enumerate(_stories_of(payload), start=1):
        text = "\n".join(
            part
            for part in (
                str(story.get("title") or "").strip(),
                str(story.get("description") or "").strip(),
                str(story.get("acceptance_criteria") or "").strip(),
            )
            if part
        )
        if text:
            supplements.append(_supplement_from_text("US", _pad("CONS", index), path, text))
    return supplements


def _scoped_design_supplements(
    design_index: dict[str, Any],
    *,
    skip_sdd: bool,
    skip_fdd: bool,
) -> tuple[list[dict[str, Any]], list[Path]]:
    """One supplement per file, limited to the story locators the resolver named."""
    grouped: dict[tuple[str, str], list[str]] = {}
    for row in design_index.get("stories") or []:
        if not isinstance(row, dict):
            continue
        locator = str(row.get("source_locator") or "")
        if not locator:
            continue
        pairs = []
        if not skip_sdd:
            sdd_paths = row.get("sdds") if isinstance(row.get("sdds"), list) else None
            if sdd_paths:
                for raw in sdd_paths:
                    pairs.append(("SDD", raw))
            else:
                pairs.append(("SDD", row.get("sdd")))
        if not skip_fdd:
            fdd_paths = row.get("fdds") if isinstance(row.get("fdds"), list) else None
            if fdd_paths:
                for raw in fdd_paths:
                    pairs.append(("FDD", raw))
            else:
                pairs.append(("FDD", row.get("fdd")))
        if not skip_sdd:
            for raw in row.get("tdds") or ([row.get("tdd")] if row.get("tdd") else []):
                pairs.append(("TDD", raw))
            for raw in row.get("customizations") or ([row.get("customization")] if row.get("customization") else []):
                pairs.append(("CUST", raw))
        for role, raw_path in pairs:
            if not raw_path:
                continue
            grouped.setdefault((role, str(raw_path)), []).append(locator)
    supplements: list[dict[str, Any]] = []
    paths: list[Path] = []
    counters = {"SDD": 0, "FDD": 0, "TDD": 0, "CUST": 0}
    for (role, raw_path), locators in grouped.items():
        counters[role] += 1
        path = Path(raw_path)
        text = _fdd_kb_full_text(path) if role == "FDD" else ""
        supplement = _supplement_from_text(role, _pad(role, counters[role]), path, text or _read_text(path))
        supplement["applies_to_locators"] = locators
        supplements.append(supplement)
        paths.append(path)
    return supplements, paths


def build_corpus(
    stories_payload: dict[str, Any],
    *,
    stories_path: Path,
    excel_path: Path | None = None,
    sdd_path: Path | None = None,
    fdd_path: Path | None = None,
    tdd_path: Path | None = None,
    customization_path: Path | None = None,
    existing_test_asset_paths: list[Path] | None = None,
    process_diagram_paths: list[Path] | None = None,
    release_notes_path: Path | None = None,
    code_repo_path: Path | None = None,
    ado_path: Path | None = None,
    attachment_paths: list[Path] | None = None,
    consultant_excel: Path | None = None,
    design_index: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Copy story fields by value. The returned corpus is not written back to the source."""
    stories: list[dict[str, Any]] = []
    for index, story in enumerate(_stories_of(stories_payload), start=1):
        us_ref = _us_ref(story, index)
        bullets = acceptance_bullets(str(story.get("acceptance_criteria") or ""))
        acceptance_items = []
        for bullet_index, bullet in enumerate(bullets, start=1):
            acceptance_items.append(
                {
                    "id": f"AC-{_safe_id(us_ref)}-{bullet_index:02d}",
                    "text": bullet,
                    "story_locator": str(story.get("source_locator") or ""),
                    "us_ref": us_ref,
                }
            )
        copied = dict(story)
        copied["us_ref"] = us_ref
        copied["acceptance_items"] = acceptance_items
        stories.append(copied)

    supplements: list[dict[str, Any]] = []
    if sdd_path is not None:
        supplements.append(_supplement_from_text("SDD", "SDD-001", sdd_path, _read_text(sdd_path)))
    if fdd_path is not None:
        supplements.append(
            _supplement_from_text("FDD", "FDD-001", fdd_path, _fdd_kb_full_text(fdd_path) or _read_text(fdd_path))
        )
    if tdd_path is not None:
        supplements.append(_supplement_from_text("TDD", "TDD-001", tdd_path, _read_text(tdd_path)))
    if customization_path is not None:
        supplements.append(_supplement_from_text("CUST", "CUST-001", customization_path, _read_text(customization_path)))
    for index, path in enumerate(existing_test_asset_paths or [], start=1):
        supplements.append(_supplement_from_text("ASSET", _pad("ASSET", index), path, _read_text(path)))
    for index, path in enumerate(process_diagram_paths or [], start=1):
        supplements.append(_supplement_from_text("DIAG", _pad("DIAG", index), path, _read_text(path)))
    if release_notes_path is not None:
        supplements.append(_supplement_from_text("REL", "REL-001", release_notes_path, _read_text(release_notes_path)))
    if code_repo_path is not None:
        supplements.append(_supplement_from_text("CUST", "CUST-REPO", code_repo_path, _read_text(code_repo_path)))
    if ado_path is not None:
        supplements.extend(_ado_supplements(ado_path))
    for index, path in enumerate(attachment_paths or [], start=1):
        supplements.append(_supplement_from_text("ATT", _pad("ATT", index), path, _read_text(path)))
    if consultant_excel is not None:
        supplements.extend(_consultant_supplements(consultant_excel))
    design_paths: list[Path] = []
    if design_index:
        scoped, design_paths = _scoped_design_supplements(
            design_index,
            skip_sdd=sdd_path is not None,
            skip_fdd=fdd_path is not None,
        )
        supplements.extend(scoped)
    security_paths: list[Path] = []
    security_supplement = _security_supplement(stories)
    if security_supplement:
        supplements.append(security_supplement)
        source = Path(str(security_supplement.get("path") or ""))
        if source.is_file():
            security_paths.append(source)
    questionnaire_paths: list[Path] = []
    questionnaire_supplement = _questionnaire_supplement(stories)
    if questionnaire_supplement:
        supplements.append(questionnaire_supplement)
        source = Path(str(questionnaire_supplement.get("path") or ""))
        if source.is_file():
            questionnaire_paths.append(source)

    hashed = [stories_path]
    for candidate in (
        excel_path,
        sdd_path,
        fdd_path,
        tdd_path,
        customization_path,
        release_notes_path,
        code_repo_path,
        ado_path,
        consultant_excel,
        *(attachment_paths or []),
        *(existing_test_asset_paths or []),
        *(process_diagram_paths or []),
        *design_paths,
        *security_paths,
        *questionnaire_paths,
    ):
        if candidate is not None:
            hashed.append(candidate)
    return {
        "schema_version": "1.0",
        "immutable": True,
        "stories_path": str(stories_path),
        "stories": stories,
        "supplements": supplements,
        "design_resolution": design_index or {"stories": [], "findings": []},
        "scan_skipped_lines": {path: list(rows) for path, rows in SCAN_SKIPPED.items()},
        "input_hashes": file_hash_manifest(hashed),
    }


_SDD_EXCERPT_MAX_SENTENCES = 60
_SDD_MIN_SHARED_TOKENS = 3
_SDD_WHOLE_TEXT_MAX_CHARS = 20000


def _design_excerpt(story: dict[str, Any], text: str) -> str:
    """Keep the solution-design sentences that speak about this story.

    The SDD is the application knowledge base: one file covers every feature. Analysing the whole
    file against one story raises thousands of unrelated gaps and false contradictions, so the
    story reads only the passages that share its vocabulary. The file stays unmodified.
    """
    story_tokens = (
        _tokens(str(story.get("title") or ""))
        | _tokens(str(story.get("description") or ""))
        | _tokens(str(story.get("acceptance_criteria") or ""))
    )
    if len(text) <= _SDD_WHOLE_TEXT_MAX_CHARS:
        return text
    if not story_tokens:
        return ""
    scored: list[tuple[int, int, str]] = []
    for position, sentence in enumerate(_sentences(text)):
        shared = len(story_tokens & _tokens(sentence))
        if shared >= _SDD_MIN_SHARED_TOKENS:
            scored.append((shared, position, sentence))
    scored.sort(key=lambda item: (-item[0], item[1]))
    kept = sorted(scored[:_SDD_EXCERPT_MAX_SENTENCES], key=lambda item: item[1])
    return "\n".join(sentence for _shared, _position, sentence in kept)


_STORY_ID = re.compile(r"\b\d{5,7}\b")


def _security_supplement(stories: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Attach the CRM security structure when any story is a CRM story."""
    if not any(security_structure_kb.story_is_crm(story) for story in stories if isinstance(story, dict)):
        return None
    if not security_structure_kb.ensure_current():
        return None
    kb = security_structure_kb.load_kb()
    workbook = security_structure_kb.find_workbook()
    if not kb or workbook is None:
        return None
    locators = [
        str(story.get("source_locator") or "")
        for story in stories
        if isinstance(story, dict) and security_structure_kb.story_is_crm(story)
    ]
    text = "\n".join(
        [
            f"CRM security structure source: {kb.get('source_path')}.",
            f"Document status: {kb.get('document_status')}.",
            *(str(item) for item in kb.get("access_principles") or []),
            *(
                f"Persona {row.get('persona')}: security role {row.get('security_role') or row.get('v2_security_role') or '(not listed)'}."
                for row in kb.get("personas") or []
            ),
            *(str(row.get("statement") or "") for row in kb.get("conflicts") or []),
            *(
                [
                    "The operator waived the listed visible-sheet Security Structure gaps. "
                    "Do not invent the missing fact. A conflicted or unsettled privilege stays unpicked."
                ]
                if security_structure_kb.waiver_is_current(kb)
                else []
            ),
        ]
    )
    supplement = _supplement_from_text("SEC", "SEC-001", workbook, text)
    supplement["applies_to_locators"] = [locator for locator in locators if locator]
    supplement["knowledge_base"] = str(security_structure_kb.kb_json_path())
    return supplement


def _questionnaire_supplement(stories: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Attach the partner intake questionnaire when a story is about that form."""
    matched = [
        story
        for story in stories
        if isinstance(story, dict) and partner_intake_questionnaire_kb.story_matches(story)
    ]
    if not matched:
        return None
    if not partner_intake_questionnaire_kb.ensure_current():
        return None
    kb = partner_intake_questionnaire_kb.load_kb()
    workbook = partner_intake_questionnaire_kb.find_workbook()
    if not kb or workbook is None:
        return None
    locators = [str(story.get("source_locator") or "") for story in matched]
    text = "\n".join(partner_intake_questionnaire_kb.text_for_story(kb, story) for story in matched)
    supplement = _supplement_from_text("QNR", "QNR-001", workbook, text)
    supplement["applies_to_locators"] = [locator for locator in locators if locator]
    supplement["knowledge_base"] = str(partner_intake_questionnaire_kb.kb_json_path())
    return supplement


def _fdd_kb_full_text(path: Path) -> str:
    """Structured FDD text from the knowledge base when the Word file hash still matches."""
    kb = fdd_knowledge_base.load_kb_for_docx(path)
    if not kb:
        return ""
    return str(kb.get("full_text") or "")


def _fdd_kb_story_text(story: dict[str, Any], path: str | Path | None) -> str:
    if not path:
        return ""
    kb = fdd_knowledge_base.load_kb_for_docx(Path(path))
    if not kb:
        return ""
    return fdd_knowledge_base.text_for_story(kb, story)


def _fdd_excerpt(story: dict[str, Any], text: str, peers: list[dict[str, Any]]) -> str:
    """Keep the functional-design sentences that belong to this story.

    A sentence belongs to a story when it names that story's id. A sentence that names only other
    stories does not. A sentence that names no story belongs to the peer story whose title,
    description, and criteria share the most words with it (ties go to every tied story, minimum
    three shared words). The file stays unmodified.
    """
    def story_tokens(item: dict[str, Any]) -> set[str]:
        return (
            _tokens(str(item.get("title") or ""))
            | _tokens(str(item.get("description") or ""))
            | _tokens(str(item.get("acceptance_criteria") or ""))
        )

    own_id = str(story.get("us_ref") or story.get("id") or "").strip()
    peer_ids = {str(p.get("us_ref") or p.get("id") or "").strip() for p in peers} - {""}
    own_tokens = story_tokens(story)
    peer_tokens = [story_tokens(p) for p in peers]
    kept: list[str] = []
    for sentence in _sentences(text):
        named = set(_STORY_ID.findall(sentence))
        if own_id and own_id in named:
            kept.append(sentence)
            continue
        if named & peer_ids:
            continue
        words = _tokens(sentence)
        shared = len(own_tokens & words)
        if shared < _SDD_MIN_SHARED_TOKENS:
            continue
        best = max((len(tokens & words) for tokens in peer_tokens), default=0)
        if shared >= best:
            kept.append(sentence)
    return "\n".join(kept)


def _related_supplements(
    story: dict[str, Any],
    supplements: list[dict[str, Any]],
    peers: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Supplements for one story. With `peers`, a scoped FDD is cut to the sentences that belong to it."""
    locator = str(story.get("source_locator") or "")
    title_tokens = _tokens(str(story.get("title") or "")) | _tokens(str(story.get("description") or ""))
    related = []
    for supplement in supplements:
        scope = supplement.get("applies_to_locators")
        if isinstance(scope, list):
            if locator in scope:
                if str(supplement.get("source_type") or "") == "SDD":
                    excerpt = _design_excerpt(story, str(supplement.get("text") or ""))
                    if not excerpt:
                        continue
                    supplement = {**supplement, "text": excerpt, "excerpt": True}
                elif str(supplement.get("source_type") or "") == "SEC":
                    kb = security_structure_kb.load_kb()
                    if kb:
                        supplement = {
                            **supplement,
                            "text": security_structure_kb.text_for_story(kb, story),
                            "excerpt": True,
                        }
                elif str(supplement.get("source_type") or "") == "QNR":
                    kb = partner_intake_questionnaire_kb.load_kb()
                    if kb:
                        supplement = {
                            **supplement,
                            "text": partner_intake_questionnaire_kb.text_for_story(kb, story),
                            "excerpt": True,
                        }
                elif str(supplement.get("source_type") or "") == "FDD":
                    kb_text = _fdd_kb_story_text(story, supplement.get("path"))
                    if kb_text:
                        supplement = {**supplement, "text": kb_text, "excerpt": True}
                    elif peers:
                        excerpt = _fdd_excerpt(story, str(supplement.get("text") or ""), peers)
                        if not excerpt:
                            continue
                        supplement = {**supplement, "text": excerpt, "excerpt": True}
                related.append(supplement)
            continue
        if title_tokens and title_tokens & _tokens(str(supplement.get("text") or "")):
            related.append(supplement)
    return related


_DOCUMENT_BOILERPLATE = re.compile(
    r"\b(copyright|all rights reserved|written permission|sign[- ]?off|document control|"
    r"revision history|version history|document history|distribution list|confidential(?:ity)? notice)\b",
    re.I,
)


def _is_document_boilerplate(sentence: str) -> bool:
    """Cover-page, sign-off, and notice text is not a requirement. Do not open a gap from it."""
    return bool(_DOCUMENT_BOILERPLATE.search(sentence or ""))


def _labeled_sentences(story: dict[str, Any], supplements: list[dict[str, Any]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    locator = str(story.get("source_locator") or "")
    us_ref = str(story.get("us_ref") or "")
    for field, source_name in (("title", "User Story"), ("description", "User Story")):
        for sentence in _sentences(str(story.get(field) or "")):
            rows.append(
                {
                    "sentence": sentence,
                    "source": source_name,
                    "source_type": "US",
                    "source_id": us_ref,
                    "source_locator": locator,
                    "document_id": f"story:{locator}:{field}",
                }
            )
    for item in story.get("acceptance_items") or []:
        if not isinstance(item, dict):
            continue
        text = str(item.get("text") or "").strip()
        if text:
            rows.append(
                {
                    "sentence": text,
                    "source": "Acceptance Criteria",
                    "source_type": "AC",
                    "source_id": str(item.get("id") or ""),
                    "source_locator": locator,
                    "document_id": f"ac:{item.get('id')}",
                }
            )
    for supplement in supplements:
        source_type = str(supplement.get("source_type") or "")
        source_name = {
            "SDD": "SDD",
            "FDD": "FDD",
            "TDD": "TDD",
            "CUST": "Customization",
            "SEC": "Security Structure",
            "QNR": "Partner Intake Questionnaire",
            "ASSET": "Existing test asset",
            "DIAG": "Process diagram",
            "REL": "Release notes",
            "ADO": "ADO Comment",
            "ATT": "Attachment",
            "US": "Consultant story",
        }.get(source_type, source_type)
        for sentence in _sentences(str(supplement.get("text") or "")):
            if _is_document_boilerplate(sentence):
                continue
            rows.append(
                {
                    "sentence": sentence,
                    "source": source_name,
                    "source_type": source_type,
                    "source_id": str(supplement.get("id") or ""),
                    "source_locator": str(supplement.get("path") or ""),
                    "document_id": str(supplement.get("id") or ""),
                }
            )
    return rows


def _covered_by_acceptance(sentence: str, acceptance: str) -> bool:
    return sentence.strip() in acceptance


def _contradictions(rows: list[dict[str, str]]) -> list[tuple[dict[str, str], dict[str, str]]]:
    """Pairs that share most words and differ in negation.

    Tokens and negation are computed once per sentence and only opposite-negation sentences that
    share a word are compared. A 500 KB solution design in the context stays tractable. The pairs
    and their order are the same as comparing every sentence with every later one.
    """
    tokens = [_tokens(row["sentence"]) for row in rows]
    negated = [bool(_NEGATION.search(row["sentence"])) for row in rows]
    postings: dict[bool, dict[str, list[int]]] = {True: {}, False: {}}
    for index, row_tokens in enumerate(tokens):
        bucket = postings[negated[index]]
        for token in row_tokens:
            bucket.setdefault(token, []).append(index)
    found: list[tuple[dict[str, str], dict[str, str]]] = []
    for left_index, left in enumerate(rows):
        left_tokens = tokens[left_index]
        if len(left_tokens) < 3:
            continue
        counts: dict[int, int] = {}
        opposite = postings[not negated[left_index]]
        for token in left_tokens:
            for right_index in opposite.get(token, ()):
                if right_index > left_index:
                    counts[right_index] = counts.get(right_index, 0) + 1
        for right_index in sorted(counts):
            shared = counts[right_index]
            if shared < 3:
                continue
            right = rows[right_index]
            if left["document_id"] == right["document_id"]:
                continue
            union = len(left_tokens) + len(tokens[right_index]) - shared
            if not union or shared / union < 0.55:
                continue
            found.append((left, right))
    return found


def _has_security_evidence(sentence: str) -> bool:
    """True only when the sentence itself names access, permission, or authorization."""
    if _SECURITY_EVIDENCE.search(sentence):
        return True
    return bool(_ACCESS_WORD.search(sentence) and not _NAV_ACCESS.search(sentence))


def _generic_actor_only(sentence: str) -> bool:
    """True when a generic authorized, permitted, or approved user is the only actor."""
    if not _GENERIC_ACTOR.search(sentence):
        return False
    remainder = _GENERIC_ACTOR.sub(" ", sentence)
    return not _ACTOR_IDENTITY.search(remainder) and not _SECURITY_DEFINED.search(sentence)


def _authorization_coverage_rule(sentence: str) -> str:
    """Record both actors without asking which role the generic phrase means."""
    if not _generic_actor_only(sentence):
        return ""
    return (
        "Cover this action for a generic authorized user and for a generic unauthorized user. "
        "Do not name a role, permission set, security group, or approval authority. "
        f"Source statement: {sentence.strip()}"
    )


def _security_structure_answers(sentence: str, context: str) -> bool:
    """True when the CRM security structure names the role and the sheets do not conflict."""
    if "CRM security structure source:" not in context:
        return False
    if "Conflict:" in context and not security_structure_kb.waiver_is_current():
        return False
    personas = security_structure_kb.match_personas(sentence)
    if not personas:
        return False
    kb = security_structure_kb.load_kb()
    if not kb:
        return False
    return all(security_structure_kb.settled_security_role(kb, persona) for persona in personas)


def _questionnaire_answers(sentence: str, question: str, context: str) -> bool:
    """True when the partner intake questionnaire states the missing fact and no conflict covers it."""
    if "Partner intake questionnaire source:" not in context:
        return False
    kb = partner_intake_questionnaire_kb.load_kb()
    if not kb:
        return False
    return partner_intake_questionnaire_kb.answers_gap(kb, sentence, question)


def _security_question(sentence: str) -> str:
    """Ask who is allowed only when the requirement cannot be tested without that identity."""
    if _generic_actor_only(sentence) or _SECURITY_DEFINED.search(sentence):
        return ""
    if not _has_security_evidence(sentence):
        return ""
    if (
        re.search(r"\bleads?\b", sentence, re.I)
        and re.search(r"\bregion\b", sentence, re.I)
        and re.search(r"\b(restrict\w*|access|authori[sz]\w*)\b", sentence, re.I)
    ):
        return "Which roles can view, create, edit, assign, and delete leads within each region?"
    verbs: list[str] = []
    for verb in _ACTION_VERB.findall(sentence):
        word = verb.lower()
        if word not in verbs:
            verbs.append(word)
    if verbs:
        return f"Which roles can {', '.join(verbs)}?"
    return f'Which roles or permissions apply to "{sentence.strip()}"?'


def _named_list(text: str) -> bool:
    return bool(_NAMED_LIST.search(text))


def _geography_question(sentence: str, context: str) -> str:
    """Ask for geographic attributes only when assignment or routing by geography states none."""
    assigns = bool(_GEO_ASSIGN.search(sentence) or re.search(r"\brout\w*\b", sentence, re.I))
    if not (_GEO_TOPIC.search(sentence) and assigns):
        return ""
    if _GEO_ATTR.search(context):
        return ""
    if re.search(r"\bdistrict manager\b", context, re.I):
        return "What geographic attributes determine district manager assignment?"
    return "Which geographic attributes determine lead assignment?"


def _fields_listed(context: str) -> bool:
    for part in _sentences(context):
        if re.search(r"\b(?:mandatory|required)\s+fields?\b", part, re.I) and _named_list(part):
            return True
    return False


@functools.lru_cache(maxsize=64)
def _validation_stated_in(context: str) -> bool:
    return any(
        _VALIDATION_REF.search(part) and (_THRESHOLD.search(part) or _MODAL.search(part)) for part in _sentences(context)
    ) or _criteria_listed(context)


@functools.lru_cache(maxsize=64)
def _criteria_listed(context: str) -> bool:
    for part in _sentences(context):
        if re.search(r"\b(qualif\w*|criteria|eligib\w*)\b", part, re.I) and _named_list(part):
            return True
    return False


def _scoring_question(sentence: str, context: str) -> str:
    if not re.search(r"\b(scor\w*|prioriti[sz]\w*)\b", sentence, re.I):
        return ""
    criteria = any(
        re.search(r"\b(scor\w*|prioriti[sz]\w*|criteria)\b", part, re.I) and _named_list(part)
        for part in _sentences(context)
    )
    weights = bool(_WEIGHT_DEFINED.search(context))
    if criteria and weights:
        return ""
    if not criteria and not weights:
        return "What scoring criteria and weighting determine lead priority?"
    if not weights:
        return "What weighting determines lead priority?"
    return "What scoring criteria determine lead priority?"


def _execution_questions(sentence: str, context: str) -> list[tuple[str, str, str]]:
    """Ask only for a referenced list or rule the story does not already state."""
    found: list[tuple[str, str, str]] = []
    if re.search(r"\b(?:mandatory|required)\s+fields?\b", sentence, re.I) and not _fields_listed(context):
        if re.search(r"\bqualification\b", sentence, re.I):
            question = "Which fields are mandatory before qualification?"
        elif re.search(r"\brequired\s+fields?\b", sentence, re.I):
            question = "Which fields are required?"
        else:
            question = "Which fields are mandatory?"
        found.append(("missing_business_rule", "A field list is referenced and the fields are not stated.", question))
    scoring = _scoring_question(sentence, context)
    if scoring:
        found.append(("missing_business_rule", "Scoring or priority is referenced and the criteria are not stated.", scoring))
    elif re.search(r"\bweightings?\b", sentence, re.I) and not _WEIGHT_DEFINED.search(context):
        found.append(
            (
                "missing_business_rule",
                "Weighting is referenced and the weights are not stated.",
                "What weighting determines lead priority?",
            )
        )
    elif re.search(r"\bprioriti[sz]ation criteria\b", sentence, re.I) and not _criteria_listed(context):
        found.append(
            (
                "missing_business_rule",
                "Prioritization criteria are referenced and the criteria are not stated.",
                "What scoring criteria and weighting determine lead priority?",
            )
        )
    if re.search(r"\bclassif\w+\b", sentence, re.I) and re.search(r"\btier\b", sentence, re.I) and not _TIER_VALUES.search(context):
        if re.search(r"\bopportunit", sentence, re.I):
            question = "What values and criteria determine opportunity classification tiers?"
        else:
            question = "What values and criteria determine classification tiers?"
        found.append(("missing_definition", "Classification tiers are referenced and the values are not stated.", question))
    if re.search(r"\bstatus(?:es)?\s+map\w*\b|\bstatus mappings?\b", sentence, re.I) and not re.search(
        r"\b[A-Za-z]+\s+maps?\s+to\s+[A-Za-z]+,", sentence, re.I
    ):
        found.append(("missing_business_rule", "A status mapping is referenced and the status values are not stated.", "Which status values are mapped?"))
    if re.search(r"\beligibility rules?\b", sentence, re.I) and not _CONDITION.search(sentence) and not _named_list(sentence):
        found.append(("missing_business_rule", "Eligibility rules are referenced and the rules are not stated.", "What conditions determine eligibility?"))
    geography = _geography_question(sentence, context)
    if re.search(r"\brouting rules?\b", sentence, re.I) and not geography and not _named_list(sentence):
        found.append(("missing_business_rule", "Routing rules are referenced and the rules are not stated.", "Which routing rules determine where the record is sent?"))
    if re.search(r"\bassignment rules?\b", sentence, re.I) and not geography and not _named_list(sentence):
        found.append(("missing_business_rule", "Assignment rules are referenced and the rules are not stated.", "Which assignment rules determine how the record is assigned?"))
    if re.search(r"\bdecision matri(?:x|ces)\b", sentence, re.I) and not _named_list(sentence):
        found.append(("missing_business_rule", "A decision matrix is referenced and the matrix is not stated.", "What decision matrix determines the outcome?"))
    if re.search(r"\bapproval criteria\b", sentence, re.I) and not _named_list(sentence):
        found.append(("missing_business_rule", "Approval criteria are referenced and the criteria are not stated.", "What criteria determine whether the request is approved?"))
    if re.search(r"\bagreed field sets?\b", sentence, re.I) and not _named_list(sentence):
        found.append(("missing_business_rule", "An agreed field set is referenced and the fields are not stated.", "Which fields are in the agreed field set?"))
    if re.search(r"\bagreed value sets?\b", sentence, re.I) and not _named_list(sentence):
        found.append(("missing_business_rule", "An agreed value set is referenced and the values are not stated.", "Which values are in the agreed value set?"))
    if re.search(r"\bbusiness rule lists?\b", sentence, re.I) and not _named_list(sentence):
        found.append(("missing_business_rule", "A business rule list is referenced and the rules are not stated.", "Which rules are on the business rule list?"))
    return found


def _outcome_defined(sentence: str, context: str) -> bool:
    if _OBSERVABLE_RESULT.search(sentence):
        return True
    topic = re.search(
        r"\b(mandatory|required|duplicate|assignment|routing|qualification|score|validat\w*)\b",
        sentence,
        re.I,
    )
    if topic is None:
        return False
    word = topic.group(1).lower()
    return any(word in part.lower() and _OBSERVABLE_RESULT.search(part) for part in _sentences(context))


def _observable_question(sentence: str, context: str) -> str:
    """Ask what the tester sees only when the action states no visible result."""
    if _generic_actor_only(sentence) or _outcome_defined(sentence, context):
        return ""
    match = _PASSIVE_RESULT.search(sentence)
    if match is None:
        return ""
    verb = match.group("verb").lower()
    if verb == "checked" and re.search(r"\bmandatory fields?\b", sentence, re.I) and re.search(r"\bqualification\b", sentence, re.I):
        return "What should the tester observe when qualification is prevented because a mandatory field is missing?"
    if verb == "blocked" and re.search(r"\bduplicate\s+leads?\b", sentence, re.I):
        return "What should the tester observe when a duplicate lead is detected?"
    if verb == "validated" and re.search(r"\bassignment\b", sentence, re.I):
        return "What outcome confirms that assignment validation succeeded or failed?"
    return f"What should the tester observe when the record is {verb}?"


def _role_ambiguity_question(sentence: str) -> str:
    """Ask only when the sentence itself leaves the role type unresolved."""
    if not (re.search(r"\bsecurity role\b", sentence, re.I) and re.search(r"\bbusiness role\b", sentence, re.I)):
        return ""
    if not (re.search(r"\bunclear whether\b", sentence, re.I) or re.search(r"\bor both\b", sentence, re.I)):
        return ""
    named = re.search(r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,5})\b", sentence)
    term = named.group(1) if named else "the named role"
    if term.lower() in {"security role", "business role"}:
        term = "the named role"
    return f"Does {term} refer to a security role, a business role, or both?"


def _article(text: str) -> str:
    cleaned = text.strip(" .\"'")
    return re.sub(r"^(A|An|The)\b", lambda match: match.group(1).lower(), cleaned, count=1)


def _scope_and_example_questions(sentence: str) -> list[tuple[str, str, str]]:
    """Ask when a branch or an agreed list is named and not settled. Quotes stay verbatim."""
    found: list[tuple[str, str, str]] = []
    scoped = _WHEN_IN_SCOPE.search(sentence)
    if scoped:
        subject = scoped.group("subject").strip(" .\"'")
        found.append(
            (
                "unsettled_scope",
                "A branch is stated only when a named condition is in scope, and that scope is not settled.",
                f'Is "{subject}" in scope for this story? The source states this outcome only when that condition is in scope.',
            )
        )
    if _EXAMPLE_CUE.search(sentence) and _AGREED_LIST.search(sentence):
        found.append(
            (
                "example_only_list",
                "An agreed list is named with examples only, and the agreed items are not stated.",
                "Which items are on the agreed list named in this requirement?",
            )
        )
    return found


def _evidence_questions(
    sentence: str,
    context: str,
    geography_context: str | None = None,
) -> list[tuple[str, str, str]]:
    """Return evidence-backed gaps. A capability name alone returns nothing."""
    found: list[tuple[str, str, str]] = _scope_and_example_questions(sentence)
    if _CLICK_STEP.search(sentence):
        return [item for item in found if not _BANNED_QUESTION.search(item[2])]
    classified = _CLASSIFIED.search(sentence.strip())
    if classified:
        subject = classified.group("subject").lower()
        term = classified.group("term").strip(" .\"'")
        term_text = "\n".join(part for part in _sentences(context) if term.lower() in part.lower())
        if not _DEFINED.search(term_text) and not _THRESHOLD.search(term_text):
            article = "" if re.match(r"(?:a|an|the)\b", term, re.I) else "a "
            found.append(
                (
                    "missing_definition",
                    "A classification is named and its criteria are not stated.",
                    f"What criteria determine whether a {subject} qualifies as {article}{term}?",
                )
            )
    validation_stated = _validation_stated_in(context)
    if _VALIDATION_REF.search(sentence) and not validation_stated:
        named = re.search(r"\b([A-Za-z]+)\s+qualification\b", sentence)
        subject = f"a {named.group(1).lower()}" if named else "it"
        found.append(
            (
                "missing_validation",
                "Qualification or validation is referenced and the conditions are not stated.",
                f"What conditions must be satisfied for {subject} to be considered qualified?",
            )
        )
    eligibility = _ELIGIBILITY.search(sentence)
    if eligibility and not _CONDITION.search(sentence):
        subject = _article(eligibility.group("subject"))
        verb = eligibility.group("verb").lower()
        found.append(
            (
                "missing_condition",
                "An action is described and its eligibility conditions are not stated.",
                f"Under what conditions may {subject} be {verb}?",
            )
        )
    security_question = "" if _role_ambiguity_question(sentence) else _security_question(sentence)
    if security_question and _security_structure_answers(sentence, context):
        security_question = ""
    if security_question:
        found.append(("missing_security", "Access is referenced and the roles are not stated.", security_question))
    geography_question = _geography_question(sentence, geography_context if geography_context is not None else context)
    if geography_question:
        found.append(
            (
                "missing_business_rule",
                "Assignment by geography is referenced and the geographic attributes are not stated.",
                geography_question,
            )
        )
    if _APPROVAL.search(sentence) and not _REJECTION.search(context):
        found.append(
            (
                "missing_approval",
                "Approval is referenced and the rejection outcome is not stated.",
                "What should occur when an approval request is rejected?",
            )
        )
    if _SYNC.search(sentence):
        parties = _SYNC_PARTIES.search(sentence)
        data_known = bool(_DATA.search(sentence) or (_MODAL.search(sentence) and re.search(r"\b(name|id|status|amount)\b", sentence, re.I)))
        failure_known = bool(_FAILURE.search(sentence))
        where = ""
        if parties:
            where = f" from {parties.group('left')} to {parties.group('right')}"
        if not data_known and not failure_known:
            question = f"Which data elements must be synchronized{where}, and how should synchronization failures be handled?"
        elif not data_known:
            question = f"Which data elements must be synchronized{where}?"
        elif not failure_known:
            question = "How should synchronization failures be handled?"
        else:
            question = ""
        if question:
            found.append(
                (
                    "missing_integration",
                    "Synchronization is referenced and its data or failure behavior is not stated.",
                    question,
                )
            )
    duplicate = _DUPLICATE.search(sentence)
    if duplicate and not _OUTCOME.search(sentence):
        noun = duplicate.group("noun")
        if noun.lower().endswith("s"):
            question = f"What should occur when duplicate {noun.lower()} are detected?"
        else:
            question = f"What should occur when a duplicate {noun.lower()} is detected?"
        found.append(("missing_exception", "Duplicate detection is referenced and the resolution is not stated.", question))
    found.extend(_execution_questions(sentence, context))
    observable = _observable_question(sentence, context)
    if observable:
        found.append(("missing_validation", "The action is stated and the observable outcome is not.", observable))
    role_question = _role_ambiguity_question(sentence)
    if role_question:
        found.append(
            (
                "ambiguity",
                "A role reference does not say whether it is a security role or a business role.",
                role_question,
            )
        )
    return [item for item in found if not _BANNED_QUESTION.search(item[2])]


def _gap(
    *,
    kind: str,
    description: str,
    source: str,
    source_path: str,
    source_locator: str,
    evidence_quote: str,
    question: str,
    story_locator: str,
    conflicting_quote: str = "",
) -> dict[str, Any]:
    return {
        "gap_id": "",
        "gap_key": hashlib.sha256(f"{kind}|{story_locator}|{evidence_quote}|{conflicting_quote}".encode("utf-8")).hexdigest(),
        "kind": kind,
        "description": description,
        "source": source,
        "source_path": source_path,
        "source_locator": source_locator,
        "evidence_quote": evidence_quote,
        "conflicting_quote": conflicting_quote,
        "question": question,
        "status": "open",
        "blocking": kind not in NON_WITHHOLDING_KINDS,
        "withholds_workbook": kind not in NON_WITHHOLDING_KINDS,
        "related_clarification": None,
        "story_locator": story_locator,
    }


def analyze_corpus(corpus: dict[str, Any], prior_gaps: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    gaps: list[dict[str, Any]] = []
    cited: list[dict[str, Any]] = []
    analysis_rules: list[dict[str, Any]] = []
    for story in corpus.get("stories") or []:
        if not isinstance(story, dict):
            continue
        locator = str(story.get("source_locator") or "")
        title = str(story.get("title") or "").strip()
        description = str(story.get("description") or "")
        acceptance = str(story.get("acceptance_criteria") or "")
        source_path = str(story.get("source_path") or corpus.get("stories_path") or "")
        all_supplements = list(corpus.get("supplements") or [])
        # Context keeps the whole scoped file so an answer anywhere in it settles a gap. Gaps are
        # opened only from the sentences that belong to this story.
        related_context = _related_supplements(story, all_supplements)
        related = _related_supplements(story, all_supplements, peers=corpus.get("stories") or [])
        rows = _labeled_sentences(story, related)
        contradicted = {row["sentence"] for pair in _contradictions(rows) for row in pair}
        context = "\n".join(
            [title, description, acceptance] + [str(item.get("text") or "") for item in related_context]
        )
        geography_context = "\n".join(
            [title, description, acceptance]
            + [
                str(item.get("text") or "")
                for item in related_context
                if str(item.get("source_type") or "") != "SEC"
            ]
        )
        seen_questions: set[tuple[str, str]] = set()
        seen_rules: set[str] = set()
        for row in rows:
            sentence = row["sentence"]
            if sentence in contradicted:
                continue
            if row["source_type"] != "AC" and not _covered_by_acceptance(sentence, acceptance):
                for kind, pattern, _label in _CUES:
                    if pattern.search(sentence) and _MODAL.search(sentence):
                        if row["source"] == "User Story":
                            cited.append(
                                {
                                    "id": f"US-{_safe_id(str(story.get('us_ref') or 'ITEM'))}-R{len(cited) + 1:02d}",
                                    "text": sentence,
                                    "source_type": "US",
                                    "source_reference": str(story.get("us_ref") or ""),
                                    "story_locator": locator,
                                }
                            )
                        else:
                            analysis_rules.append(
                                {
                                    "rule_id": "",
                                    "rule": sentence,
                                    "source": row["source_id"],
                                    "source_type": row["source_type"] if row["source_type"] in SOURCE_TYPES else "BR",
                                    "story_locator": locator,
                                    "rule_key": hashlib.sha256(sentence.encode("utf-8")).hexdigest(),
                                }
                            )
                        break
            coverage = _authorization_coverage_rule(sentence)
            if coverage:
                rule_key = hashlib.sha256(coverage.encode("utf-8")).hexdigest()
                if rule_key not in seen_rules:
                    seen_rules.add(rule_key)
                    analysis_rules.append(
                        {
                            "rule_id": "",
                            "rule": coverage,
                            "source": row["source_id"] or locator,
                            "source_type": "BR",
                            "story_locator": locator,
                            "rule_key": rule_key,
                            "coverage": "generic_authorized_and_unauthorized_user",
                        }
                    )
            if row["source_type"] in {"SDD", "FDD", "SEC", "QNR"}:
                # The solution design, the feature FDD, the CRM security structure, and the
                # partner intake questionnaire answer a story's gaps through `context`.
                # Their own sentences do not become questions.
                continue
            for kind, description, question in _evidence_questions(sentence, context, geography_context):
                if _questionnaire_answers(sentence, question, context):
                    continue
                key = (kind, question)
                if key in seen_questions:
                    continue
                seen_questions.add(key)
                gaps.append(
                    _gap(
                        kind=kind,
                        description=description,
                        source=row["source"],
                        source_path=source_path if row["source"] == "User Story" else row["source_locator"],
                        source_locator=locator if row["source"] == "User Story" else row["source_id"],
                        evidence_quote=sentence,
                        question=question,
                        story_locator=locator,
                    )
                )
        if security_structure_kb.story_is_crm(story):
            kb = security_structure_kb.load_kb()
            story_text = "\n".join([title, description, acceptance])
            personas = security_structure_kb.match_personas(story_text)
            access_story = any(
                _has_security_evidence(part)
                for part in (title, description, acceptance)
            )
            entities = security_structure_kb.match_entities(story_text)
            if kb and personas and access_story:
                related_conflicts = [
                    row
                    for row in kb.get("conflicts") or []
                    if isinstance(row, dict)
                    and (not row.get("persona") or str(row.get("persona")) in personas)
                    and (
                        not entities
                        or not row.get("entity")
                        or str(row.get("entity")) in entities
                    )
                ]
                if related_conflicts and not security_structure_kb.waiver_is_current(kb):
                    quote = str(related_conflicts[0].get("statement") or "")
                    gaps.append(
                        _gap(
                            kind="contradiction",
                            description="The CRM security structure visible sheets disagree and neither side is selected.",
                            source="Security Structure",
                            source_path=str(kb.get("source_path") or ""),
                            source_locator="SEC-001",
                            evidence_quote=quote,
                            question=(
                                "The CRM Security Structure Design visible sheets disagree for "
                                + ", ".join(personas)
                                + ". Which cited cell or note should govern test cases?"
                            ),
                            story_locator=locator,
                        )
                    )
        if partner_intake_questionnaire_kb.story_matches(story):
            kb = partner_intake_questionnaire_kb.load_kb()
            if kb:
                for conflict in kb.get("conflicts") or []:
                    if not isinstance(conflict, dict):
                        continue
                    if not partner_intake_questionnaire_kb.conflict_is_open(conflict):
                        continue
                    quote = str(conflict.get("statement") or "")
                    if not quote:
                        continue
                    disposition = str(conflict.get("disposition") or "")
                    if disposition == "DICTIONARY_INTERNAL_CONFLICT":
                        description = (
                            "The CRM data dictionary Brief summary row disagrees with itself "
                            "and neither length is selected."
                        )
                        question = (
                            f"{conflict.get('id')} {conflict.get('topic')}: "
                            "The data dictionary Description says Maximum 200 characters and "
                            "Additional Data says Max length: 150. Which length should govern the test cases?"
                        )
                    else:
                        description = (
                            "The partner intake questionnaire and the CRM data dictionary "
                            "disagree and neither side is selected."
                        )
                        question = (
                            f"{conflict.get('id')} {conflict.get('topic')}: "
                            "Which source should govern the test cases, the partner intake "
                            "questionnaire or the CRM data dictionary?"
                        )
                    gaps.append(
                        _gap(
                            kind="contradiction",
                            description=description,
                            source="Partner Intake Questionnaire",
                            source_path=str(kb.get("source_path") or ""),
                            source_locator="QNR-001",
                            evidence_quote=quote,
                            question=question,
                            story_locator=locator,
                        )
                    )
                story_text = "\n".join([title, description, acceptance]).lower()
                for item in kb.get("open_items") or []:
                    if not isinstance(item, dict):
                        continue
                    item_blob = " ".join(str(item.get(key) or "") for key in item).lower()
                    needed = False
                    if "age" in item_blob or "sex" in item_blob:
                        age_settled = any(
                            str(row.get("id") or "") == "QC-004"
                            and not partner_intake_questionnaire_kb.conflict_is_open(row)
                            for row in kb.get("conflicts") or []
                            if isinstance(row, dict)
                        )
                        needed = (not age_settled) and bool(re.search(r"\b(age|sex|patient)\b", story_text))
                    elif "help text" in item_blob:
                        needed = "help text" in story_text or "q12" in story_text
                    elif "service report" in item_blob:
                        needed = "service report" in story_text or "attachment" in story_text
                    elif "submission" in item_blob:
                        needed = "submission" in story_text or "case id" in story_text
                    if not needed:
                        continue
                    quote = str(item.get("question") or "")
                    gaps.append(
                        _gap(
                            kind="missing_definition",
                            description="The partner intake questionnaire leaves this form item open.",
                            source="Partner Intake Questionnaire",
                            source_path=str(kb.get("source_path") or ""),
                            source_locator="QNR-001",
                            evidence_quote=quote,
                            question=quote,
                            story_locator=locator,
                        )
                    )
        for left, right in _contradictions(rows):
            gaps.append(
                _gap(
                    kind="contradiction",
                    description="Two sources disagree and neither side is selected.",
                    source=left["source"],
                    source_path=source_path,
                    source_locator=locator,
                    evidence_quote=left["sentence"],
                    conflicting_quote=right["sentence"],
                    question=(
                        f'Sources disagree on "{left["sentence"]}" '
                        "Which requirement should be considered authoritative? Which source should govern?"
                    ),
                    story_locator=locator,
                )
            )
    gaps = _merge_shared_source_gaps(gaps)
    gaps.extend(_design_document_gaps(corpus))
    for index, item in enumerate(cited, start=1):
        item["id"] = f"US-{_safe_id(str(item.get('source_reference') or 'ITEM'))}-R{index:02d}"
    return {
        "schema_version": "1.0",
        "gaps": _assign_gap_ids(gaps, prior_gaps or []),
        "cited_requirements": cited,
        "analysis_rules": analysis_rules,
    }


def _merge_shared_source_gaps(gaps: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One gap per design-document sentence and kind, however many stories read it.

    A gap from a story's own text or criteria stays with that story. A gap from a supplement such
    as the FDD is asked once. `story_locators` lists every story it applies to.
    """
    merged: list[dict[str, Any]] = []
    shared: dict[tuple[str, str, str, str], dict[str, Any]] = {}
    for gap in gaps:
        if gap.get("source") in ("User Story", "Acceptance Criteria"):
            merged.append(gap)
            continue
        key = (
            str(gap.get("kind")),
            str(gap.get("source_path")),
            str(gap.get("evidence_quote")),
            str(gap.get("conflicting_quote") or ""),
        )
        first = shared.get(key)
        if first is None:
            gap["story_locators"] = [gap.get("story_locator")]
            shared[key] = gap
            merged.append(gap)
        elif gap.get("story_locator") not in first["story_locators"]:
            first["story_locators"].append(gap.get("story_locator"))
    return merged


def _design_document_gaps(corpus: dict[str, Any]) -> list[dict[str, Any]]:
    resolution = corpus.get("design_resolution") or {}
    findings = resolution.get("findings") or []
    gaps: list[dict[str, Any]] = []
    for finding in findings:
        if not isinstance(finding, dict):
            continue
        kind = str(finding.get("kind") or "design_document_unmatched")
        blocking = finding.get("blocking") is True
        if kind in NON_WITHHOLDING_KINDS or kind.endswith("missing_fdd"):
            blocking = False
        gap = _gap(
            kind=kind,
            description=str(finding.get("description") or ""),
            source="Design document",
            source_path=str(finding.get("source_path") or ""),
            source_locator=str(finding.get("story_locator") or ""),
            evidence_quote=str(finding.get("evidence_quote") or ""),
            question=str(finding.get("question") or ""),
            story_locator=str(finding.get("story_locator") or ""),
        )
        gap["blocking"] = blocking
        gap["withholds_workbook"] = blocking
        gaps.append(gap)
    return gaps


def _assign_gap_ids(gaps: list[dict[str, Any]], prior: list[dict[str, Any]]) -> list[dict[str, Any]]:
    prior_by_key = {str(item.get("gap_key")): item for item in prior if item.get("gap_key")}
    used = {str(item.get("gap_id")) for item in prior if item.get("gap_id")}
    next_number = 1
    assigned: list[dict[str, Any]] = []
    for gap in gaps:
        previous = prior_by_key.get(gap["gap_key"])
        if previous:
            gap["gap_id"] = previous.get("gap_id") or ""
            gap["status"] = previous.get("status") or "open"
            gap["related_clarification"] = previous.get("related_clarification")
            if gap["status"] in ("resolved", "waived"):
                gap["blocking"] = True
        if not gap["gap_id"]:
            while _pad("GAP", next_number) in used:
                next_number += 1
            gap["gap_id"] = _pad("GAP", next_number)
            used.add(gap["gap_id"])
            next_number += 1
        assigned.append(gap)
    return assigned


def _next_id(prefix: str, existing: list[dict[str, Any]], field: str) -> str:
    numbers = []
    for item in existing:
        match = re.fullmatch(rf"{prefix}-(\d+)", str(item.get(field) or ""))
        if match:
            numbers.append(int(match.group(1)))
    return _pad(prefix, (max(numbers) if numbers else 0) + 1)


def record_clarification(
    gaps: list[dict[str, Any]],
    clarifications: list[dict[str, Any]],
    rules: list[dict[str, Any]],
    *,
    gap_id: str,
    response: str,
) -> None:
    """Store the response verbatim. Does not edit story text."""
    text = response.strip()
    if not text:
        raise SystemExit("clarification response is empty")
    gap = next((item for item in gaps if item.get("gap_id") == gap_id), None)
    if gap is None:
        raise SystemExit(f"unknown gap {gap_id}")
    existing_id = gap.get("related_clarification")
    if existing_id:
        previous = next((item for item in clarifications if item.get("clarification_id") == existing_id), None)
        if previous and str(previous.get("response") or "").strip() != text:
            raise SystemExit(f"{existing_id} is immutable")
        return
    clarification_id = _next_id("CQ", clarifications, "clarification_id")
    clarifications.append(
        {
            "clarification_id": clarification_id,
            "related_gap": gap_id,
            "question": gap.get("question") or "",
            "response": text,
            "story_locator": gap.get("story_locator") or "",
        }
    )
    rules.append(
        {
            "rule_id": _next_id("BR", rules, "rule_id"),
            "rule": text,
            "source": clarification_id,
            "source_type": "CQ",
            "story_locator": gap.get("story_locator") or "",
            "rule_key": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        }
    )
    gap["status"] = "resolved"
    gap["related_clarification"] = clarification_id


def waive_gap(gaps: list[dict[str, Any]], *, gap_id: str, reason: str) -> None:
    text = reason.strip()
    if not text:
        raise SystemExit("waive reason is empty")
    gap = next((item for item in gaps if item.get("gap_id") == gap_id), None)
    if gap is None:
        raise SystemExit(f"unknown gap {gap_id}")
    if gap.get("status") == "resolved":
        raise SystemExit(f"{gap_id} is already resolved")
    gap["status"] = "waived"
    gap["waive_reason"] = text


def merge_analysis_rules(existing: list[dict[str, Any]], analysis_rules: list[dict[str, Any]]) -> list[dict[str, Any]]:
    kept = [item for item in existing if str(item.get("source") or "").startswith("CQ-")]
    used = {str(item.get("rule_id")) for item in kept}
    by_key = {str(item.get("rule_key")): item for item in existing if item.get("rule_key")}
    next_number = 1
    for rule in analysis_rules:
        previous = by_key.get(rule["rule_key"])
        if previous and not str(previous.get("source") or "").startswith("CQ-"):
            rule["rule_id"] = previous.get("rule_id") or ""
        if not rule["rule_id"]:
            while _pad("BR", next_number) in used:
                next_number += 1
            rule["rule_id"] = _pad("BR", next_number)
            used.add(rule["rule_id"])
            next_number += 1
        kept.append(rule)
    return kept


def open_blocking_gaps(gaps: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [gap for gap in gaps if gap.get("status") == "open" and gap.get("blocking") is True]


def dq_items_for_gaps(gaps: list[dict[str, Any]], *, source_path: str) -> list[dict[str, Any]]:
    items = []
    for gap in open_blocking_gaps(gaps):
        condition = "clarification_conflict" if gap.get("kind") == "contradiction" else "requirement_gap"
        items.append(
            open_dq_register.blocking_item(
                item_id=f"DQ-TC-{gap['gap_id']}",
                command=COMMAND,
                condition=condition,
                question=str(gap.get("question") or ""),
                scope=f"gap:{gap['gap_id']}",
                source_path=str(gap.get("source_path") or source_path),
                source_locator=str(gap.get("source_locator") or gap.get("story_locator") or "gap"),
                raised_by="requirement-gap-analyzer",
            )
        )
    return items


def mirror_resolutions(
    gaps: list[dict[str, Any]],
    clarifications: list[dict[str, Any]],
    rules: list[dict[str, Any]],
    register: dict[str, Any],
) -> int:
    """Copy operator answers already stored on the Open DQ register. Does not edit that register."""
    applied = 0
    for item in register.get("items") or []:
        if not isinstance(item, dict):
            continue
        scope = str(item.get("scope") or "")
        if not scope.startswith("gap:"):
            continue
        gap_id = scope.split(":", 1)[1]
        status = item.get("status")
        answer = str(item.get("answer") or "").strip()
        if status == "answered" and answer:
            before = len(clarifications)
            record_clarification(gaps, clarifications, rules, gap_id=gap_id, response=answer)
            applied += int(len(clarifications) != before)
        elif status == "waived" and answer:
            gap = next((row for row in gaps if row.get("gap_id") == gap_id), None)
            if gap and gap.get("status") == "open":
                waive_gap(gaps, gap_id=gap_id, reason=answer)
                applied += 1
    return applied


def generation_blocked(gaps: list[dict[str, Any]]) -> bool:
    """True while any open gap withholds the workbook.

    Full-step gaps, unsettled in-scope branches, example-only agreed lists, and
    source conflicts withhold Act. Missing FDD and missing exception text do not.
    """
    for gap in gaps:
        if gap.get("status") != "open":
            continue
        if gap.get("withholds_workbook") is True:
            return True
        if gap.get("kind") == "contradiction" and gap.get("blocking") is True:
            return True
    return False


def _index(corpus: dict[str, Any], clarifications: list[dict[str, Any]], rules: list[dict[str, Any]], cited: list[dict[str, Any]]) -> dict[str, set[str]]:
    index: dict[str, set[str]] = {key: set() for key in SOURCE_TYPES}
    for story in corpus.get("stories") or []:
        if isinstance(story, dict) and story.get("us_ref"):
            index["US"].add(str(story["us_ref"]))
        for item in (story.get("acceptance_items") or []) if isinstance(story, dict) else []:
            if isinstance(item, dict) and item.get("id"):
                index["AC"].add(str(item["id"]))
    for item in cited:
        if item.get("id"):
            index["US"].add(str(item["id"]))
    for supplement in corpus.get("supplements") or []:
        source_type = str(supplement.get("source_type") or "")
        if source_type in index and supplement.get("id"):
            index[source_type].add(str(supplement["id"]))
    for item in clarifications:
        if item.get("clarification_id"):
            index["CQ"].add(str(item["clarification_id"]))
    for item in rules:
        if item.get("rule_id"):
            index["BR"].add(str(item["rule_id"]))
    index["OOB"] = oob_recipes.recipe_ids(oob_recipes.load_all_recipes())
    index["STD"] = _std_ids()
    return index


def _std_url(std_id: str) -> str:
    registry_path = ROOT / "docs" / "intake" / "d365-application-registry.yaml"
    if not registry_path.is_file() or not std_id:
        return ""
    try:
        import yaml
    except ImportError:
        return ""
    payload = yaml.safe_load(registry_path.read_text(encoding="utf-8")) or {}
    for row in (payload.get("applications") or {}).values():
        if not isinstance(row, dict):
            continue
        for item in row.get("standard_behavior") or []:
            if isinstance(item, dict) and str(item.get("id") or "") == std_id:
                return str(item.get("learn_url") or item.get("source_path") or "")
    return ""


def _std_ids() -> set[str]:
    registry_path = ROOT / "docs" / "intake" / "d365-application-registry.yaml"
    if not registry_path.is_file():
        return set()
    try:
        import yaml
    except ImportError:
        return set()
    payload = yaml.safe_load(registry_path.read_text(encoding="utf-8")) or {}
    ids: set[str] = set()
    for row in (payload.get("applications") or {}).values():
        if not isinstance(row, dict):
            continue
        for item in row.get("standard_behavior") or []:
            if isinstance(item, dict) and item.get("id"):
                ids.add(str(item["id"]))
    return ids


def validate_traceability(
    corpus: dict[str, Any],
    analysis: dict[str, Any],
    clarifications: list[dict[str, Any]],
    rules: list[dict[str, Any]],
    cases: list[dict[str, Any]],
) -> list[str]:
    errors: list[str] = []
    index = _index(corpus, clarifications, rules, list(analysis.get("cited_requirements") or []))
    required_ac = {item["id"] for story in corpus.get("stories") or [] if isinstance(story, dict) for item in story.get("acceptance_items") or [] if isinstance(item, dict) and item.get("id")}
    required_us = {str(item.get("id")) for item in analysis.get("cited_requirements") or [] if item.get("id")}
    required_br = {str(item.get("rule_id")) for item in rules if item.get("rule_id")}
    seen_ac: set[str] = set()
    seen_us: set[str] = set()
    seen_br: set[str] = set()
    seen_cq: set[str] = set()
    if not cases and (required_ac or required_br or required_us):
        errors.append("no test cases were produced for cited acceptance criteria or derived rules")
    for case in cases:
        case_id = str(case.get("test_case_id") or "?")
        rows = case.get("traceability")
        if not isinstance(rows, list) or not rows:
            errors.append(f"{case_id} has no traceability")
            continue
        case_refs: set[tuple[str, str]] = set()
        step_actions = [
            str(step.get("step_action") or step.get("detailed_test_step") or "")
            for step in case.get("steps") or []
            if isinstance(step, dict)
        ]
        cited_oob = {
            str(row.get("source_reference") or "")
            for row in rows
            if isinstance(row, dict) and row.get("source_type") == "OOB"
        }
        for recipe in oob_recipes.expanded_recipes(step_actions, oob_recipes.load_all_recipes()):
            if str(recipe.get("id")) not in cited_oob:
                errors.append(f"{case_id} uses recipe {recipe.get('id')} without an OOB traceability row")
        for row in rows:
            if not isinstance(row, dict):
                errors.append(f"{case_id} has a traceability row that is not an object")
                continue
            source_type = str(row.get("source_type") or "")
            source_reference = str(row.get("source_reference") or "")
            if source_type not in SOURCE_TYPES:
                errors.append(f"{case_id} has source type {source_type or '(blank)'}")
                continue
            if source_reference not in index[source_type]:
                errors.append(f"{case_id} references unknown {source_type} {source_reference}")
                continue
            case_refs.add((source_type, source_reference))
            if source_type == "AC":
                seen_ac.add(source_reference)
            elif source_type == "US":
                seen_us.add(source_reference)
            elif source_type == "BR":
                seen_br.add(source_reference)
            elif source_type == "CQ":
                seen_cq.add(source_reference)
            related = row.get("related_business_rule")
            if related and str(related) not in index["BR"]:
                errors.append(f"{case_id} related business rule {related} does not exist")
        for rule in rules:
            if rule.get("rule_id") in {ref for kind, ref in case_refs if kind == "BR"}:
                source = str(rule.get("source") or "")
                if source.startswith("CQ-") and ("CQ", source) not in case_refs:
                    errors.append(f"{case_id} cites {rule.get('rule_id')} without {source}")
    missing_ac = required_ac - seen_ac
    missing_us = required_us - seen_us
    missing_br = required_br - seen_br
    if missing_ac:
        errors.append("acceptance criteria with no test case: " + ", ".join(sorted(missing_ac)))
    if missing_us:
        errors.append("user-story requirements with no test case: " + ", ".join(sorted(missing_us)))
    if missing_br:
        errors.append("derived rules with no test case: " + ", ".join(sorted(missing_br)))
    return errors


def assert_quotes(corpus: dict[str, Any], gaps: list[dict[str, Any]]) -> list[str]:
    blobs: list[str] = []
    for story in corpus.get("stories") or []:
        if isinstance(story, dict):
            blobs.extend(str(story.get(field) or "") for field in IMMUTABLE_FIELDS)
            blobs.append(str(story.get("nearest_feature_title") or ""))
    for supplement in corpus.get("supplements") or []:
        blobs.append(str(supplement.get("text") or ""))
    haystack = "\n".join(blobs)
    errors = []
    for gap in gaps:
        quote = str(gap.get("evidence_quote") or "")
        if quote and quote not in haystack:
            errors.append(f"{gap.get('gap_id')} evidence is not verbatim in the sources")
        other = str(gap.get("conflicting_quote") or "")
        if other and other not in haystack:
            errors.append(f"{gap.get('gap_id')} conflicting quote is not verbatim in the sources")
    return errors


def verify_immutable(stories_payload: dict[str, Any], corpus: dict[str, Any], manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    current = {str(story.get("source_locator") or story.get("us_ref") or index): _immutable(story) for index, story in enumerate(_stories_of(stories_payload), start=1)}
    for story in corpus.get("stories") or []:
        if not isinstance(story, dict):
            continue
        key = str(story.get("source_locator") or story.get("us_ref") or "")
        if key not in current:
            errors.append(f"corpus story {key} is not in the source stories")
            continue
        if _immutable(story) != current[key]:
            errors.append(f"story fields changed for {key}")
    for item in manifest.get("files") or []:
        path = Path(str(item.get("path")))
        if not path.is_file():
            errors.append(f"missing input {path}")
            continue
        if _sha256(path) != item.get("sha256"):
            errors.append(f"input hash changed for {path}")
    return errors


def attach_traceability(cases: list[dict[str, Any]], out_path: Path) -> None:
    from openpyxl import Workbook

    book = Workbook()
    sheet = book.active
    sheet.title = "Requirement Traceability"
    sheet.append(
        [
            "Test Case ID",
            "Test Case Title",
            "Source Type",
            "Source Reference",
            "Related Business Rule",
            "Test Steps",
            "Source URL",
            "Tenant Verified",
        ]
    )
    recipes = oob_recipes.recipe_by_id(oob_recipes.load_all_recipes())
    for case in cases:
        rows = case.get("traceability") if isinstance(case.get("traceability"), list) else []
        if not rows:
            sheet.append([case.get("test_case_id") or "", case.get("test_case_title") or "", "", "", "", "", "", ""])
            continue
        for row in rows:
            if not isinstance(row, dict):
                continue
            url = verified = ""
            if row.get("source_type") == "OOB":
                recipe = recipes.get(str(row.get("source_reference") or ""), {})
                url = "; ".join(str((s or {}).get("url") or "") for s in recipe.get("sources") or [])
                verified = "Yes" if recipe.get("tenant_verified") is True else "No (Microsoft Learn only)"
            elif row.get("source_type") == "STD":
                url = _std_url(str(row.get("source_reference") or ""))
                verified = "No (profile citation)"
            sheet.append(
                [
                    case.get("test_case_id") or "",
                    case.get("test_case_title") or "",
                    row.get("source_type") or "",
                    row.get("source_reference") or "",
                    row.get("related_business_rule") or "",
                    row.get("steps") or "",
                    url,
                    verified,
                ]
            )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    book.save(out_path)


def _rules_payload(path: Path | None) -> dict[str, Any]:
    if path is None or not path.is_file():
        return {"schema_version": "1.0", "rules": []}
    payload = _load_json(path)
    rules = payload.get("rules")
    if not isinstance(rules, list):
        rules = []
    return {"schema_version": "1.0", "rules": rules}


def _clarification_payload(path: Path | None) -> dict[str, Any]:
    if path is None or not path.is_file():
        return {"schema_version": "1.0", "clarifications": []}
    payload = _load_json(path)
    rows = payload.get("clarifications")
    if not isinstance(rows, list):
        rows = []
    return {"schema_version": "1.0", "clarifications": rows}


def _auto_design_index(args: argparse.Namespace, stories_payload: dict[str, Any]) -> dict[str, Any] | None:
    """Resolve SDD and FDD files when the operator flow skipped resolve_design_documents.py.

    The design index is a required input to the corpus. A run that forgot the resolver step
    must not silently drop the CRM solution design, so prepare runs the same resolver itself.
    """
    import resolve_design_documents as resolver

    root = resolver.DEFAULT_ROOT
    if not root.is_dir():
        return None
    index = resolver.resolve_stories(
        _stories_of(stories_payload),
        root,
        skip_sdd=bool(args.sdd),
        skip_fdd=bool(args.fdd),
        skip_tdd=bool(getattr(args, "tdd", None)),
        skip_customization=bool(getattr(args, "customization", None)),
        dual_write=bool(getattr(args, "dual_write", False)),
    )
    out = Path(args.corpus).with_name(Path(args.corpus).name.replace("requirement-corpus", "design-document-index"))
    if out == Path(args.corpus):
        out = Path(args.corpus).with_name("design-document-index.json")
    _write_json(out, index)
    print(f"design index (auto-resolved): {out}", file=sys.stderr)
    blocked = resolver.blocking_findings(index)
    if blocked:
        for item in blocked:
            print(item["question"], file=sys.stderr)
        raise SystemExit(2)
    return index


def prepare(args: argparse.Namespace) -> int:
    stories_path = Path(args.stories)
    stories_payload = _load_json(stories_path)
    before = json.dumps(_stories_of(stories_payload), sort_keys=True)
    design_index = _load_json(Path(args.design_index)) if args.design_index else (None if args.no_auto_design else _auto_design_index(args, stories_payload))
    fdd_knowledge_base.ensure_current()
    security_structure_kb.ensure_current()
    partner_intake_questionnaire_kb.ensure_current()
    corpus = build_corpus(
        stories_payload,
        stories_path=stories_path,
        excel_path=Path(args.excel) if args.excel else None,
        sdd_path=Path(args.sdd) if args.sdd else None,
        fdd_path=Path(args.fdd) if args.fdd else None,
        tdd_path=Path(args.tdd) if getattr(args, "tdd", None) else None,
        customization_path=Path(args.customization) if getattr(args, "customization", None) else None,
        existing_test_asset_paths=[Path(path) for path in getattr(args, "existing_test_asset", [])],
        process_diagram_paths=[Path(path) for path in getattr(args, "process_diagram", [])],
        release_notes_path=Path(args.release_notes) if getattr(args, "release_notes", None) else None,
        code_repo_path=Path(args.code_repo) if getattr(args, "code_repo", None) else None,
        ado_path=Path(args.ado) if args.ado else None,
        attachment_paths=[Path(path) for path in args.attachment],
        consultant_excel=Path(args.consultant_excel) if args.consultant_excel else None,
        design_index=design_index,
    )
    after = json.dumps(_stories_of(_load_json(stories_path)), sort_keys=True)
    if before != after:
        raise SystemExit("prepare changed the source stories file")
    prior_payload = _load_json(Path(args.gaps)) if args.gaps and Path(args.gaps).is_file() else {"gaps": []}
    analysis = analyze_corpus(corpus, list(prior_payload.get("gaps") or []))
    quote_errors = assert_quotes(corpus, list(analysis["gaps"]))
    if quote_errors:
        raise SystemExit("; ".join(quote_errors))
    rules_doc = _rules_payload(Path(args.rules) if args.rules else None)
    rules_doc["rules"] = merge_analysis_rules(list(rules_doc["rules"]), list(analysis["analysis_rules"]))
    gap_doc = {
        "schema_version": "1.0",
        "gaps": analysis["gaps"],
        "cited_requirements": analysis["cited_requirements"],
    }
    _write_json(Path(args.corpus), corpus)
    _write_json(Path(args.gaps), gap_doc)
    _write_json(Path(args.rules), rules_doc)
    _write_json(Path(args.clarifications), _clarification_payload(Path(args.clarifications)))
    manifest = corpus["input_hashes"]
    _write_json(Path(args.manifest), manifest)
    if args.register:
        open_dq_register.write_register(
            Path(args.register),
            COMMAND,
            dq_items_for_gaps(list(analysis["gaps"]), source_path=str(stories_path)),
        )
    blocked = generation_blocked(list(analysis["gaps"]))
    print(json.dumps({"generation_gate": "BLOCKED" if blocked else "CLEAR", "open_gaps": [gap["gap_id"] for gap in open_blocking_gaps(list(analysis["gaps"]))]}))
    return 2 if blocked else 0


def _gap_doc(path: Path) -> dict[str, Any]:
    payload = _load_json(path)
    if not isinstance(payload.get("gaps"), list):
        raise SystemExit("gap register must contain a gaps array")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cursor requirement gap, clarification, and traceability layer.")
    sub = parser.add_subparsers(dest="command", required=True)

    prep = sub.add_parser("prepare", help="Snapshot inputs, analyze gaps, and write registers without editing sources.")
    prep.add_argument("--stories", required=True)
    prep.add_argument("--excel")
    prep.add_argument("--sdd")
    prep.add_argument("--fdd")
    prep.add_argument("--tdd")
    prep.add_argument("--customization")
    prep.add_argument("--existing-test-asset", action="append", default=[])
    prep.add_argument("--process-diagram", action="append", default=[])
    prep.add_argument("--release-notes")
    prep.add_argument("--code-repo")
    prep.add_argument(
        "--dual-write",
        action="store_true",
        help="Resolve both CRM and FNO design files when --design-index is omitted.",
    )
    prep.add_argument("--ado")
    prep.add_argument("--attachment", action="append", default=[])
    prep.add_argument("--consultant-excel")
    prep.add_argument("--design-index")
    prep.add_argument(
        "--no-auto-design",
        action="store_true",
        help="Do not resolve SDD and FDD from inputs/design when --design-index is omitted.",
    )
    prep.add_argument("--corpus", required=True)
    prep.add_argument("--gaps", required=True)
    prep.add_argument("--clarifications", required=True)
    prep.add_argument("--rules", required=True)
    prep.add_argument("--manifest", required=True)
    prep.add_argument("--register")

    gate = sub.add_parser("generation-gate", help="Exit 2 while any open gap withholds the workbook.")
    gate.add_argument("--gaps", required=True)

    record = sub.add_parser("record-clarification", help="Store one operator response verbatim and derive a rule from it.")
    record.add_argument("--gaps", required=True)
    record.add_argument("--clarifications", required=True)
    record.add_argument("--rules", required=True)
    record.add_argument("--gap", required=True)
    record.add_argument("--response", required=True)

    waive = sub.add_parser("waive-gap", help="Record an operator waiver. Does not invent a rule.")
    waive.add_argument("--gaps", required=True)
    waive.add_argument("--gap", required=True)
    waive.add_argument("--reason", required=True)

    mirror = sub.add_parser("mirror-resolutions", help="Copy answered or waived Open DQ rows into the clarification register.")
    mirror.add_argument("--gaps", required=True)
    mirror.add_argument("--clarifications", required=True)
    mirror.add_argument("--rules", required=True)
    mirror.add_argument("--register", required=True)

    check = sub.add_parser("validate-traceability", help="Require a resolvable source on every test case.")
    check.add_argument("--corpus", required=True)
    check.add_argument("--gaps", required=True)
    check.add_argument("--clarifications", required=True)
    check.add_argument("--rules", required=True)
    check.add_argument("--cases", required=True)

    attach = sub.add_parser("attach-traceability", help="Write the companion traceability workbook. Does not edit the MSD workbook.")
    attach.add_argument("--cases", required=True)
    attach.add_argument("--out", required=True)

    verify = sub.add_parser("verify-immutable", help="Fail when a source file or story field changed.")
    verify.add_argument("--stories", required=True)
    verify.add_argument("--corpus", required=True)
    verify.add_argument("--manifest", required=True)

    args = parser.parse_args(argv)
    if args.command == "prepare":
        return prepare(args)
    if args.command == "generation-gate":
        gaps = list(_gap_doc(Path(args.gaps)).get("gaps") or [])
        blocked = generation_blocked(gaps)
        print(json.dumps({"generation_gate": "BLOCKED" if blocked else "CLEAR", "open_gaps": [gap["gap_id"] for gap in open_blocking_gaps(gaps)]}))
        return 2 if blocked else 0
    if args.command == "record-clarification":
        gap_doc = _gap_doc(Path(args.gaps))
        clarifications = _clarification_payload(Path(args.clarifications))
        rules = _rules_payload(Path(args.rules))
        record_clarification(
            gap_doc["gaps"],
            clarifications["clarifications"],
            rules["rules"],
            gap_id=args.gap,
            response=args.response,
        )
        _write_json(Path(args.gaps), gap_doc)
        _write_json(Path(args.clarifications), clarifications)
        _write_json(Path(args.rules), rules)
        return 0
    if args.command == "waive-gap":
        gap_doc = _gap_doc(Path(args.gaps))
        waive_gap(gap_doc["gaps"], gap_id=args.gap, reason=args.reason)
        _write_json(Path(args.gaps), gap_doc)
        return 0
    if args.command == "mirror-resolutions":
        gap_doc = _gap_doc(Path(args.gaps))
        clarifications = _clarification_payload(Path(args.clarifications))
        rules = _rules_payload(Path(args.rules))
        mirror_resolutions(
            gap_doc["gaps"],
            clarifications["clarifications"],
            rules["rules"],
            _load_json(Path(args.register)),
        )
        _write_json(Path(args.gaps), gap_doc)
        _write_json(Path(args.clarifications), clarifications)
        _write_json(Path(args.rules), rules)
        return 0
    if args.command == "validate-traceability":
        corpus = _load_json(Path(args.corpus))
        analysis = _gap_doc(Path(args.gaps))
        clarifications = list(_clarification_payload(Path(args.clarifications))["clarifications"])
        rules = list(_rules_payload(Path(args.rules))["rules"])
        case_payload = _load_json(Path(args.cases))
        cases = case_payload.get("cases") if isinstance(case_payload, dict) else None
        if not isinstance(cases, list):
            raise SystemExit("cases JSON must contain a cases array")
        errors = validate_traceability(corpus, analysis, clarifications, rules, cases)
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print(json.dumps({"traceability": "PASS", "cases": len(cases)}))
        return 0
    if args.command == "attach-traceability":
        case_payload = _load_json(Path(args.cases))
        cases = case_payload.get("cases") if isinstance(case_payload, dict) else None
        if not isinstance(cases, list):
            raise SystemExit("cases JSON must contain a cases array")
        attach_traceability(cases, Path(args.out))
        print(str(args.out))
        return 0
    if args.command == "verify-immutable":
        errors = verify_immutable(_load_json(Path(args.stories)), _load_json(Path(args.corpus)), _load_json(Path(args.manifest)))
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print(json.dumps({"immutable": "PASS"}))
        return 0
    raise SystemExit(f"unknown command {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
