#!/usr/bin/env python3
"""Canonical ADO user-story CSV/xlsx layout: write helpers + structural validation.

All `/generate-user-stories-from-transcript` CSV output must be written through
`write_csv()` and pass `validate_structure()` (also invoked by validate-user-story-csv.py).
Public Excel styling comes from docs/intake/user-story-csv-rulebook.yaml workbook.styling.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:  # pragma: no cover
    Workbook = None  # type: ignore
    Alignment = None  # type: ignore
    Font = None  # type: ignore
    PatternFill = None  # type: ignore
    get_column_letter = None  # type: ignore

USER_STORY_RE = re.compile(
    r"^As an?\s+.+\s*,?\s*I need to\s+.+\s*,?\s*so that\s+.+",
    re.IGNORECASE | re.DOTALL,
)

FIT_GAP_CLASSIFICATIONS = ("Fit", "Gap")
FIT_GAP_FEASIBILITY = ("High", "Medium", "Low")
REVIEW_PRIORITIES = ("High", "Medium", "Low")
APPROVAL_RECOMMENDATIONS = ("Review Required Before Approval", "Ready for Review")
FIT_GAP_MARKER = "\n\nFit-Gap Assessment\n------------------\n\n"
REVIEWER_GUIDANCE_MARKER = "\n\nReviewer Guidance\n-----------------\n\n"
# The pattern still reads an older description that says Partial Fit. Callers
# normalize that value to Gap before it is stored or shown.
_FIT_GAP_RE = re.compile(
    r"(?P<need>.*?)\n\nFit-Gap Assessment\n------------------\n\n"
    r"Potential Classification: (?P<classification>Fit|Partial Fit|Gap)\n\n"
    r"Process sequence ID: (?P<sequence>[^\n]+)\n"
    r"Process hierarchy: (?P<hierarchy>[^\n]+)\n\n"
    r"Reasoning:\n(?P<reasoning>.+?)\n\n"
    r"Feasibility: (?P<feasibility>High|Medium|Low)\n\n"
    r"Clarification Required: (?P<clarification>Yes|No)\n\n"
    r"Clarification Questions:\n(?P<questions>(?:- [^\n]+(?:\n|$))+)"
    r"(?=\nReviewer Guidance\n-----------------\n|\Z)",
    re.DOTALL,
)
_REVIEWER_GUIDANCE_RE = re.compile(
    r"\n\nReviewer Guidance\n-----------------\n\n"
    r"Review Priority:\n(?P<priority>High|Medium|Low)\n\n"
    r"Areas Requiring Attention:\n(?P<areas>(?:- [^\n]*\n)+)\n"
    r"Human Validation Required:\n(?P<validation>(?:- [^\n]*\n)+)\n"
    r"Approval Recommendation:\n"
    r"(?P<recommendation>Review Required Before Approval|Ready for Review)\s*\Z",
)
_REVIEWER_GUIDANCE_COLUMN_RE = re.compile(
    r"^Review Priority: (?P<priority>High|Medium|Low)\n\n"
    r"Areas Requiring Attention:\n(?P<areas>[^\n]+)\n\n"
    r"Human Validation Required:\n(?P<validation>[^\n]+)\n\n"
    r"Approval Recommendation:\n"
    r"(?P<recommendation>Review Required Before Approval|Ready for Review)\s*$",
)


def description_without_fit_gap(description: str) -> str:
    """User-story sentence only. The assessment is not part of SOW affinity."""
    marker = "\n\nFit-Gap Assessment\n"
    if marker in description:
        return description.split(marker, 1)[0].rstrip()
    return description.rstrip()


def hierarchy_label(assessment: dict[str, Any]) -> str:
    """Join catalog hierarchy titles. Missing hierarchy is None."""
    raw = assessment.get("hierarchy")
    if isinstance(raw, dict):
        parts: list[str] = []
        for key in ("end_to_end", "process_area", "process", "scenario"):
            value = raw.get(key)
            if isinstance(value, dict):
                title = str(value.get("title") or "").strip()
            else:
                title = str(value or "").strip()
            if title and title.lower() != "none":
                parts.append(title)
        return " > ".join(parts) if parts else "None"
    text = str(raw or "").strip()
    return text or "None"


def normalize_fit_gap_classification(classification: str) -> str:
    """Partial Fit is Gap. The stored classification and the column are Fit or Gap."""
    text = (classification or "").strip()
    if text == "Partial Fit":
        return "Gap"
    return text


def process_sequence_label(assessment: dict[str, Any]) -> str:
    text = str(
        assessment.get("process_sequence_id") or assessment.get("sequence_id") or ""
    ).strip()
    return text or "None"


def render_fit_gap_section(assessment: dict[str, Any]) -> str:
    """Format the story section.

    Feasibility is taken only from the assessment. It is not derived from classification.
    """
    classification = str(
        assessment.get("classification") or assessment.get("potential_classification") or ""
    ).strip()
    feasibility = str(assessment.get("feasibility") or "").strip()
    required = str(assessment.get("clarification_required") or "").strip()
    reasoning = str(assessment.get("reasoning") or "").strip()
    sequence_id = process_sequence_label(assessment)
    hierarchy = hierarchy_label(assessment)
    raw_questions = assessment.get("questions") or []
    if classification not in FIT_GAP_CLASSIFICATIONS:
        raise ValueError(f"Potential Classification must be one of {FIT_GAP_CLASSIFICATIONS}")
    if feasibility not in FIT_GAP_FEASIBILITY:
        raise ValueError(f"Feasibility must be one of {FIT_GAP_FEASIBILITY}")
    if required not in ("Yes", "No"):
        raise ValueError("Clarification Required must be Yes or No")
    if not reasoning:
        raise ValueError("Fit-Gap reasoning is empty")
    if not isinstance(raw_questions, list):
        raise ValueError("Fit-Gap questions must be a list")
    questions = [str(item).strip() for item in raw_questions if str(item).strip()]
    if required == "No":
        questions = ["None"]
    elif not questions:
        raise ValueError("Clarification Required Yes needs at least one question")
    lines = "\n".join(f"- {item}" for item in questions)
    return (
        "Fit-Gap Assessment\n"
        "------------------\n\n"
        f"Potential Classification: {classification}\n\n"
        f"Process sequence ID: {sequence_id}\n"
        f"Process hierarchy: {hierarchy}\n\n"
        f"Reasoning:\n{reasoning}\n\n"
        f"Feasibility: {feasibility}\n\n"
        f"Clarification Required: {required}\n\n"
        f"Clarification Questions:\n{lines}\n"
    )


def apply_fit_gap_assessment(item: dict[str, Any]) -> None:
    """Copy classification and feasibility onto columns. Description stays the story sentence."""
    if str(item.get("Work Item Type") or "").strip() != "User Story":
        return
    item["Description"] = description_without_fit_gap(str(item.get("Description") or ""))
    raw = item.get("fit_gap_assessment")
    if not isinstance(raw, dict):
        return
    classification = normalize_fit_gap_classification(
        str(raw.get("classification") or raw.get("potential_classification") or "")
    )
    raw["classification"] = classification
    render_fit_gap_section(raw)
    item["Fit Gap Status"] = classification
    item["Fit Gap Reasoning"] = str(raw.get("reasoning") or "").strip()
    item["Feasibility"] = str(raw.get("feasibility") or "").strip()


def _bullet_lines(raw: Any, label: str) -> str:
    if not isinstance(raw, list):
        raise ValueError(f"{label} must be a list")
    items = [str(item).strip() for item in raw if str(item).strip()]
    if not items:
        raise ValueError(f"{label} needs at least one bullet")
    return "\n".join(f"- {item}" for item in items)


def _open_questions(raw: Any) -> list[str]:
    if not isinstance(raw, list):
        return []
    return [
        str(item).strip()
        for item in raw
        if str(item).strip() and str(item).strip().lower() != "none"
    ]


def review_priority_for(classification: str, feasibility: str, clarification: str) -> str:
    """High wins over Medium. Low is only Fit + High feasibility + no clarification."""
    classification = normalize_fit_gap_classification(classification)
    if classification == "Gap" or feasibility == "Low" or clarification == "Yes":
        return "High"
    if feasibility == "Medium":
        return "Medium"
    if classification == "Fit" and feasibility == "High" and clarification == "No":
        return "Low"
    return "Medium"


def _dedupe_guidance_strings(items: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for raw in items:
        text = str(raw).strip()
        if not text or text.lower() == "none":
            continue
        key = re.sub(r"\s+", " ", text.lower())
        if key in seen:
            continue
        seen.add(key)
        out.append(text)
    return out


# Review topics group Fit-Gap clarification questions. They do not add a business fact.
_REVIEW_THEMES: list[dict[str, Any]] = [
    {
        "title": "Approved content, claim reuse, and brand license",
        "priority": 1,
        "lane": "business",
        "why": "Customer-facing material still has an open approval unit and an open brand-license check.",
        "impact": "A campaign can send a claim or image that has not been accepted for reuse, or every send waits on a full-document approval.",
        "terms": (
            ("approved claim", 5),
            ("unit of approval", 5),
            ("whole document", 4),
            ("brand-license", 5),
            ("licensed content", 4),
            ("embed the approved", 4),
            ("reference it by address", 4),
            ("regulatory", 3),
        ),
    },
    {
        "title": "Who may create, approve, and send a campaign",
        "priority": 2,
        "lane": "business",
        "why": "Authoring rights, the named approver, and the opt-in required before email are not settled.",
        "impact": "Mail can go out without the required consent, or the wrong person can publish a campaign.",
        "terms": (
            ("opt-in", 5),
            ("consent", 4),
            ("who is allowed to create", 5),
            ("marketing leader", 5),
            ("approve a campaign", 4),
            ("before a marketing email", 4),
        ),
    },
    {
        "title": "Customer identity and which record is authoritative",
        "priority": 3,
        "lane": "data_ownership",
        "why": "The package still needs a decision on which account, contact, and distributor record holds orders, feedback, and content.",
        "impact": "An order, a feedback item, or a campaign can attach to the wrong customer, or a live customer number can be retired too early.",
        "terms": (
            ("duplicate customer", 5),
            ("unified marketing profile", 4),
            ("contact fields", 4),
            ("matched to an account", 5),
            ("trades under its own name", 5),
            ("larger company owns", 4),
            ("system of record", 4),
        ),
    },
    {
        "title": "Where a lead goes when it is not a commercial lead",
        "priority": 4,
        "lane": "business",
        "why": "People who are not commercial leads, and the destination used when placement time is measured, have no settled owner.",
        "impact": "Trade-show visitors and timed leads sit unowned or are measured against the wrong destination.",
        "terms": (
            ("trade-show", 5),
            ("not a commercial lead", 5),
            ("right place for a lead", 5),
            ("within 24 hours", 4),
            ("lead file", 3),
        ),
    },
    {
        "title": "External sources that feed the marketing profile",
        "priority": 5,
        "lane": "integration",
        "why": "The first profile still depends on which external platforms and purchased lists are in scope.",
        "impact": "Planning and the profile are built from the wrong system, or from a list that is not approved for that market.",
        "terms": (
            ("ecommerce", 5),
            ("amazon", 3),
            ("purchased contact", 5),
            ("contact lists", 4),
            ("sharepoint", 4),
            ("mediavalet", 3),
        ),
    },
    {
        "title": "How orders, devices, and products are classified",
        "priority": 6,
        "lane": "scope",
        "why": "End-market classification, whether registration requires an incentive, and which parts count as consumables are still open.",
        "impact": "Segment views and purchase history will mis-state the end market or the products on the account.",
        "terms": (
            ("stocking distributor", 5),
            ("unclassified", 4),
            ("end market", 4),
            ("incentive", 4),
            ("part numbers", 5),
            ("defibrillator", 4),
        ),
    },
    {
        "title": "Campaign boundary for the first release",
        "priority": 7,
        "lane": "scope",
        "why": "Geography, audience, start events, and the trend that should trigger planning are not fixed for the first campaign.",
        "impact": "Build starts on a region, audience, or trigger the business has not confirmed.",
        "terms": (
            ("which region", 5),
            ("first campaign", 4),
            ("events should start", 5),
            ("first email campaign", 5),
            ("audience and approved content", 5),
            ("segment trend", 5),
        ),
    },
    {
        "title": "How results are attributed when the end user is not on the order",
        "priority": 8,
        "lane": "business",
        "why": "Partner delivery and distributor sales still lack a result definition and a link back to a campaign.",
        "impact": "Channel sales or delivery will be treated as campaign performance without a traceable rule.",
        "terms": (
            ("delivery result", 5),
            ("performing better or worse", 5),
            ("tied to a campaign", 5),
            ("end user is not known", 5),
        ),
    },
    {
        "title": "Research inputs, survey timing, and who may see unapproved notes",
        "priority": 9,
        "lane": "data_ownership",
        "why": "Planning inputs, survey timing, and who may read informal notes versus approved claims are open.",
        "impact": "Planning uses unofficial figures, or unapproved competitive notes are visible beyond the people who should see them.",
        "terms": (
            ("off limits", 5),
            ("satisfaction survey", 4),
            ("how often should marketing survey", 5),
            ("market-share", 5),
            ("curates", 4),
            ("competitive notes", 5),
            ("not approved claims", 4),
        ),
    },
]

_VALIDATION_LANES: tuple[tuple[str, str], ...] = (
    ("business", "Business decisions requiring confirmation"),
    ("scope", "Scope decisions requiring confirmation"),
    ("integration", "Integration decisions requiring confirmation"),
    ("data_ownership", "Data ownership/source-of-truth decisions requiring confirmation"),
)

_LEFTOVER_THEME = {
    "title": "Other operating rules the stories would have to assume",
    "priority": 99,
    "lane": "business",
    "why": "These points do not share a larger theme, and each one would otherwise be assumed during build.",
    "impact": "Implementation will pick a rule the workshop did not confirm.",
}


def _package_review_priority(assessments: list[dict[str, Any]]) -> str:
    priorities = [
        str(derive_reviewer_guidance(item)["review_priority"]) for item in assessments
    ]
    if "High" in priorities:
        return "High"
    if "Medium" in priorities:
        return "Medium"
    return "Low"


def _review_items(assessment: dict[str, Any]) -> list[str]:
    """Open review points from one Fit-Gap assessment. No new business fact."""
    guidance = derive_reviewer_guidance(assessment)
    if guidance["review_priority"] == "Low":
        return []
    questions = _open_questions(assessment.get("questions"))
    if questions:
        return questions
    areas = [
        str(item).strip()
        for item in (guidance.get("areas_requiring_attention") or [])
        if str(item).strip() and str(item).strip().lower() != "none"
    ]
    return areas


def _theme_score(question: str, theme: dict[str, Any]) -> int:
    text = question.lower()
    return sum(weight for phrase, weight in theme["terms"] if phrase in text)


def _assign_review_theme(question: str) -> dict[str, Any]:
    best = _LEFTOVER_THEME
    best_score = 0
    for theme in _REVIEW_THEMES:
        score = _theme_score(question, theme)
        if score > best_score:
            best = theme
            best_score = score
    if best_score < 3:
        return _LEFTOVER_THEME
    return best


def _decision_line(questions: list[str]) -> str:
    bits = [question.rstrip("?").strip() for question in questions if question.strip()]
    if not bits:
        return "Confirm the open point in this area."
    if len(bits) == 1:
        return bits[0]
    return "; ".join(bits)


def _ready_package(priority: str = "Low") -> dict[str, Any]:
    return {
        "review_priority": priority,
        "approval_recommendation": "Ready for Review",
        "topics": [],
        "validation": {lane: [] for lane, _heading in _VALIDATION_LANES},
        "focus": [],
        "review_order": [],
    }


def consolidate_reviewer_guidance(assessments: list[dict[str, Any]]) -> dict[str, Any]:
    """One package-level review summary. Groups Fit-Gap questions; does not list each story."""
    if not assessments:
        return _ready_package()
    package_priority = _package_review_priority(assessments)
    if package_priority == "Low":
        return _ready_package("Low")
    grouped: dict[str, dict[str, Any]] = {}
    for assessment in assessments:
        for question in _review_items(assessment):
            theme = _assign_review_theme(question)
            bucket = grouped.setdefault(
                theme["title"],
                {"theme": theme, "questions": []},
            )
            if question not in bucket["questions"]:
                bucket["questions"].append(question)
    if not grouped:
        recommendation = (
            "Review Required Before Approval"
            if package_priority in {"High", "Medium"}
            else "Ready for Review"
        )
        return {
            "review_priority": package_priority,
            "approval_recommendation": recommendation,
            "topics": [
                {
                    "title": "Open product support",
                    "why": "At least one story is not a confirmed Fit with High feasibility.",
                    "impact": "Approving now accepts a need whose standard coverage or practicality is still open.",
                    "lane": "business",
                    "priority": 1,
                }
            ],
            "validation": {
                "business": ["Confirm product coverage and practicality before approval."],
                "scope": [],
                "integration": [],
                "data_ownership": [],
            },
            "focus": ["Open product support"],
            "review_order": ["Open product support"],
        }
    topics = sorted(grouped.values(), key=lambda item: item["theme"]["priority"])
    rendered_topics = [
        {
            "title": item["theme"]["title"],
            "why": item["theme"]["why"],
            "impact": item["theme"]["impact"],
            "lane": item["theme"]["lane"],
            "priority": item["theme"]["priority"],
            "decision": _decision_line(item["questions"]),
        }
        for item in topics
    ]
    validation: dict[str, list[str]] = {lane: [] for lane, _heading in _VALIDATION_LANES}
    for topic in rendered_topics:
        validation[str(topic["lane"])].append(
            f"{topic['title']}: {topic['decision']}"
        )
    order = [str(topic["title"]) for topic in rendered_topics]
    recommendation = (
        "Review Required Before Approval"
        if package_priority in {"High", "Medium"}
        else "Ready for Review"
    )
    return {
        "review_priority": package_priority,
        "approval_recommendation": recommendation,
        "topics": rendered_topics,
        "validation": validation,
        "focus": order,
        "review_order": order,
    }


def _render_topic_block(topics: list[dict[str, Any]]) -> str:
    if not topics:
        return (
            "- None\n"
            "  - Why it matters: No open clarification remains on the package.\n"
            "  - Impact if not validated: None"
        )
    blocks: list[str] = []
    for topic in topics:
        blocks.append(
            f"- {topic['title']}\n"
            f"  - Why it matters: {topic['why']}\n"
            f"  - Impact if not validated: {topic['impact']}"
        )
    return "\n\n".join(blocks)


def _render_validation_block(validation: dict[str, list[str]]) -> str:
    sections: list[str] = []
    for lane, heading in _VALIDATION_LANES:
        items = validation.get(lane) or []
        if items:
            lines = "\n".join(f"  - {item}" for item in items)
        else:
            lines = "  - None"
        sections.append(f"- {heading}\n{lines}")
    return "\n".join(sections)


def _render_recommendations(focus: list[str], review_order: list[str]) -> str:
    if not focus:
        focus_lines = "  - None"
        order_lines = "  - None"
    else:
        focus_lines = "  - " + "; ".join(focus)
        order_lines = "\n".join(f"  - {index}. {title}" for index, title in enumerate(review_order, start=1))
    return (
        "- Recommended review focus areas\n"
        f"{focus_lines}\n"
        "- Recommended review order\n"
        f"{order_lines}"
    )


def render_consolidated_reviewer_guidance_summary(guidance: dict[str, Any]) -> str:
    """Chat text for the single package-level Reviewer Guidance Summary."""
    priority = str(guidance.get("review_priority") or "").strip()
    recommendation = str(guidance.get("approval_recommendation") or "").strip()
    topics = list(guidance.get("topics") or [])
    validation = dict(guidance.get("validation") or {})
    focus = list(guidance.get("focus") or [])
    review_order = list(guidance.get("review_order") or [])
    if priority == "Low" and recommendation == "Ready for Review":
        topics = []
        validation = {lane: [] for lane, _heading in _VALIDATION_LANES}
        focus = []
        review_order = []
    return (
        "Reviewer Guidance Summary\n"
        "-------------------------\n\n"
        "Overall Review Priority:\n"
        f"{priority}\n\n"
        "Key Areas Requiring Attention:\n"
        f"{_render_topic_block(topics)}\n\n"
        "Human Validation Required:\n"
        f"{_render_validation_block(validation)}\n\n"
        "Review Recommendations:\n"
        f"{_render_recommendations(focus, review_order)}\n\n"
        "Approval Recommendation:\n"
        f"{recommendation}\n"
    )


def derive_reviewer_guidance(assessment: dict[str, Any]) -> dict[str, Any]:
    """Build the approver summary from the Fit-Gap judgment. Do not add a business fact."""
    classification = normalize_fit_gap_classification(
        str(assessment.get("classification") or assessment.get("potential_classification") or "")
    )
    feasibility = str(assessment.get("feasibility") or "").strip()
    clarification = str(assessment.get("clarification_required") or "").strip()
    priority = review_priority_for(classification, feasibility, clarification)
    if priority == "Low":
        return {
            "review_priority": "Low",
            "areas_requiring_attention": ["None"],
            "human_validation_required": ["None"],
            "approval_recommendation": "Ready for Review",
        }
    questions = _open_questions(assessment.get("questions"))
    if questions:
        areas = list(questions)
        validation = [f"Confirm before approval: {question}" for question in questions]
    elif classification == "Gap":
        areas = ["Product support for this need is not confirmed."]
        validation = ["Confirm whether a standard capability covers this need before approval."]
    elif feasibility == "Low":
        areas = ["Feasibility is Low."]
        validation = ["Confirm the missing detail or dependency before approval."]
    else:
        areas = ["A dependency or missing detail remains."]
        validation = ["Confirm the story is complete enough to approve."]
    return {
        "review_priority": priority,
        "areas_requiring_attention": areas,
        "human_validation_required": validation,
        "approval_recommendation": "Review Required Before Approval",
    }


def _summary_text(raw: Any, label: str) -> str:
    """One line for the column. None when the section has no open item."""
    if not isinstance(raw, list):
        raise ValueError(f"{label} must be a list")
    items = [str(item).strip() for item in raw if str(item).strip()]
    real = [item for item in items if item.lower() != "none"]
    if not real:
        return "None"
    return "; ".join(real)


def render_reviewer_guidance_column(guidance: dict[str, Any]) -> str:
    """Concise column cell. The Description section stays the full review text."""
    priority = str(guidance.get("review_priority") or "").strip()
    recommendation = str(guidance.get("approval_recommendation") or "").strip()
    if priority not in REVIEW_PRIORITIES:
        raise ValueError(f"Review Priority must be one of {REVIEW_PRIORITIES}")
    if recommendation not in APPROVAL_RECOMMENDATIONS:
        raise ValueError(f"Approval Recommendation must be one of {APPROVAL_RECOMMENDATIONS}")
    areas = _summary_text(guidance.get("areas_requiring_attention"), "Areas Requiring Attention")
    validation = _summary_text(
        guidance.get("human_validation_required"),
        "Human Validation Required",
    )
    return (
        f"Review Priority: {priority}\n\n"
        f"Areas Requiring Attention:\n{areas}\n\n"
        f"Human Validation Required:\n{validation}\n\n"
        f"Approval Recommendation:\n{recommendation}"
    )


def render_reviewer_guidance(guidance: dict[str, Any]) -> str:
    """Format the human-review section. The writer does not choose the content."""
    priority = str(guidance.get("review_priority") or "").strip()
    recommendation = str(guidance.get("approval_recommendation") or "").strip()
    if priority not in REVIEW_PRIORITIES:
        raise ValueError(f"Review Priority must be one of {REVIEW_PRIORITIES}")
    if recommendation not in APPROVAL_RECOMMENDATIONS:
        raise ValueError(f"Approval Recommendation must be one of {APPROVAL_RECOMMENDATIONS}")
    areas = _bullet_lines(guidance.get("areas_requiring_attention"), "Areas Requiring Attention")
    validation = _bullet_lines(
        guidance.get("human_validation_required"),
        "Human Validation Required",
    )
    return (
        "Reviewer Guidance\n"
        "-----------------\n\n"
        "Review Priority:\n"
        f"{priority}\n\n"
        f"Areas Requiring Attention:\n{areas}\n\n"
        f"Human Validation Required:\n{validation}\n\n"
        "Approval Recommendation:\n"
        f"{recommendation}\n"
    )


def apply_reviewer_guidance(item: dict[str, Any]) -> None:
    """Strip per-story Reviewer Guidance; package summary is produced once per run."""
    if str(item.get("Work Item Type") or "").strip() != "User Story":
        return
    description = str(item.get("Description") or "")
    if REVIEWER_GUIDANCE_MARKER in description:
        description = description.split(REVIEWER_GUIDANCE_MARKER, 1)[0]
    marker = "\n\nReviewer Guidance\n"
    if marker in description:
        description = description.split(marker, 1)[0]
    item["Description"] = description.rstrip()
    item["Reviewer Guidance"] = ""
    item.pop("reviewer_guidance", None)


def fit_gap_findings(
    description: str,
    fit_gap_status: str,
    feasibility: str | None = None,
) -> list[str]:
    """Column checks. The assessment and its reasoning stay off Description."""
    findings: list[str] = []
    text = description or ""
    if "Fit-Gap Assessment" in text or "Reasoning:" in text:
        findings.append(
            "User Story Description must be the As a / I need to / so that sentence"
        )
    status = (fit_gap_status or "").strip()
    if status not in FIT_GAP_CLASSIFICATIONS:
        findings.append("Fit Gap Status must be Fit or Gap")
    if feasibility is not None and feasibility.strip() not in FIT_GAP_FEASIBILITY:
        findings.append("Feasibility must be High, Medium, or Low")
    return findings


def _guidance_bullets(block: str) -> list[str]:
    return [
        line[2:].strip()
        for line in block.splitlines()
        if line.strip().startswith("- ")
    ]


def reviewer_guidance_findings(description: str) -> list[str]:
    """Per-story Reviewer Guidance is not allowed on User Story Description."""
    if _REVIEWER_GUIDANCE_RE.search(description or ""):
        return [
            "User Story Description must not include Reviewer Guidance; "
            "use the package-level Reviewer Guidance Summary before approval"
        ]
    if "\n\nReviewer Guidance\n" in (description or ""):
        return [
            "User Story Description must not include Reviewer Guidance; "
            "use the package-level Reviewer Guidance Summary before approval"
        ]
    return []


def reviewer_guidance_column_findings(column: str, description: str) -> list[str]:
    """Reviewer Guidance column stays empty on User Story rows."""
    del description  # package summary is not stored per row
    if (column or "").strip():
        return [
            "User Story Reviewer Guidance column must be empty; "
            "use the package-level Reviewer Guidance Summary before approval"
        ]
    return []

# Monotonic section order (rulebook ado_export_layout.row_order)
SECTION_RANK: dict[str, int] = {
    "Workshop": 0,
    "Epic": 1,
    "Feature": 2,
    "Test Case": 3,
    "User Story": 3,
    "Task": 4,
    "Issue": 5,
    "Risk": 6,
}

TEST_CASE_HEAD_RE = re.compile(
    r"^Transcript:\s*\S.+\n"
    r"Epic:\s*(?P<epic>\d+)\s*\|\s*\S.+\n"
    r"Feature:\s*(?P<feature>\d+)\s*\|\s*\S.+\n"
    r"Steps:\n"
    r"(?:\d+\.\s+\S.*\n?)+",
    re.MULTILINE,
)

# Transcript authoring does not create Epic/Feature rows; those IDs come from work-items JSON.
HIERARCHY_BEFORE_STORIES = frozenset({"Workshop"})

# ASCII hyphen bullets (Excel/ADO-friendly); do not use Unicode U+2022 (•).
AC_BULLET_PREFIX = "- "


DEFAULT_TITLE_BY_TYPE: dict[str, str] = {
    "Workshop": "Title 1",
    "Epic": "Title 1",
    "Feature": "Title 2",
    "User Story": "Title 3",
    "Test Case": "Title 3",
    "Task": "Title 3",
    "Issue": "Title 3",
    "Risk": "Title 3",
}

DEFAULT_TITLE_RESOLUTION: dict[str, list[str]] = {
    "Workshop": ["Title 1", "Title"],
    "Epic": ["Title 1", "Title"],
    "Feature": ["Title 2", "Title"],
    "User Story": ["Title 3", "Title"],
    "Test Case": ["Title 3", "Title"],
    "Task": ["Title 3", "Title"],
    "Issue": ["Title 3", "Title"],
    "Risk": ["Title 3", "Title"],
}


def headers_from_rulebook(rulebook: dict[str, Any]) -> list[str]:
    cols = (
        ((rulebook.get("columns") or {}).get("stories") or {}).get("order")
        or (rulebook.get("csv") or {}).get("column_order")
    )
    if not cols:
        raise ValueError("rulebook columns.stories.order / csv.column_order missing")
    return list(cols)


def title_column_for_type(rulebook: dict[str, Any], wit: str) -> str:
    mapping = ((rulebook.get("columns") or {}).get("stories") or {}).get(
        "title_by_work_item_type"
    ) or {}
    return str(mapping.get(wit) or DEFAULT_TITLE_BY_TYPE.get(wit) or "Title 3")


def _title_candidates(rulebook: dict[str, Any], wit: str) -> list[str]:
    reso = (rulebook.get("input") or {}).get("title_resolution") or {}
    by_type = reso.get("by_work_item_type") or {}
    default = list(reso.get("default") or ["Title 3", "Title", "Title 2", "Title 1"])
    return list(by_type.get(wit) or DEFAULT_TITLE_RESOLUTION.get(wit) or default)


def row_title(row: dict[str, str], rulebook: dict[str, Any] | None = None, wit: str | None = None) -> str:
    """First non-empty title for this work item type (Title 1/2/3 or legacy Title)."""
    rb = rulebook or {}
    kind = (wit or row.get("Work Item Type") or "").strip()
    for col in _title_candidates(rb, kind):
        val = (row.get(col) or "").strip()
        if val:
            return val
    return ""


def apply_title_columns(rulebook: dict[str, Any], row: dict[str, str]) -> dict[str, str]:
    """Copy a legacy `Title` (or first resolved title) into the type-specific Title 1/2/3 cell."""
    wit = (row.get("Work Item Type") or "").strip()
    dest = title_column_for_type(rulebook, wit)
    if dest and not (row.get(dest) or "").strip():
        title = row_title(row, rulebook, wit)
        if title:
            row[dest] = title
    return row


def apply_generation_defaults(rulebook: dict[str, Any], row: dict[str, str]) -> dict[str, str]:
    """Fill State default when the column exists and the cell is empty. Does not invent owners."""
    wit = (row.get("Work Item Type") or "").strip()
    state_spec = (rulebook.get("generation") or {}).get("state_field") or {}
    state_col = str(state_spec.get("column") or "State")
    defaults = state_spec.get("defaults") or {}
    if state_col in row and not (row.get(state_col) or "").strip():
        default = defaults.get(wit)
        if default:
            row[state_col] = str(default)
    apply_title_columns(rulebook, row)
    return row


def blank_row(headers: list[str]) -> dict[str, str]:
    return {h: "" for h in headers}


def ac_bullet_lines(ac: str) -> list[str]:
    return [ln.strip() for ln in ac.splitlines() if ln.strip().startswith(AC_BULLET_PREFIX)]


def acceptance_criteria_cell(*bullets: str) -> str:
    """One ASCII `- ` bullet per line (required when len(bullets) > 1)."""
    return "\n".join(f"{AC_BULLET_PREFIX}{b.strip()}" for b in bullets if b.strip())


def issue_description_cell(risk: str, impact: str, mitigation: str) -> str:
    return f"Risk: {risk.strip()}\nImpact: {impact.strip()}\nMitigation: {mitigation.strip()}"


# Characters that Excel (and some other spreadsheet tools) treat as a formula
# trigger when they are the first character of a CSV cell. A cell like
# "- Partner record is not created..." gets parsed as `-Partner` minus
# something and renders as `#NAME?` once opened in Excel. RFC4180 quoting
# alone does not prevent this -- Excel re-applies its own formula detection
# to the *unquoted* cell content after parsing the CSV. Prefixing such cells
# with a single space neutralizes the trigger while staying fully readable
# (the validator strips leading whitespace before checking the "- " bullet
# prefix, and ADO/plain-text consumers render the content unchanged).
EXCEL_FORMULA_TRIGGER_CHARS = ("=", "+", "-", "@")


def excel_safe_cell(value: str) -> str:
    """Prefix a cell value with a single space if it would be mis-parsed as
    an Excel formula (leading =, +, -, or @). No-op for empty/other values.
    """
    if value and value[0] in EXCEL_FORMULA_TRIGGER_CHARS:
        return f" {value}"
    return value


def write_csv(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
    """RFC4180 CSV with quoted fields that contain newlines or commas.

    Cell values are passed through `excel_safe_cell()` so that bullet lists
    (Acceptance Criteria `- ` bullets) and any other field beginning with a
    formula-trigger character do not render as `#NAME?` when opened in Excel.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    for row in rows:
        missing = set(headers) - set(row.keys())
        if missing:
            raise ValueError(f"row missing columns: {sorted(missing)}")
    safe_rows = [{k: excel_safe_cell(v) for k, v in row.items()} for row in rows]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=headers,
            lineterminator="\n",
            quoting=csv.QUOTE_MINIMAL,
        )
        writer.writeheader()
        writer.writerows(safe_rows)


