#!/usr/bin/env python3
"""Classify a user story and build requirement-gap rows from story text.

The functions copy only the text the caller passes in. A missing fact becomes
a gap. They do not invent fields, commands, payloads, or sample values.
"""
from __future__ import annotations

import re
from typing import Any

PATH_TYPES = ("Happy", "Conditional", "Negative", "Edge", "Integration")
BUSINESS_DEPTH = {
    "Configuration",
    "Customization",
    "Workflow",
    "Security",
    "Integration",
    "Report",
    "Conversion",
}
GAP_CATEGORIES = (
    "Missing Business Data",
    "Missing Integration Information",
    "Missing Security Details",
    "Missing Testability Information",
)
INTEGRATION_FACTS = (
    "source_system",
    "target_system",
    "trigger",
    "direction",
    "data_elements",
    "expected_response",
)
OOB_MARKERS = (
    "out of the box",
    "out-of-box",
    "out of box",
    "standard dynamics",
    "no customization",
)
SECURITY_NEED = (
    "access",
    "permission",
    "security role",
    "ownership",
    "business unit",
)
_NEGATIVE = re.compile(
    r"\b(prevents?|rejected?|rejects|denied|invalid|blocked|blocks|block|error|fails|fail)\b|must not|does not save|not saved",
    re.I,
)
_CONDITIONAL = re.compile(r"\b(if|when|unless)\b|only when|provided that", re.I)
_EDGE = re.compile(r"\b(maximum|minimum|limit|boundary|duplicate|empty|blank)\b|at most|at least", re.I)
_SUCCESS = re.compile(
    r"\b(save|saved|success|successfully|created|posted|sent|configured|defined|recorded|visible|completed|transferred|assigned|approved|routed)\b",
    re.I,
)
_NEED = re.compile(r"i need to\s+(.+?)(?:,\s*so that|\.|$)", re.I)


def extract_need(description: str) -> str:
    match = _NEED.search(description or "")
    return (match.group(1) if match else "").strip().lower()


def _classified(story_class: str, confidence: str, reason: str) -> dict[str, str]:
    depth = "standard" if story_class == "OOB" else "business"
    return {
        "story_class": story_class,
        "depth": depth,
        "confidence": confidence,
        "reason": reason,
    }


def classify_story(
    user_story_type: str,
    description: str,
    title: str = "",
    acceptance_criteria: str = "",
) -> dict[str, str]:
    """Return the story class. An unsupported column and text leave story_class blank."""
    need = extract_need(description)
    blob = " ".join([title or "", description or "", acceptance_criteria or ""]).lower()
    column = (user_story_type or "").strip()
    if need and any(word in need for word in SECURITY_NEED):
        return _classified(
            "Security",
            "explicit" if column else "derived",
            "The need names access, permission, or ownership.",
        )
    mapped = {
        "interface": "Integration",
        "configuration": "Configuration",
        "workflow": "Workflow",
        "report": "Report",
        "conversion": "Conversion",
    }
    key = column.lower()
    if key in mapped:
        return _classified(mapped[key], "explicit", f"User Story Type is {column}.")
    if key in {"customization/oob", "customization"}:
        if any(marker in blob for marker in OOB_MARKERS) or re.search(r"\boob\b", blob):
            return _classified("OOB", "explicit", "The story states standard or out-of-box behavior.")
        return _classified(
            "Customization",
            "derived",
            "User Story Type is Customization/OOB and the story does not state out-of-box behavior.",
        )
    return {
        "story_class": "",
        "depth": "stated",
        "confidence": "assumption",
        "reason": "Story type not identified",
    }


def required_slots(story_class: str) -> list[str]:
    if story_class == "OOB":
        return ["Happy"]
    if story_class == "Integration":
        return ["Happy", "Conditional", "Negative", "Edge", "Integration"]
    if story_class in BUSINESS_DEPTH:
        return ["Happy", "Conditional", "Negative", "Edge"]
    return []


def stated_path_types(text: str) -> list[str]:
    """Path types the criterion text itself states. Mandatory alone is not Negative."""
    raw = text or ""
    if not raw.strip():
        return []
    found: list[str] = []
    negative = _NEGATIVE.search(raw) is not None
    success = _SUCCESS.search(raw) is not None
    if not negative or success:
        found.append("Happy")
    if _CONDITIONAL.search(raw):
        found.append("Conditional")
    if negative:
        found.append("Negative")
    if _EDGE.search(raw):
        found.append("Edge")
    return found


