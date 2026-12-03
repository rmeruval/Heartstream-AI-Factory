#!/usr/bin/env python3
"""Plan one case per stated branch. This module does not write step sentences."""
from __future__ import annotations

import re
from typing import Any

CORE = "Core (AC-Mandated)"
EDGE = "Edge Case / Recommendation"
P1 = "P1 (High)"
P2 = "P2 (Medium)"
P3 = "P3 (Low)"


def _split_list(fragment: str) -> list[str]:
    parts = re.split(r"\s*,\s*|\s+\band\b\s+|\s+\bor\b\s+", fragment or "", flags=re.I)
    cleaned: list[str] = []
    for part in parts:
        text = re.sub(r"\s+", " ", part).strip(" .;")
        text = re.sub(r"(?i)^(the|a|an)\s+", "", text).strip()
        if text and text.lower() not in cleaned:
            cleaned.append(text)
    return cleaned


def _actors(text: str) -> list[str]:
    match = re.search(r"(?i)(?:authorized|authorised)\s+(.+?)\s+users?\b", text or "")
    if not match:
        return []
    return _split_list(match.group(1))


def _entry_points(text: str) -> list[str]:
    match = re.search(r"(?i)\bfrom the\s+(.+?)(?:\.|$)", text or "")
    if not match:
        return []
    return _split_list(match.group(1))


def _maintained(text: str) -> list[str]:
    match = re.search(r"(?i)^(.+?)\s+can be maintained\b", text or "")
    if not match:
        return []
    return _split_list(match.group(1))


def _field(display_name: str, fields: list[dict[str, Any]]) -> dict[str, Any] | None:
    needle = display_name.strip().lower()
    for field in fields:
        if str(field.get("display_name") or "").strip().lower() == needle:
            return field
    return None


def _mentioned(name: str, corpus: str) -> bool:
    return name.strip().lower() in corpus.lower()


def _case(
    *,
    source_tag: str,
    label: str,
    category: str,
    priority_category: str,
    blocked: bool = False,
    partial: bool = False,
    requirement: str = "",
) -> dict[str, Any]:
    return {
        "source_tag": source_tag,
        "label": label,
        "category": category,
        "priority_category": priority_category,
        "blocked": blocked,
        "partial": partial,
        "requirement": requirement,
        "query_id": "",
    }