def validate_structure(
    rulebook: dict[str, Any],
    rows: list[dict[str, str]],
    row_offset: int = 2,
) -> tuple[list[str], int]:
    """Return (findings, critical_count)."""
    findings: list[str] = []
    critical = 0

    layout = rulebook.get("ado_export_layout", {})
    us_area_default = (
        rulebook.get("required_fields", {})
        .get("User Story", {})
        .get("area_path_default", "optional")
    )

    types_seen: set[str] = set()
    prev_rank = -1
    story_count = 0
    saw_story = False
    saw_test_case = False
    epic_ids: set[str] = set()
    feature_ids: set[str] = set()
    cited_pairs: list[tuple[int, str, str]] = []

    for i, row in enumerate(rows):
        line = row_offset + i
        apply_generation_defaults(rulebook, row)
        wit = (row.get("Work Item Type") or "").strip()
        if not wit:
            findings.append(f"row {line}: missing Work Item Type")
            critical += 1
            continue

        rank = SECTION_RANK.get(wit, 99)
        if rank < prev_rank:
            findings.append(
                f"row {line}: {wit} is out of ADO section order "
                f"(expected Workshop → User Story → Task → Issue → Risk; Epic/Feature are catalog IDs, not new rows)"
            )
            critical += 1
        prev_rank = max(prev_rank, rank)

        if wit == "User Story":
            story_count += 1
            if not saw_story:
                saw_story = True
                if not HIERARCHY_BEFORE_STORIES.issubset(types_seen):
                    missing = sorted(HIERARCHY_BEFORE_STORIES - types_seen)
                    findings.append(
                        f"row {line}: first User Story before hierarchy rows present: missing {missing}"
                    )
                    critical += 1
            area = (row.get("Area Path") or "").strip()
            if us_area_default == "empty" and area:
                findings.append(
                    f"row {line}: User Story Area Path must be empty (ADO export convention)"
                )
                critical += 1
            ac = row.get("Acceptance Criteria") or ""
            if ac and "\u2022" in ac:
                findings.append(
                    f"row {line}: Acceptance Criteria must use ASCII '- ' bullets, not Unicode • (U+2022)"
                )
                critical += 1
            bullet_lines = ac_bullet_lines(ac)
            if ac and not bullet_lines:
                findings.append(
                    f"row {line}: Acceptance Criteria must use lines starting with '- ' (hyphen + space)"
                )
                critical += 1
            else:
                for ac_line in ac.splitlines():
                    if ac_line.count(AC_BULLET_PREFIX) > 1:
                        findings.append(
                            f"row {line}: Acceptance Criteria must use one '- ' bullet per line, not multiple on one line"
                        )
                        critical += 1
                        break
                if len(bullet_lines) >= 2 and len(ac.splitlines()) < 2:
                    findings.append(
                        f"row {line}: Acceptance Criteria must use one '- ' bullet per line, not a single line"
                    )
                    critical += 1
                seen_bullets: set[str] = set()
                for bullet in bullet_lines:
                    key = " ".join(bullet[len(AC_BULLET_PREFIX) :].lower().split())
                    if key in seen_bullets:
                        findings.append(
                            f"row {line}: Acceptance Criteria repeats the same outcome"
                        )
                        critical += 1
                        break
                    seen_bullets.add(key)

        if wit in ("Issue", "Risk"):
            ac = (row.get("Acceptance Criteria") or "").strip()
            if ac:
                findings.append(f"row {line}: {wit} must have empty Acceptance Criteria")
                critical += 1
            desc = row.get("Description") or ""
            for label in ("Risk:", "Impact:", "Mitigation:"):
                if label not in desc:
                    findings.append(f"row {line}: {wit} Description must include {label}")
                    critical += 1

        if wit == "Workshop":
            area = (row.get("Area Path") or "").strip()
            if layout.get("workshop_row") and not area:
                findings.append(f"row {line}: Workshop should include Area Path when known")
                # warning only — not critical
            annex = (row.get("Annexure ID1") or "").strip()
            if annex:
                findings.append(f"row {line}: Workshop must have empty Annexure ID1 (annexure belongs on Feature rows only)")
                critical += 1

        if wit == "Epic":
            epic_id = (row.get("ID") or "").strip()
            if epic_id:
                epic_ids.add(epic_id)
        if wit == "Feature":
            feature_id = (row.get("ID") or "").strip()
            if feature_id:
                feature_ids.add(feature_id)

        if wit == "Test Case":
            if not saw_test_case:
                saw_test_case = True
                if "Epic" not in types_seen or "Feature" not in types_seen:
                    findings.append(
                        f"row {line}: Test Case before Epic and Feature catalog rows"
                    )
                    critical += 1
            if (row.get("ID") or "").strip():
                findings.append(f"row {line}: Test Case ID must be blank")
                critical += 1
            desc = row.get("Description") or ""
            match = TEST_CASE_HEAD_RE.search(desc.strip())
            if not match:
                findings.append(
                    "row {line}: Test Case Description must be "
                    "Transcript / Epic: <id> | <title> / Feature: <id> | <title> / Steps".format(
                        line=line
                    )
                )
                critical += 1
            else:
                cited_pairs.append((line, match.group("epic"), match.group("feature")))
            ac = row.get("Acceptance Criteria") or ""
            if ac and "\u2022" in ac:
                findings.append(
                    f"row {line}: Acceptance Criteria must use ASCII '- ' bullets, not Unicode • (U+2022)"
                )
                critical += 1
            if not ac_bullet_lines(ac):
                findings.append(
                    f"row {line}: Test Case Acceptance Criteria must use lines starting with '- '"
                )
                critical += 1

        types_seen.add(wit)

    if story_count and "Workshop" not in types_seen:
        findings.append("file: at least one Workshop row required when User Stories are present")
        critical += 1

    if saw_test_case:
        for line, epic_id, feature_id in cited_pairs:
            if epic_id not in epic_ids:
                findings.append(
                    f"row {line}: Test Case Epic {epic_id} is not an Epic row ID in this file"
                )
                critical += 1
            if feature_id not in feature_ids:
                findings.append(
                    f"row {line}: Test Case Feature {feature_id} is not a Feature row ID in this file"
                )
                critical += 1

    return findings, critical


