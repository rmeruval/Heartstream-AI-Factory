#!/usr/bin/env python3
"""Partner intake questionnaire knowledge base.

The Excel file in inputs/design/CRM/QUESTIONNAIRE stays the source of truth.
A test-case run reads the extracted JSON so a matching user story can cite
show/hide, mandatory, validation, picklist, and D365 storage rules.

The workbook is DRAFT. ADO remains the system of record. Open items stay open
unless an operator resolution settles them. A disagreement with the CRM data
dictionary stays a conflict until the operator names the governing source.

    python scripts/build_partner_intake_questionnaire_kb.py
    python scripts/lookup_partner_intake_questionnaire.py --story-id 122834 --query "mandatory"
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIR = ROOT / "inputs" / "design" / "CRM" / "QUESTIONNAIRE"
DEFAULT_OUT = ROOT / "docs" / "intake" / "questionnaire"
KB_JSON = "partner-intake.json"
KB_MD = "partner-intake.md"
CATALOG_NAME = "catalog.json"
RESOLUTIONS_NAME = "conflict-resolutions.json"
DICTIONARY_PATH = ROOT / "UST-SP-HS_D365CE_Data_Dictionary_WithMockups.xlsx"
UNRESOLVED_DISPOSITIONS = {"BLOCKED_CONFLICT", "DICTIONARY_INTERNAL_CONFLICT"}

# Stories the Read Me and Rules tabs name. 116524 is out of scope for the case
# record; attach it only when the story is about the portal form.
IN_SCOPE_IDS = {
    "122834",
    "116523",
    "116811",
    "116536",
    "116525",
    "120520",
}
OUT_OF_SCOPE_IDS = {
    "120522",
    "69191",
    "116535",
    "116555",
    "122856",
    "120219",
}
_VOCAB = re.compile(
    r"\b(partner intake|intake questionnaire|case intake|potential complaint|"
    r"show/?hide|b2b portal questionnaire|questionnaire build)\b",
    re.I,
)
_PORTAL = re.compile(r"\b(b2b portal|partner portal|questionnaire|intake form)\b", re.I)
_FNO = re.compile(
    r"\b(finance and operations|finance|f&o|fno|supply chain|scm)\b",
    re.I,
)
_QID = re.compile(r"\bQ\d{2}[a-c]?\b", re.I)
_WORD = re.compile(r"[A-Za-z0-9]+")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit(f"{path} must be a JSON object")
    return payload


def catalog_path(out_dir: Path | None = None) -> Path:
    return (out_dir or DEFAULT_OUT) / CATALOG_NAME


def kb_json_path(out_dir: Path | None = None) -> Path:
    return (out_dir or DEFAULT_OUT) / KB_JSON


def kb_md_path(out_dir: Path | None = None) -> Path:
    return (out_dir or DEFAULT_OUT) / KB_MD


def find_workbook(folder: Path | None = None) -> Path | None:
    directory = folder or DEFAULT_DIR
    if not directory.is_dir():
        root_copy = ROOT / "Partner_Intake_Questionnaire_Build_Rules_v1.0.xlsx"
        return root_copy if root_copy.is_file() else None
    files = sorted(
        path
        for path in directory.iterdir()
        if path.is_file() and path.suffix.lower() == ".xlsx" and not path.name.startswith("~$")
    )
    if not files:
        root_copy = ROOT / "Partner_Intake_Questionnaire_Build_Rules_v1.0.xlsx"
        return root_copy if root_copy.is_file() else None
    if len(files) > 1:
        raise SystemExit(
            "Two partner intake questionnaire workbooks are in "
            "inputs/design/CRM/QUESTIONNAIRE. Ask which file. Do not pick one."
        )
    return files[0]


def resolutions_path(out_dir: Path | None = None) -> Path:
    return (out_dir or DEFAULT_OUT) / RESOLUTIONS_NAME


def load_resolutions(out_dir: Path | None = None) -> dict[str, Any]:
    path = resolutions_path(out_dir)
    if not path.is_file():
        return {}
    return load_json(path)


def apply_resolutions(kb: dict[str, Any], out_dir: Path | None = None) -> dict[str, Any]:
    """Apply operator conflict resolutions. Do not invent a governing fact."""
    payload = load_resolutions(out_dir)
    by_id = {
        str(row.get("id") or ""): row
        for row in payload.get("resolutions") or []
        if isinstance(row, dict)
    }
    conflicts = []
    for row in kb.get("conflicts") or []:
        if not isinstance(row, dict):
            continue
        resolved = by_id.get(str(row.get("id") or ""))
        if not resolved:
            conflicts.append(row)
            continue
        updated = dict(row)
        updated["governing_source"] = resolved.get("governing_source") or payload.get("governing_source")
        updated["disposition"] = resolved.get("disposition") or row.get("disposition")
        if resolved.get("governing_fact"):
            updated["governing_fact"] = resolved.get("governing_fact")
        else:
            updated.pop("governing_fact", None)
        if resolved.get("note"):
            updated["note"] = resolved.get("note")
        else:
            updated.pop("note", None)
        updated["operator_message"] = (
            resolved.get("operator_message") or payload.get("operator_message") or ""
        )
        conflicts.append(updated)
    kb = dict(kb)
    kb["conflicts"] = conflicts
    kb["conflict_resolutions"] = payload
    return kb


def conflict_is_open(conflict: dict[str, Any]) -> bool:
    return str(conflict.get("disposition") or "BLOCKED_CONFLICT") in UNRESOLVED_DISPOSITIONS


def load_kb(out_dir: Path | None = None) -> dict[str, Any] | None:
    path = kb_json_path(out_dir)
    if not path.is_file():
        return None
    return apply_resolutions(load_json(path), out_dir)


def kb_is_current(kb: dict[str, Any] | None, workbook: Path) -> bool:
    if not kb or not workbook.is_file():
        return False
    return str(kb.get("source_sha256") or "") == sha256_file(workbook)


def catalog_is_current(folder: Path | None = None, out_dir: Path | None = None) -> bool:
    workbook = find_workbook(folder)
    if workbook is None:
        return False
    kb = load_kb(out_dir)
    if not kb_is_current(kb, workbook):
        return False
    catalog = catalog_path(out_dir)
    if not catalog.is_file():
        return False
    stored = load_json(catalog)
    resolutions = resolutions_path(out_dir)
    expected = sha256_file(resolutions) if resolutions.is_file() else ""
    return str(stored.get("resolutions_sha256") or "") == expected


def ensure_current(folder: Path | None = None, out_dir: Path | None = None) -> bool:
    """Rebuild when the workbook or the conflict resolutions change. Return True when current."""
    directory = folder or DEFAULT_DIR
    target = out_dir or DEFAULT_OUT
    if catalog_is_current(directory, target):
        return True
    workbook = find_workbook(directory)
    if workbook is None:
        return False
    from build_partner_intake_questionnaire_kb import build

    build(workbook, target)
    return catalog_is_current(directory, target)


def story_blob(story: dict[str, Any] | None) -> str:
    if not story:
        return ""
    return "\n".join(
        str(story.get(key) or "")
        for key in (
            "id",
            "title",
            "description",
            "acceptance_criteria",
            "area_path",
            "application",
            "nearest_feature_title",
        )
    )


def story_is_finance_or_scm(story: dict[str, Any] | None) -> bool:
    blob = story_blob(story)
    if not blob:
        return False
    if _FNO.search(blob) and not re.search(r"\b(crm|customer service|d365ce)\b", blob, re.I):
        return True
    return False


def story_matches(story: dict[str, Any] | None) -> bool:
    """Attach the questionnaire only when the story is about that form."""
    if not story or story_is_finance_or_scm(story):
        return False
    story_id = str(story.get("id") or story.get("us_ref") or "").strip()
    blob = story_blob(story)
    if story_id in OUT_OF_SCOPE_IDS and not _VOCAB.search(blob) and not _PORTAL.search(blob):
        return False
    if story_id in IN_SCOPE_IDS:
        return True
    if story_id == "116524" and _PORTAL.search(blob):
        return True
    if _VOCAB.search(blob):
        return True
    if _PORTAL.search(blob) and re.search(r"\b(mandatory|show|hide|validation|required)\b", blob, re.I):
        return True
    return False


def _tokens(text: str) -> set[str]:
    return {item.lower() for item in _WORD.findall(text or "") if len(item) > 2}


def text_for_story(kb: dict[str, Any], story: dict[str, Any]) -> str:
    """Keep the questionnaire sentences that belong to this story."""
    blob = story_blob(story)
    story_id = str(story.get("id") or story.get("us_ref") or "").strip()
    tokens = _tokens(blob)
    lines = [
        f"Partner intake questionnaire source: {kb.get('source_path')}.",
        f"Document status: {kb.get('document_status')}.",
        str(kb.get("ado_system_of_record") or ""),
        str(kb.get("scope") or ""),
        str(kb.get("out_of_scope") or ""),
    ]
    for question in kb.get("questions") or []:
        qid = str(question.get("id") or "")
        hay = " ".join(
            str(question.get(key) or "")
            for key in ("id", "label", "shown_when", "required_when", "validation", "d365_field")
        )
        if story_id and story_id in hay:
            lines.append(_question_line(question))
            continue
        if qid and qid.lower() in blob.lower():
            lines.append(_question_line(question))
            continue
        if tokens & _tokens(hay):
            lines.append(_question_line(question))
    for rule in kb.get("rules") or []:
        ado = str(rule.get("ado") or "")
        hay = " ".join(str(rule.get(key) or "") for key in ("rule_type", "condition", "effect", "questions", "ado"))
        if story_id and story_id in ado:
            lines.append(_rule_line(rule))
            continue
        if tokens & _tokens(hay):
            lines.append(_rule_line(rule))
    age_settled = any(
        str(row.get("id") or "") == "QC-004" and not conflict_is_open(row)
        for row in kb.get("conflicts") or []
        if isinstance(row, dict)
    )
    for item in kb.get("open_items") or []:
        item_text = " ".join(str(item.get(key) or "") for key in item)
        if age_settled and re.search(r"\b(age|sex)\b", item_text, re.I):
            continue
        lines.append(
            "Open item {item}: {question} Proposed: {proposed}".format(
                item=item.get("item"),
                question=item.get("question"),
                proposed=item.get("proposed"),
            )
        )
    for conflict in kb.get("conflicts") or []:
        if conflict_is_open(conflict):
            lines.append(f"Conflict: {conflict.get('statement')}")
            if conflict.get("note"):
                lines.append(str(conflict.get("note")))
            continue
        fact = str(conflict.get("governing_fact") or "")
        lines.append(
            "Governing source data dictionary for {id}: {fact}".format(
                id=conflict.get("id"),
                fact=fact or conflict.get("statement"),
            )
        )
    return "\n".join(line for line in lines if line)


def _question_line(question: dict[str, Any]) -> str:
    return (
        "Question {id} ({section}): {label}. Type {type}. Required {required}. "
        "Required when: {required_when}. Shown when: {shown_when}. "
        "Validation: {validation}. D365 field (proposed): {d365}."
    ).format(
        id=question.get("id"),
        section=question.get("section"),
        label=question.get("label"),
        type=question.get("type"),
        required=question.get("required"),
        required_when=question.get("required_when") or "—",
        shown_when=question.get("shown_when") or "—",
        validation=question.get("validation") or "—",
        d365=question.get("d365_field") or "—",
    )


def _rule_line(rule: dict[str, Any]) -> str:
    return (
        "Rule {number} ({rule_type}): If {condition}, then {effect} "
        "Questions: {questions}. ADO: {ado}."
    ).format(
        number=rule.get("number"),
        rule_type=rule.get("rule_type"),
        condition=rule.get("condition"),
        effect=rule.get("effect"),
        questions=rule.get("questions"),
        ado=rule.get("ado") or "—",
    )


def lookup(
    story: dict[str, Any] | None = None,
    query: str = "",
    out_dir: Path | None = None,
) -> dict[str, Any]:
    kb = load_kb(out_dir)
    if not kb:
        return {"matched": False, "reason": "knowledge base missing"}
    matched_story = bool(story and story_matches(story))
    blob = " ".join(part for part in (story_blob(story), query) if part)
    tokens = _tokens(blob)
    questions = []
    for question in kb.get("questions") or []:
        hay = " ".join(str(question.get(key) or "") for key in question)
        if not tokens or tokens & _tokens(hay) or str(question.get("id") or "").lower() in blob.lower():
            questions.append(question)
    rules = []
    for rule in kb.get("rules") or []:
        hay = " ".join(str(rule.get(key) or "") for key in rule)
        if not tokens or tokens & _tokens(hay):
            rules.append(rule)
    return {
        "matched": matched_story or bool(query),
        "document_status": kb.get("document_status"),
        "source_path": kb.get("source_path"),
        "questions": questions[:40],
        "rules": rules[:27],
        "open_items": kb.get("open_items") or [],
        "conflicts": kb.get("conflicts") or [],
        "text": text_for_story(kb, story or {"title": query, "description": query}),
    }


def answers_gap(kb: dict[str, Any], sentence: str, question: str) -> bool:
    """True when a cited questionnaire or resolved dictionary fact states the missing fact."""
    blob = f"{sentence} {question}"
    if not blob.strip():
        return False
    for conflict in kb.get("conflicts") or []:
        if not conflict_is_open(conflict):
            fact = str(conflict.get("governing_fact") or "")
            if fact and len(_tokens(blob) & _tokens(fact)) >= 2:
                return True
            continue
        statement = str(conflict.get("statement") or "")
        if _tokens(blob) & _tokens(statement) and (
            _QID.search(blob) is None
            or any(qid.lower() in statement.lower() for qid in _QID.findall(blob))
        ):
            if any(
                word in blob.lower()
                for word in ("serial", "150", "200", "age", "sex", "additional details", "partner reference")
            ):
                return False
    age_settled = any(
        str(row.get("id") or "") == "QC-004" and not conflict_is_open(row)
        for row in kb.get("conflicts") or []
        if isinstance(row, dict)
    )
    for item in kb.get("open_items") or []:
        item_text = " ".join(str(item.get(key) or "") for key in item)
        if age_settled and re.search(r"\b(age|sex)\b", item_text, re.I):
            continue
        if _tokens(blob) & _tokens(item_text) and re.search(
            r"\b(age|sex|help text|service report|submission id|veeva)\b", blob, re.I
        ):
            return False
    haystacks = [_question_line(row) for row in kb.get("questions") or []]
    haystacks.extend(_rule_line(row) for row in kb.get("rules") or [])
    haystacks.extend(
        str(row.get("governing_fact") or "")
        for row in kb.get("conflicts") or []
        if isinstance(row, dict) and not conflict_is_open(row)
    )
    blob_tokens = _tokens(blob)
    for hay in haystacks:
        shared = blob_tokens & _tokens(hay)
        if len(shared) >= 3:
            return True
    return False
