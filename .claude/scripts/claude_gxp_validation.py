#!/usr/bin/env python3
"""Claude GxP Impact shape check for the finished user-story CSV.

Matches the shared layout contract in scripts/ado_user_story_csv_layout.py:
a finished User Story is Yes, No, or Need Clarification, and GxP Reasoning says why.
A blank cell whose reasoning starts with "Pending question:" is the pre-gate rows
JSON state. It is not a CSV failure here, so classification can finish before
scripts/gxp_impact_gate.py asks. The gate still withholds the working CSV until
the operator answers. Requires Validation/Clarification is not a stored value.

install() rebinds gxp_impact_findings on the shared layout module in the running
process only. No shared file is edited. GxP Impact must never appear as a line
in Description.
"""
from __future__ import annotations

import re
from typing import Any

ALLOWED = ("Yes", "No", "Need Clarification")
PENDING_PREFIX = "Pending question:"
RETIRED_VALUE = "Requires Validation/Clarification"
RETIRED_PREFIXES = ("Unclassified because", "Requires Validation because")
DQ_ID_RE = re.compile(r"DQ-(?:US-GXP|GXP|GXP-VAL)-\d{3,}")

_GXP_DESCRIPTION_LINE = re.compile(
    r"(?im)^[ \t]*GxP Impact:[ \t]*\S"
)


def gxp_impact_findings(
    work_item_type: str,
    value: str,
    description: str = "",
    reasoning: str = "",
) -> list[str]:
    findings: list[str] = []
    text = (value or "").strip()
    reason = (reasoning or "").strip()
    if work_item_type == "User Story":
        if text == "" and reason.startswith(PENDING_PREFIX):
            pass
        elif text == RETIRED_VALUE or text not in ALLOWED:
            findings.append("GxP Impact must be Yes, No, or Need Clarification")
        elif not reason or reason.startswith(PENDING_PREFIX) or reason.startswith(RETIRED_PREFIXES):
            findings.append("GxP Reasoning must explain why the flag is Yes, No, or Need Clarification")
        if _GXP_DESCRIPTION_LINE.search(description or ""):
            findings.append("GxP Impact must stay in the GxP Impact column")
    else:
        if text:
            findings.append("GxP Impact must be empty")
        if reason:
            findings.append("GxP Reasoning must be empty")
    return findings


def install(layout_module: Any) -> None:
    layout_module.gxp_impact_findings = gxp_impact_findings


PENDING_CONDITION = "gxp_impact_decision"


def pending_findings(
    rows: list[dict[str, str]],
    registers: list[dict[str, Any]],
    *,
    row_offset: int = 2,
) -> list[str]:
    """A blank GxP Impact with a `Pending question:` reason is legal only while the gate owns it.

    The gate (scripts/gxp_impact_gate.py) opens one blocking gxp_impact_decision row per
    pending story, keyed by the story's Title 3. A pending row with no matching open row
    means the gate never asked, so the CSV must not be treated as ready.
    """
    open_titles: set[str] = set()
    for payload in registers:
        for item in payload.get("items") or []:
            if (
                isinstance(item, dict)
                and item.get("condition") == PENDING_CONDITION
                and item.get("status") == "open"
            ):
                open_titles.add(str(item.get("scope") or "").strip())
    findings: list[str] = []
    for index, row in enumerate(rows):
        if (row.get("Work Item Type") or "").strip() != "User Story":
            continue
        if (row.get("GxP Impact") or "").strip():
            continue
        reason = (row.get("GxP Reasoning") or "").strip()
        if not reason.startswith(PENDING_PREFIX):
            continue
        title = (row.get("Title 3") or "").strip()
        if title not in open_titles:
            findings.append(
                f"row {row_offset + index}: GxP Impact is pending but no open gxp_impact_decision row "
                f"for '{title}' is on the Open DQ register. Run scripts/gxp_impact_gate.py first."
            )
    return findings


def register_findings(
    rows: list[dict[str, str]],
    registers: list[dict[str, Any]],
    *,
    row_offset: int = 2,
) -> list[str]:
    """A cited DQ id must exist on the register. The gate row may be blocking until answered."""
    items: dict[str, dict[str, Any]] = {}
    for payload in registers:
        for item in payload.get("items") or []:
            if isinstance(item, dict) and item.get("id"):
                items[str(item["id"])] = item
    findings: list[str] = []
    for index, row in enumerate(rows):
        if (row.get("Work Item Type") or "").strip() != "User Story":
            continue
        line = row_offset + index
        for dq in DQ_ID_RE.findall(row.get("GxP Reasoning") or ""):
            if dq not in items:
                findings.append(f"row {line}: {dq} is not in the Open DQ register")
    return findings