_GXP_DESCRIPTION_LINE = re.compile(
    r"(?im)^[ \t]*GxP Impact:[ \t]*(Yes|No|Need Clarification)[ \t]*$"
)
_USER_STORY_TYPE_DESCRIPTION_LINE = re.compile(r"(?im)^[ \t]*User Story Type:[ \t]*\S")
_USER_STORY_TYPES = {
    "Workflow",
    "Report",
    "Interface",
    "Conversion",
    "Customization/OOB",
    "Configuration",
}
_USER_STORY_TYPE_MESSAGE = (
    "User Story Type must be Workflow, Report, Interface, Conversion, "
    "Customization/OOB, or Configuration"
)


_UNCLASSIFIED_PREFIX = "Unclassified because"
_PENDING_PREFIX = "Pending question:"
_GXP_VALUES = {"Yes", "No", "Need Clarification"}


def _gxp_reason_says_why(value: str, reason: str) -> bool:
    if not reason or reason.startswith(_PENDING_PREFIX) or reason.startswith(_UNCLASSIFIED_PREFIX):
        return False
    if value == "Yes":
        if not reason.startswith("Yes because"):
            return False
        operator = (
            "the operator answered Yes" in reason
            and "The story " in reason
            and ("did not name" in reason or "does not name" in reason)
            and "Question:" in reason
        )
        classified = len(reason.split()) >= 8 and (
            "is used for" in reason or "Failure could" in reason
        )
        return operator or classified
    if value == "No":
        if not reason.startswith("No because"):
            return False
        operator = (
            "the operator answered No" in reason
            and "The story " in reason
            and ("did not name" in reason or "does not name" in reason)
            and "Question:" in reason
        )
        classified = len(reason.split()) >= 8 and (
            "is used for" in reason or "cited use" in reason or "control confirms" in reason
        )
        return operator or classified
    if value == "Need Clarification":
        return (
            reason.startswith("Need Clarification because")
            and "does not name" in reason
            and "Question:" in reason
            and "The story " in reason
        )
    return False


