#!/usr/bin/env python3
"""CRM security-structure knowledge base.

The Excel file in inputs/design/CRM/SEC stays the source of truth. This module
reads the extracted JSON so a test-case run can look up a named persona, its
Dynamics 365 security role, and the privilege depths the workbook states.

Only visible workbook sheets are used. A hidden sheet is not a source.
A matrix cell and a note on the same visible row that disagree stay a
conflict. This module does not pick a side.

    python scripts/build_security_structure_kb.py
    python scripts/lookup_security_structure.py --query "Sales Leader lead access"
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SEC_DIR = ROOT / "inputs" / "design" / "CRM" / "SEC"
DEFAULT_OUT = ROOT / "docs" / "intake" / "security"
KB_JSON = "crm.json"
KB_MD = "crm.md"
CATALOG_NAME = "catalog.json"
WAIVER_NAME = "waiver.json"
KB_SCHEMA_VERSION = "1.1"
VISIBLE_SHEETS = (
    "Entities",
    "v2 Business Units",
    "v2 Personas",
    "v2 Security Matrix",
    "v2 BU Structure",
)

_WORD = re.compile(r"[A-Za-z0-9]+")
_FNO = re.compile(
    r"\b(finance and operations|finance|f&o|fno|supply chain|scm)\b",
    re.I,
)
_CRM = re.compile(
    r"\b(crm|sales hub|customer service|sales & service|d365ce|customer engagement)\b",
    re.I,
)

# HeartStream persona aliases. Each alias is a phrase the workbook itself uses.
PERSONA_ALIASES: dict[str, tuple[str, ...]] = {
    "Sales Leader": (
        "sales leader",
        "sales leaders",
        "national sales leader",
        "national sales leaders",
        "sales manager",
    ),
    "Commercial Operations": (
        "commercial operations",
        "com ops",
        "sales operations leader",
    ),
    "Corporate Account Manager": (
        "corporate account manager",
        "account manager",
        "cam",
    ),
    "Strategic Account Manager": (
        "strategic account manager",
        "sam",
    ),
    "District Manager": (
        "district manager",
        "district sales manager",
        "dm",
    ),
    "Partner Account Manager": (
        "partner account manager",
        "partner acct mgr",
        "pam",
    ),
    "Inside Sales Representative": (
        "inside sales representative",
        "inside sales team",
        "inside sales",
        "inside sales rep",
    ),
    "Customer Service Manager": (
        "customer service manager",
        "csr manager",
    ),
    "Service Manager": (
        "service manager",
        "regional service lead",
    ),
    "Customer Service User": (
        "customer service user",
        "customer service representative",
        "csr",
    ),
    "Service Representative": ("service representative",),
    "Marketing Manager": ("marketing manager",),
    "Marketing User": (
        "marketing user",
        "marketing professional",
        "marketing users",
    ),
    "CRM Administrator": (
        "crm administrator",
        "system administrator",
        "hs admin",
    ),
    "CRM Configurator": (
        "crm configurator",
        "functional administrator",
        "system customizer",
    ),
    "Business / Read-Only User": (
        "business / read-only user",
        "read-only user",
        "read only user",
    ),
    "Order Management": ("order management",),
}

ENTITY_ALIASES: dict[str, tuple[str, ...]] = {
    "Lead": ("lead", "leads"),
    "Account": ("account", "accounts"),
    "Contact": ("contact", "contacts"),
    "Opportunity": ("opportunity", "opportunities"),
    "Opportunity Line": ("opportunity line", "opportunity lines"),
    "Quotes": ("quote", "quotes"),
    "Quote Lines": ("quote line", "quote lines"),
    "Sales Order": ("sales order", "order", "orders"),
    "Sales Order Lines": ("sales order line", "order line", "order lines"),
    "Installed Base": ("installed base",),
    "Contract": ("contract", "contracts"),
    "Case": ("case", "cases"),
    "Task": ("task", "tasks"),
    "Note": ("note", "notes"),
    "Product": ("product", "products"),
    "Price List": ("price list", "price lists"),
    "Currency": ("currency", "currencies"),
    "Competitor": ("competitor", "competitors"),
    "Partner Account": ("partner account", "partner accounts"),
    "Partner Contact": ("partner contact", "partner contacts"),
    "User": ("user", "users"),
    "Team": ("team", "teams"),
    "Business Unit": ("business unit", "business units"),
    "Team Chat": ("team chat", "team chats"),
    "External Communication": ("external communication", "external communications"),
    "Case Type": ("case type", "case types"),
    "Case Subtype": ("case subtype", "case subtypes"),
    "Return Order": ("return order", "return orders"),
}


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


def waiver_path(out_dir: Path | None = None) -> Path:
    return (out_dir or DEFAULT_OUT) / WAIVER_NAME


def load_waiver(out_dir: Path | None = None) -> dict[str, Any] | None:
    path = waiver_path(out_dir)
    if not path.is_file():
        return None
    return load_json(path)


def waiver_is_current(kb: dict[str, Any] | None = None, out_dir: Path | None = None) -> bool:
    """True when the operator waived the visible-sheet gaps for this workbook hash."""
    waiver = load_waiver(out_dir)
    if not waiver or str(waiver.get("status") or "") != "waived":
        return False
    current = kb or load_kb(out_dir)
    if not current:
        return False
    if str(waiver.get("source_sha256") or "") != str(current.get("source_sha256") or ""):
        return False
    return bool(waiver.get("visible_sheets_only"))


def find_workbook(sec_dir: Path | None = None) -> Path | None:
    folder = sec_dir or DEFAULT_SEC_DIR
    if not folder.is_dir():
        return None
    files = sorted(
        path
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() == ".xlsx" and not path.name.startswith("~$")
    )
    if not files:
        return None
    if len(files) > 1:
        raise SystemExit(
            "Two CRM security structure workbooks are in inputs/design/CRM/SEC. "
            "Ask which file. Do not pick one."
        )
    return files[0]


def load_kb(out_dir: Path | None = None) -> dict[str, Any] | None:
    path = kb_json_path(out_dir)
    if not path.is_file():
        return None
    return load_json(path)


def kb_is_current(kb: dict[str, Any] | None, workbook: Path) -> bool:
    if not kb or not workbook.is_file():
        return False
    if str(kb.get("source_sha256") or "") != sha256_file(workbook):
        return False
    if str(kb.get("schema_version") or "") != KB_SCHEMA_VERSION:
        return False
    return bool(kb.get("visible_sheets_only"))


def catalog_is_current(sec_dir: Path | None = None, out_dir: Path | None = None) -> bool:
    workbook = find_workbook(sec_dir)
    if workbook is None:
        return False
    return kb_is_current(load_kb(out_dir), workbook)


def ensure_current(sec_dir: Path | None = None, out_dir: Path | None = None) -> bool:
    """Rebuild when the workbook is new or replaced. Return True when current."""
    folder = sec_dir or DEFAULT_SEC_DIR
    target = out_dir or DEFAULT_OUT
    if catalog_is_current(folder, target):
        return True
    workbook = find_workbook(folder)
    if workbook is None:
        return False
    from build_security_structure_kb import build

    build(workbook, target)
    return catalog_is_current(folder, target)


def story_blob(story: dict[str, Any] | None) -> str:
    if not story:
        return ""
    return "\n".join(
        str(story.get(key) or "")
        for key in ("title", "description", "acceptance_criteria", "area_path", "application")
    )


def story_is_crm(story: dict[str, Any] | None) -> bool:
    """Attach the CRM security design unless the story is Finance or SCM only."""
    blob = story_blob(story)
    area = str((story or {}).get("area_path") or "")
    text = f"{area}\n{blob}"
    if _FNO.search(text) and not _CRM.search(text):
        return False
    return True


def _contains_alias(text: str, alias: str) -> bool:
    pattern = r"(?<![A-Za-z0-9])" + re.escape(alias) + r"(?![A-Za-z0-9])"
    return re.search(pattern, text, re.I) is not None


def _alias_spans(text: str, alias: str) -> list[tuple[int, int]]:
    pattern = r"(?<![A-Za-z0-9])" + re.escape(alias) + r"(?![A-Za-z0-9])"
    return [(match.start(), match.end()) for match in re.finditer(pattern, text or "", re.I)]


def _overlaps(span: tuple[int, int], claimed: list[tuple[int, int]]) -> bool:
    start, end = span
    return any(start < other_end and end > other_start for other_start, other_end in claimed)


def match_personas(text: str) -> list[str]:
    found: list[str] = []
    source = text or ""
    # Longer aliases first so "customer service manager" does not also match
    # "service manager", and "inside sales representative" wins over "inside sales".
    ranked: list[tuple[int, str, str]] = []
    for persona, aliases in PERSONA_ALIASES.items():
        for alias in aliases:
            ranked.append((len(alias), persona, alias))
    ranked.sort(reverse=True)
    claimed_personas: set[str] = set()
    claimed_spans: list[tuple[int, int]] = []
    for _length, persona, alias in ranked:
        if persona in claimed_personas:
            continue
        for span in _alias_spans(source, alias):
            if _overlaps(span, claimed_spans):
                continue
            found.append(persona)
            claimed_personas.add(persona)
            claimed_spans.append(span)
            break
    return found


def match_entities(text: str) -> list[str]:
    found: list[str] = []
    ranked: list[tuple[int, str, str]] = []
    for entity, aliases in ENTITY_ALIASES.items():
        for alias in aliases:
            ranked.append((len(alias), entity, alias))
    ranked.sort(reverse=True)
    claimed: set[str] = set()
    for _length, entity, alias in ranked:
        if entity in claimed:
            continue
        if _contains_alias(text or "", alias):
            found.append(entity)
            claimed.add(entity)
    return found


def _persona_record(kb: dict[str, Any], name: str) -> dict[str, Any] | None:
    for row in kb.get("personas") or []:
        if isinstance(row, dict) and str(row.get("persona") or "") == name:
            return row
    return None


def lookup(
    *,
    story: dict[str, Any] | None = None,
    query: str = "",
    out_dir: Path | None = None,
) -> dict[str, Any]:
    kb = load_kb(out_dir)
    if not kb:
        return {"matched": False, "reason": "security knowledge base is missing"}
    text = "\n".join(part for part in (story_blob(story), query) if part)
    personas = match_personas(text)
    entities = match_entities(text)
    persona_rows = []
    for name in personas:
        record = _persona_record(kb, name)
        if record:
            persona_rows.append(record)
    privileges = []
    for row in kb.get("privileges") or []:
        if not isinstance(row, dict):
            continue
        if personas and str(row.get("persona") or "") not in personas:
            continue
        if entities and str(row.get("entity") or "") not in entities:
            continue
        if personas or entities:
            privileges.append(row)
    conflicts = []
    for row in kb.get("conflicts") or []:
        if not isinstance(row, dict):
            continue
        persona = str(row.get("persona") or "")
        entity = str(row.get("entity") or "")
        if personas and persona and persona not in personas:
            continue
        if entities and entity and entity not in entities:
            continue
        if personas or entities or not (persona or entity):
            conflicts.append(row)
    open_points = []
    for row in kb.get("open_points") or []:
        if not isinstance(row, dict):
            continue
        blob = " ".join(str(row.get(key) or "") for key in ("item", "discussion", "design", "status"))
        if personas and not any(_contains_alias(blob, alias) for name in personas for alias in PERSONA_ALIASES.get(name, (name.lower(),))):
            if not any(token in blob.lower() for token in (query or "").lower().split() if len(token) > 4):
                continue
        open_points.append(row)
    return {
        "matched": True,
        "source_path": kb.get("source_path"),
        "source_sha256": kb.get("source_sha256"),
        "document_status": kb.get("document_status"),
        "personas": persona_rows,
        "entities": entities,
        "privileges": privileges,
        "conflicts": conflicts,
        "open_points": open_points,
        "access_principles": kb.get("access_principles") or [],
        "waiver": load_waiver(out_dir) if waiver_is_current(kb, out_dir) else None,
        "text": text_for_story(kb, story or {"title": query, "description": query}),
    }


def text_for_story(kb: dict[str, Any], story: dict[str, Any] | None) -> str:
    """Cited sentences for one story. Conflicts and open points stay visible."""
    text = story_blob(story)
    personas = match_personas(text)
    entities = match_entities(text)
    lines = [
        f"CRM security structure source: {kb.get('source_path')}.",
        f"Document status: {kb.get('document_status')}.",
        "The workbook is a Draft. Only visible sheets are used. A privilege is used only when the cited visible sheet states it.",
    ]
    if waiver_is_current(kb):
        lines.append(
            "The operator waived the listed visible-sheet Security Structure gaps. "
            "Do not invent the missing fact. A conflicted or unsettled privilege stays unpicked."
        )
    for principle in kb.get("access_principles") or []:
        lines.append(str(principle))
    if not personas:
        lines.append(
            "This story does not name a HeartStream persona from the security structure. "
            "Do not pick a security role."
        )
    for name in personas:
        record = _persona_record(kb, name)
        if not record:
            lines.append(f"Persona {name} is named and is not on the visible persona sheet.")
            continue
        lines.append(
            "Persona {persona}: security role {role}; placement {placement}; "
            "access scope {scope}.".format(
                persona=record.get("persona"),
                role=record.get("security_role") or record.get("v2_security_role") or "(not listed)",
                placement=record.get("placement") or record.get("v2_placement") or "(not listed)",
                scope=record.get("access_scope") or record.get("v2_access_scope") or "(not listed)",
            )
        )
    wanted_entities = set(entities)
    for row in kb.get("privileges") or []:
        if not isinstance(row, dict):
            continue
        if personas and str(row.get("persona") or "") not in personas:
            continue
        if wanted_entities and str(row.get("entity") or "") not in wanted_entities:
            continue
        if not personas and not wanted_entities:
            continue
        lines.append(
            "{version} {persona} / {entity}: Create={create}; Read={read}; "
            "Write={write}; Delete={delete}; Assign={assign}; Share={share} "
            "({sheet}).".format(
                version=row.get("version"),
                persona=row.get("persona"),
                entity=row.get("entity"),
                create=row.get("create") or "(blank)",
                read=row.get("read") or "(blank)",
                write=row.get("write") or "(blank)",
                delete=row.get("delete") or "(blank)",
                assign=row.get("assign") or "(blank)",
                share=row.get("share") or "(blank)",
                sheet=row.get("sheet"),
            )
        )
    for row in kb.get("conflicts") or []:
        if not isinstance(row, dict):
            continue
        persona = str(row.get("persona") or "")
        entity = str(row.get("entity") or "")
        if personas and persona and persona not in personas:
            continue
        if wanted_entities and entity and entity not in wanted_entities:
            continue
        lines.append(f"Conflict: {row.get('statement')}")
    for row in kb.get("open_points") or []:
        if not isinstance(row, dict):
            continue
        status = str(row.get("status") or "")
        if status.lower() in {"aligned"}:
            continue
        blob = " ".join(str(row.get(key) or "") for key in ("item", "discussion", "design"))
        if personas and not any(
            _contains_alias(blob, alias)
            for name in personas
            for alias in PERSONA_ALIASES.get(name, (name.lower(),))
        ):
            if wanted_entities and not any(
                _contains_alias(blob, alias)
                for entity in wanted_entities
                for alias in ENTITY_ALIASES.get(entity, (entity.lower(),))
            ):
                continue
        lines.append(
            "Open point {id} ({status}): {item}. {design}".format(
                id=row.get("id"),
                status=status,
                item=row.get("item"),
                design=row.get("design"),
            )
        )
    return "\n".join(lines)


def settled_security_role(kb: dict[str, Any], persona: str) -> str:
    """Return the D365 role only when the visible persona sheet names a settled role."""
    record = _persona_record(kb, persona)
    if not record:
        return ""
    role = str(record.get("security_role") or record.get("v2_security_role") or "").strip()
    if not role or re.search(r"\b(tbc|to be defined|assumed)\b", role, re.I):
        return ""
    return role


def _normalize_role(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def privilege_is_settled(kb: dict[str, Any], persona: str, entity: str, privilege: str) -> str:
    """Return the depth when the visible matrix states one depth. Empty when silent or conflicted."""
    values: set[str] = set()
    for row in kb.get("privileges") or []:
        if not isinstance(row, dict):
            continue
        if str(row.get("persona") or "") != persona:
            continue
        if str(row.get("entity") or "") != entity:
            continue
        if str(row.get("unsettled") or ""):
            return ""
        depth = str(row.get(privilege.lower()) or "").strip()
        if depth:
            values.add(depth)
    if len(values) != 1:
        return ""
    depth = next(iter(values))
    if depth.upper() in {"TBD", "(BLANK)"}:
        return ""
    return depth