def make_gap(
    *,
    story_key: str,
    index: int,
    category: str,
    description: str,
    impact: str,
    information_required: str,
    path_type: str = "",
) -> dict[str, str]:
    if category not in GAP_CATEGORIES:
        raise ValueError(f"unknown gap category: {category}")
    question = information_required.strip()
    if question and not question.endswith("?"):
        question = question.rstrip(".") + "?"
    return {
        "gap_id": f"GAP-{story_key}-{index:02d}",
        "category": category,
        "description": description,
        "impact": impact,
        "information_required": information_required,
        "status": "BLOCKED",
        "user_story_id": story_key,
        "path_type": path_type,
        "question": question,
    }


def slot_category(slot: str) -> str:
    if slot == "Integration":
        return "Missing Integration Information"
    if slot == "Edge":
        return "Missing Testability Information"
    return "Missing Business Data"


def gaps_for_story(
    story_key: str,
    story_class: str,
    stated: set[str] | list[str],
    *,
    integration_facts: dict[str, str] | None = None,
    start_index: int = 1,
) -> list[dict[str, str]]:
    """Gap rows for an unclassified story, empty required slots, and blank integration facts."""
    stated_set = set(stated)
    gaps: list[dict[str, str]] = []
    index = start_index
    if not story_class:
        gaps.append(
            make_gap(
                story_key=story_key,
                index=index,
                category="Missing Testability Information",
                description="Story type not identified.",
                impact="cannot choose test depth",
                information_required=(
                    "Which story type applies: OOB, Configuration, Customization, "
                    "Integration, Security, Workflow, Report, or Conversion?"
                ),
            )
        )
        return gaps
    for slot in required_slots(story_class):
        if slot in stated_set:
            continue
        gaps.append(
            make_gap(
                story_key=story_key,
                index=index,
                category=slot_category(slot),
                description=f"{slot} behavior is not stated for this story.",
                impact=f"cannot generate {slot} case",
                information_required=f"Which {slot.lower()} outcome should the tester validate, and what does the system do?",
                path_type=slot,
            )
        )
        index += 1
    if story_class == "Integration":
        facts = integration_facts or {}
        for fact in INTEGRATION_FACTS:
            if str(facts.get(fact) or "").strip():
                continue
            label = fact.replace("_", " ")
            gaps.append(
                make_gap(
                    story_key=story_key,
                    index=index,
                    category="Missing Integration Information",
                    description=f"{label} is not stated.",
                    impact=f"cannot generate complete validation steps for {label}",
                    information_required=f"What is the {label} for this integration?",
                    path_type="Integration",
                )
            )
            index += 1
    return gaps


def test_data_lines(characteristics: list[dict[str, str]]) -> tuple[list[str], list[dict[str, str]]]:
    """Cited field/value pairs, plus a gap line when the field has no value.

    characteristics items are {"field": "...", "value": "..."} copied from the story.
    """
    lines: list[str] = []
    missing: list[dict[str, str]] = []
    for item in characteristics:
        field = str(item.get("field") or "").strip()
        value = str(item.get("value") or "").strip()
        if not field:
            continue
        if value:
            lines.append(f"{field} = {value}")
        else:
            lines.append(f"{field} = value not stated")
            missing.append(item)
    return lines, missing


def coverage_slot_findings(
    cases: list[dict[str, Any]],
    gaps: list[dict[str, Any]],
) -> list[str]:
    """Fail a classified story that omits a required slot and has no gap for it."""
    by_story: dict[str, dict[str, Any]] = {}
    for case in cases:
        key = str(case.get("user_story_id") or case.get("scenario_id") or "").strip()
        if not key:
            continue
        bucket = by_story.setdefault(key, {"class": "", "paths": set(), "has_integration_details": False})
        story_class = str(case.get("story_class") or "").strip()
        if story_class:
            bucket["class"] = story_class
        path = str(case.get("path_type") or "").strip()
        if path:
            bucket["paths"].add(path)
        if isinstance(case.get("integration_details"), dict):
            bucket["has_integration_details"] = True
    findings: list[str] = []
    for key, bucket in by_story.items():
        if not bucket["class"]:
            continue
        story_gaps = [
            gap
            for gap in gaps
            if str(gap.get("user_story_id") or "").strip() == key
        ]
        gap_paths = {str(gap.get("path_type") or "").strip() for gap in story_gaps}
        for slot in required_slots(str(bucket["class"])):
            if slot in bucket["paths"] or slot in gap_paths:
                continue
            findings.append(
                f"story {key}: {bucket['class']} slot {slot} has no case and no requirement gap"
            )
        if bucket["class"] == "Integration":
            fact_gaps = [
                gap
                for gap in story_gaps
                if gap.get("category") == "Missing Integration Information"
            ]
            integration_cases = [
                case
                for case in cases
                if str(case.get("user_story_id") or case.get("scenario_id") or "").strip() == key
                and isinstance(case.get("integration_details"), dict)
            ]
            if not fact_gaps and not integration_cases:
                findings.append(
                    f"story {key}: Integration facts are not on the case and have no requirement gap"
                )
    return findings