def gxp_impact_findings(
    work_item_type: str,
    value: str,
    description: str = "",
    reasoning: str = "",
) -> list[str]:
    """Shape only. Yes, No, or Need Clarification is a finished user-story value."""
    findings: list[str] = []
    text = (value or "").strip()
    reason = (reasoning or "").strip()
    if work_item_type == "User Story":
        if text not in _GXP_VALUES:
            findings.append("GxP Impact must be Yes, No, or Need Clarification")
        elif not _gxp_reason_says_why(text, reason):
            findings.append("GxP Reasoning must explain why the flag is Yes, No, or Need Clarification")
        if _GXP_DESCRIPTION_LINE.search(description or ""):
            findings.append("GxP Impact must stay in the GxP Impact column")
    else:
        if text:
            findings.append("GxP Impact must be empty")
        if reason:
            findings.append("GxP Reasoning must be empty")
    return findings


def user_story_type_findings(work_item_type: str, value: str, description: str = "") -> list[str]:
    """Shape only. The type on a User Story is chosen by user-story-type-classifier."""
    findings: list[str] = []
    text = (value or "").strip()
    if work_item_type == "User Story":
        if text not in _USER_STORY_TYPES:
            findings.append(_USER_STORY_TYPE_MESSAGE)
        if _USER_STORY_TYPE_DESCRIPTION_LINE.search(description or ""):
            findings.append("User Story Type must stay in the User Story Type column")
    elif text:
        findings.append("User Story Type must be empty")
    return findings