def plan_branches(
    criteria: list[str],
    *,
    story_id: str,
    dictionary_fields: list[dict[str, Any]] | None = None,
    unsupported: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Return the case shells a story's acceptance criteria require.

    Labels name the branch. They are not step text.
    """
    fields = [field for field in (dictionary_fields or []) if isinstance(field, dict)]
    corpus = "\n".join(criteria)
    planned: list[dict[str, Any]] = []
    actors: list[str] = []
    primary_tag = "AC1"
    saw_association = False
    saw_form = False

    for index, raw in enumerate(criteria, start=1):
        text = str(raw or "").strip()
        tag = f"AC{index}"
        found_actors = _actors(text)
        if found_actors:
            actors = found_actors
            primary_tag = tag
        if re.search(r"(?i)\bemail\s+or\s+phone\b", text):
            planned.append(_case(source_tag=tag, label="email only", category=CORE, priority_category=P2))
            planned.append(_case(source_tag=tag, label="phone only", category=CORE, priority_category=P2))
            planned.append(
                _case(
                    source_tag=tag,
                    label="email and phone both blank",
                    category=EDGE,
                    priority_category=P1,
                    blocked=True,
                )
            )
        if re.search(r"(?i)active account", text) and re.search(r"(?i)without|independently", text):
            saw_association = True
            if primary_tag != tag:
                primary_tag = f"{primary_tag}/{tag}"
            planned.append(
                _case(source_tag=tag, label="created without an account", category=CORE, priority_category=P1)
            )
            planned.append(
                _case(
                    source_tag=tag,
                    label="linking a contact to an inactive account",
                    category=EDGE,
                    priority_category=P2,
                    blocked=True,
                )
            )
        points = _entry_points(text)
        if points:
            saw_form = True
            for point in points[1:]:
                partial = "qualif" in point.lower()
                planned.append(
                    _case(
                        source_tag=tag,
                        label=point,
                        category=CORE,
                        priority_category=P1,
                        partial=partial,
                    )
                )
        for item in _maintained(text):
            planned.append(_case(source_tag=tag, label=item, category=CORE, priority_category=P1))
        if re.search(r"(?i)audit", text) and re.search(r"(?i)governed", text):
            planned.append(
                _case(
                    source_tag=tag,
                    label="changes to governed fields recorded in audit history",
                    category=CORE,
                    priority_category=P1,
                    blocked=True,
                )
            )
        if re.search(r"(?i)regional variations|exceptions that should be considered", text):
            planned.append(
                _case(
                    source_tag=tag,
                    label="regional variations or exceptions",
                    category=CORE,
                    priority_category=P1,
                    blocked=True,
                )
            )
        if any(re.search(r"(?i)max(?:imum)? length:\s*\d+", str(field.get("additional") or "")) for field in fields):
            named = [
                str(field.get("display_name") or "")
                for field in fields
                if _mentioned(str(field.get("display_name") or ""), text)
                and re.search(r"(?i)max(?:imum)? length:\s*\d+", str(field.get("additional") or ""))
            ]
            if named and not any(row["label"] == "field maximum lengths" for row in planned):
                planned.append(
                    _case(
                        source_tag=tag,
                        label="field maximum lengths",
                        category=EDGE,
                        priority_category=P2,
                        requirement=tag,
                    )
                )

    if actors:
        first = actors[0]
        label = f"{first} user creates the record"
        if saw_association:
            label = f"{first} user creates the record and links an active account"
        if saw_form:
            label = f"{label} from the contact form"
        planned.insert(
            0,
            _case(source_tag=primary_tag, label=label, category=CORE, priority_category=P1),
        )
        for actor in actors[1:]:
            blocked = "-" in actor
            planned.append(
                _case(
                    source_tag=primary_tag.split("/")[0],
                    label=f"{actor} user can create the record",
                    category=CORE,
                    priority_category=P1,
                    blocked=blocked,
                )
            )
        planned.append(
            _case(
                source_tag=primary_tag.split("/")[0],
                label="a user without an authorised role cannot create the record",
                category=EDGE,
                priority_category=P1,
                blocked=True,
            )
        )

    for field in fields:
        name = str(field.get("display_name") or "").strip()
        if not name or _mentioned(name, corpus):
            continue
        mandatory = str(field.get("mandatory") or "").strip().lower() in {"yes", "true", "y"}
        logical = str(field.get("logical_name") or "").strip()
        if mandatory:
            priority = P3 if name.lower() == "owner" else P2
            planned.append(
                _case(
                    source_tag="DD",
                    label=name,
                    category=EDGE,
                    priority_category=priority,
                    blocked=True,
                    requirement=f"Business Data Dictionary ({name}) — not referenced in the acceptance criteria",
                )
            )
        elif not logical and "role" in name.lower() and re.search(r"(?i)\broles?\b", corpus):
            planned.append(
                _case(
                    source_tag="AC4" if len(criteria) >= 4 else "AC1",
                    label=name,
                    category=EDGE,
                    priority_category=P2,
                    blocked=True,
                    requirement=f"Business Data Dictionary ({name})",
                )
            )

    for item in unsupported or []:
        text = str(item or "").strip()
        if not text:
            continue
        planned.append(
            _case(
                source_tag="N/A",
                label=text,
                category=EDGE,
                priority_category=P2,
                blocked=True,
                requirement="Not Supported by Supplied Source",
            )
        )

    query = 1
    for row in planned:
        if row["blocked"]:
            row["query_id"] = f"Q-{story_id}-{query:02d}"
            query += 1
    return planned


def read_dictionary_fields(path: str, entity: str) -> tuple[list[dict[str, str]], str]:
    """Read Display Name, Logical Name, Mandatory, Data Type, and Additional Data for one entity."""
    from openpyxl import load_workbook

    book = load_workbook(path, data_only=True, read_only=True)
    sheet = None
    needle = entity.strip().lower()
    for name in book.sheetnames:
        lowered = name.lower()
        if f"({needle})" in lowered or lowered.startswith(needle):
            sheet = book[name]
            break
    if sheet is None:
        book.close()
        return [], ""
    rows = list(sheet.iter_rows(values_only=True))
    book.close()
    app_line = ""
    header_index = None
    for index, row in enumerate(rows):
        values = ["" if cell is None else str(cell).strip() for cell in row]
        blob = " ".join(values)
        if blob.lower().startswith("app:") or "app:" in blob.lower()[:40]:
            app_line = blob
        if "Display Name" in values and "Logical Name" in values:
            header_index = index
            headers = values
            break
    if header_index is None:
        return [], app_line
    columns = {name: headers.index(name) for name in ("Display Name", "Logical Name", "Mandatory", "Data Type", "Additional Data") if name in headers}
    fields: list[dict[str, str]] = []
    for row in rows[header_index + 1 :]:
        values = ["" if cell is None else str(cell).replace("\n", " ").strip() for cell in row]

        def cell(title: str) -> str:
            position = columns.get(title)
            if position is None or position >= len(values):
                return ""
            return values[position]

        display = cell("Display Name")
        if not display:
            continue
        fields.append(
            {
                "display_name": display,
                "logical_name": cell("Logical Name"),
                "mandatory": cell("Mandatory"),
                "data_type": cell("Data Type"),
                "additional": cell("Additional Data"),
            }
        )
    return fields, app_line