def validate_row_content(
    rulebook: dict[str, Any],
    rows: list[dict[str, str]],
    row_offset: int = 2,
) -> tuple[list[str], int]:
    """Field-level rules (narrative, AC presence)."""
    findings: list[str] = []
    critical = 0
    required_by_type = rulebook.get("required_fields", {})
    allowed_types = set(rulebook.get("work_item_types", {}).get("allowed", []))

    for i, row in enumerate(rows):
        line = row_offset + i
        apply_generation_defaults(rulebook, row)
        wit = (row.get("Work Item Type") or "").strip()
        if wit not in allowed_types:
            continue
        for col in required_by_type.get(wit, {}).get("required", []):
            if col == "workshop_governance_columns":
                continue
            if not (row.get(col) or "").strip():
                findings.append(f"row {line} ({wit}): required column '{col}' is empty")
                critical += 1
        if wit == "User Story":
            desc = row.get("Description") or ""
            if not USER_STORY_RE.search(description_without_fit_gap(desc)):
                findings.append(
                    f"row {line}: User Story Description must match "
                    "'As a <role>, I need to ..., so that ...'"
                )
                critical += 1
            for gap in fit_gap_findings(
                desc,
                row.get("Fit Gap Status") or "",
                row.get("Feasibility") or "",
            ):
                findings.append(f"row {line}: {gap}")
                critical += 1
            for gap in reviewer_guidance_findings(desc):
                findings.append(f"row {line}: {gap}")
                critical += 1
            for gap in reviewer_guidance_column_findings(row.get("Reviewer Guidance") or "", desc):
                findings.append(f"row {line}: {gap}")
                critical += 1
        for gap in gxp_impact_findings(
            wit,
            row.get("GxP Impact") or "",
            row.get("Description") or "",
            row.get("GxP Reasoning") or "",
        ):
            findings.append(f"row {line}: {gap}")
            critical += 1
        for gap in user_story_type_findings(wit, row.get("User Story Type") or "", row.get("Description") or ""):
            findings.append(f"row {line}: {gap}")
            critical += 1
    return findings, critical


def _argb(hex_color: str) -> str:
    raw = (hex_color or "").strip().lstrip("#")
    if len(raw) == 6:
        return "FF" + raw.upper()
    if len(raw) == 8:
        return raw.upper()
    return "FFFFFFFF"


def stories_sheet_name(rulebook: dict[str, Any], project_label: str | None = None) -> str:
    sheet = ((rulebook.get("workbook") or {}).get("sheets") or {}).get("stories") or {}
    spec = (rulebook.get("workbook") or {}).get("project_label") or {}
    placeholders = set(spec.get("placeholder_tokens") or ["<project-name>", ""])
    fallback = str(sheet.get("fallback_name") or spec.get("fallback") or "User Stories- Workshop")
    label = (project_label or "").strip()
    if not label or label in placeholders:
        name = fallback
    else:
        tmpl = str(sheet.get("name_template") or "{project_label} User Stories- Workshop")
        name = tmpl.format(project_label=label)
    max_len = int(sheet.get("max_name_length") or 31)
    cleaned = re.sub(r'[:\\/?*\[\]]', " ", name).strip() or fallback
    return cleaned[:max_len]


def write_xlsx(
    path: Path,
    headers: list[str],
    rows: list[dict[str, str]],
    rulebook: dict[str, Any] | None = None,
    project_label: str | None = None,
) -> None:
    """Public User Story workbook with rulebook styling. Requires openpyxl."""
    if Workbook is None:
        raise SystemExit("FAIL: openpyxl required (pip install openpyxl)")
    rb = rulebook or {}
    styling = (rb.get("workbook") or {}).get("styling") or {}
    sheet_style = ((styling.get("sheets") or {}).get("stories") or {})
    colors = styling.get("colors") or {}
    font_name = str(styling.get("font_family") or "Aptos Narrow")
    body_size = float(styling.get("body_font_size") or 9)
    header_size = float(styling.get("header_font_size") or body_size)
    header_bold = bool(styling.get("header_bold", False))
    header_height = float(styling.get("header_row_height") or 24)
    wrap = bool(styling.get("wrap_text", True))
    vertical = str(styling.get("vertical") or "top")
    widths = sheet_style.get("column_widths_by_header") or {}
    hidden = set(sheet_style.get("hidden_columns") or [])
    highlight = sheet_style.get("highlight") or {}
    highlight_type = str(highlight.get("when_work_item_type") or "Workshop")
    highlight_cols = set(highlight.get("fill_columns") or ["Work Item Type", "Title 1"])
    fill_key = str(highlight.get("fill") or "workshop_highlight")
    highlight_hex = str(colors.get(fill_key) or "FFFF00")
    auto_h = sheet_style.get("auto_row_height") or {}
    min_h = float(auto_h.get("min") or 15)
    max_h = float(auto_h.get("max") or 280)
    line_h = float(auto_h.get("line_height") or 12)

    body_font = Font(name=font_name, size=body_size, bold=False)
    header_font = Font(name=font_name, size=header_size, bold=header_bold)
    align = Alignment(wrap_text=wrap, vertical=vertical)
    workshop_fill = PatternFill("solid", fgColor=_argb(highlight_hex))

    wb = Workbook()
    ws = wb.active
    ws.title = stories_sheet_name(rb, project_label)

    for c, header in enumerate(headers, start=1):
        cell = ws.cell(1, c, header)
        cell.font = header_font
        cell.alignment = align
    ws.row_dimensions[1].height = header_height

    for r_i, row in enumerate(rows, start=2):
        apply_generation_defaults(rb, row)
        wit = (row.get("Work Item Type") or "").strip()
        longest = 1
        for c, header in enumerate(headers, start=1):
            value = excel_safe_cell(row.get(header) or "")
            cell = ws.cell(r_i, c, value)
            cell.font = body_font
            cell.alignment = align
            if wit == highlight_type and header in highlight_cols:
                cell.fill = workshop_fill
            if value:
                longest = max(longest, value.count("\n") + 1)
        ws.row_dimensions[r_i].height = min(max_h, max(min_h, longest * line_h))

    for c, header in enumerate(headers, start=1):
        letter = get_column_letter(c)
        if header in hidden:
            ws.column_dimensions[letter].hidden = True
            ws.column_dimensions[letter].width = float(widths.get(header) or 0)
        elif header in widths:
            ws.column_dimensions[letter].width = float(widths[header])

    freeze = ((rb.get("workbook") or {}).get("sheets") or {}).get("stories", {}).get("freeze_panes")
    if freeze:
        ws.freeze_panes = freeze

    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)

