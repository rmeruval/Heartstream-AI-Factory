#!/usr/bin/env python3
"""Question quality gate for operator clarification.

Collect findings, classify each as a business question or an operational
question, turn observations into stakeholder decisions, and show business
questions first. A missing Role or Domain is asked ahead of those business
questions. File, path, workbook, and overwrite questions are deferred while
a business question or a Role or Domain question is present.

This script does not write the Open DQ register, does not change blocking
flags, does not add condition ids, and does not call the Open DQ gate,
the intake-safety scan, or the output-path gate.

Mapping rules live in .cursor/templates/clarification-priority.md.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

# Display order is the priority model. Lower rank is asked first.
DISPLAY_ORDER = (
    "requirement_conflict",
    "source_conflict",
    "missing_decision",
    "scope_ambiguity",
    "approval_gap",
    "business_rule_gap",
    "exception_gap",
    "success_criteria_gap",
    "dependency_gap",
    "catalog_gap",
    "intake_safety",
    "output_selection",
    "input_selection",
    "other",
)

PRIORITY_NUMBER = {
    "requirement_conflict": 1,
    "source_conflict": 1,
    "missing_decision": 1,
    "scope_ambiguity": 1,
    "approval_gap": 2,
    "business_rule_gap": 2,
    "exception_gap": 2,
    "success_criteria_gap": 2,
    "dependency_gap": 2,
    "catalog_gap": 3,
    "intake_safety": 4,
    "output_selection": 5,
    "input_selection": 6,
    "other": 7,
}

# Existing condition ids only. Used when the question text has no stronger cue.
CONDITION_CATEGORY = {
    "transcript_mom_conflict": "source_conflict",
    "clarification_conflict": "requirement_conflict",
    "evaluation_conflict": "requirement_conflict",
    "scope_boundary": "scope_ambiguity",
    "uncited_term": "missing_decision",
    "oob_recipe_missing": "missing_decision",
    "requirement_gap": "missing_decision",
    "missing_exception_evidence": "exception_gap",
    "missing_catalog": "catalog_gap",
    "intake_safety": "intake_safety",
    "output_path_conflict": "output_selection",
    "missing_required_input": "input_selection",
    "missing_optional_input": "input_selection",
    "header_bind_mismatch": "input_selection",
    "missing_required_column": "input_selection",
    "ambiguous_parent_feature": "scope_ambiguity",
    "ambiguous_grouping": "scope_ambiguity",
    "missing_application": "missing_decision",
    "precondition_uncited": "business_rule_gap",
    "e2e_below_floor": "success_criteria_gap",
    "e2e_depth_thin": "success_criteria_gap",
    "ac_uncovered": "success_criteria_gap",
    "mom_silent": "other",
    "step_owner_silent": "other",
    "test_data_silent": "other",
    "ado_push_failed": "other",
    "method_assumption": "other",
    "fit_gap_clarification": "other",
    "human_package_approval": "approval_gap",
    "human_ado_push_scope": "approval_gap",
    "human_execution_upload": "approval_gap",
    "unresolved_ado_link": "input_selection",
}

# Promoted notes use an existing condition as a label. The register is not written.
MAPPED_CONDITION = {
    "requirement_conflict": "clarification_conflict",
    "source_conflict": "transcript_mom_conflict",
    "missing_decision": "uncited_term",
    "scope_ambiguity": "scope_boundary",
    "approval_gap": "uncited_term",
    "business_rule_gap": "uncited_term",
    "exception_gap": "missing_exception_evidence",
    "success_criteria_gap": "scope_boundary",
    "dependency_gap": "uncited_term",
    "catalog_gap": "missing_catalog",
    "intake_safety": "intake_safety",
    "output_selection": "output_path_conflict",
    "input_selection": "missing_required_input",
    "other": "",
}

PROMOTED_CATEGORIES = frozenset(
    {
        "requirement_conflict",
        "source_conflict",
        "missing_decision",
        "scope_ambiguity",
        "approval_gap",
        "business_rule_gap",
        "exception_gap",
        "success_criteria_gap",
        "dependency_gap",
    }
)

TRACKED_CATEGORIES = (
    "source_conflict",
    "approval_gap",
    "scope_ambiguity",
    "business_rule_gap",
    "exception_gap",
    "missing_decision",
)

BUSINESS_RATIO_TARGET = 0.80
VIEWPOINT_SCOPES = frozenset({"role", "domain", "both"})

NOTE_LIST_KEYS = frozenset(
    {
        "open_dq",
        "open_questions",
        "clarification",
        "assumptions",
        "unresolved",
        "gaps",
        "open_gaps",
        "scope_gaps",
        "questions",
    }
)

REJECTED_RE = re.compile(
    r"\bwhich\b.{0,50}\b(transcript|attachment|file|prerequisite|pre-?read|workbook|requirement)\b"
    r".{0,40}\b(prioriti[sz]e|use[ds]?|take)\b"
    r"|\bwhat should i prioriti[sz]e\b"
    r"|\bwhich requirement should i take\b",
    re.IGNORECASE,
)
OPERATIONAL_RE = re.compile(
    r"\bwhich\b.{0,40}\b(file|prerequisite|pre-?read|workbook|attachment|path|excel|csv)\b"
    r"|\bchoose new\b|\boverwrite\b|\balready exists\b"
    r"|\bredact\b|\bintake-safety\b|\bcard-number\b",
    re.IGNORECASE,
)
CATALOG_RE = re.compile(r"\bSOW\.json\b|\bcatalog is missing\b|\bno rows\b", re.IGNORECASE)
APPROVAL_RE = re.compile(
    r"\b(approval workflow|approval hierarchy|approval process|approval order|approver|who can approve|who approves|is an approver)\b",
    re.IGNORECASE,
)
EXCEPTION_RE = re.compile(
    r"\b(validation fails|failed validation|rejection path|exception path|failure path|what happens when)\b",
    re.IGNORECASE,
)
SUCCESS_RE = re.compile(
    r"\b(success criterion|success criteria|success measure)\b",
    re.IGNORECASE,
)
DEPENDENCY_RE = re.compile(
    r"\b(dependency|depends on|blocked by|upstream of|downstream of)\b",
    re.IGNORECASE,
)
RULE_RE = re.compile(
    r"\b(business rule|not stated as a rule|rule is not|rule undefined|what rule)\b",
    re.IGNORECASE,
)
SCOPE_RE = re.compile(
    r"\b(in scope|out of scope|scope boundary|versus|vs\.?|asset library|repository)\b",
    re.IGNORECASE,
)
DECISION_RE = re.compile(
    r"\b(undecided|not defined|remains open|not settled|is a guess|not a confirmed|missing decision|do not invent)\b",
    re.IGNORECASE,
)
VERSUS_RE = re.compile(
    r"([A-Z][A-Za-z0-9]*)\s+(?:vs\.?|versus)\s+([A-Z][A-Za-z0-9]*(?:\s+\d+)?)"
)
REPOSITORY_RE = re.compile(
    r"\b(repository|content management|asset library|where .+ stored|platform)\b",
    re.IGNORECASE,
)
NEGATED_CONFLICT_RE = re.compile(
    r"\b(no|not a|not an|without an?)\s+(explicit\s+)?(minutes[- ]versus[- ]transcript\s+)?disagre",
    re.IGNORECASE,
)
POSITIVE_CONFLICT_RE = re.compile(
    r"\b(the disagreement is|explicit disagreement is open|do not resolve|disagre\w*|contradict\w*|which source should govern)\b",
    re.IGNORECASE,
)


class Finding:
    """One collected clarification finding. Classification happens later."""

    def __init__(
        self,
        *,
        id: str,
        text: str,
        topic: str,
        origin: str,
        source_path: str,
        condition: str = "",
        blocking: bool | None = None,
        question: str = "",
        status: str = "open",
        source_locator: str = "",
        scope: str = "",
    ) -> None:
        self.id = id
        self.text = text
        self.topic = topic or text
        self.origin = origin
        self.source_path = source_path
        self.condition = condition
        self.blocking = blocking
        self.question = question
        self.status = status
        self.source_locator = source_locator
        self.scope = scope

    def to_row(self, category: str, question: str, promoted: bool) -> dict[str, Any]:
        return {
            "id": self.id,
            "question": question,
            "category": category,
            "priority": PRIORITY_NUMBER.get(category, 7),
            "origin": self.origin,
            "promoted": promoted,
            "condition": self.condition,
            "mapped_condition": MAPPED_CONDITION.get(category, ""),
            "blocking": self.blocking,
            "source_path": self.source_path,
            "source_locator": self.source_locator,
            "scope": self.scope,
        }


def has_conflict(text: str) -> bool:
    """True when the text states a disagreement. A denied disagreement does not count."""
    if re.search(r"\b(the disagreement is|explicit disagreement is open|do not resolve)\b", text, re.I):
        return True
    if NEGATED_CONFLICT_RE.search(text):
        return False
    return bool(POSITIVE_CONFLICT_RE.search(text))


def classify(text: str, condition: str = "") -> str:
    """Map existing condition ids and question text onto the priority model."""
    if condition == "human_ado_push_scope":
        return "approval_gap"
    if OPERATIONAL_RE.search(text):
        if re.search(r"\b(redact|intake-safety|card-number)\b", text, re.I):
            return "intake_safety"
        if re.search(r"\b(overwrite|choose new|already exists)\b", text, re.I):
            return "output_selection"
        return "input_selection"
    if CATALOG_RE.search(text) or condition == "missing_catalog":
        if condition == "missing_catalog" or CATALOG_RE.search(text):
            if "SOW.json" in text or condition == "missing_catalog":
                return "catalog_gap"
    if has_conflict(text) or condition == "transcript_mom_conflict":
        if condition in ("clarification_conflict", "evaluation_conflict") and not has_conflict(text):
            return "requirement_conflict"
        if re.search(r"\b(transcript|minutes|mom)\b", text, re.I) or condition == "transcript_mom_conflict":
            return "source_conflict"
        return "requirement_conflict"
    if APPROVAL_RE.search(text):
        return "approval_gap"
    if EXCEPTION_RE.search(text) or condition == "missing_exception_evidence":
        return "exception_gap"
    if SUCCESS_RE.search(text):
        return "success_criteria_gap"
    if DEPENDENCY_RE.search(text):
        return "dependency_gap"
    if RULE_RE.search(text):
        return "business_rule_gap"
    scope_text = re.sub(r"minutes[- ]versus[- ]transcript", " ", text, flags=re.I)
    if SCOPE_RE.search(scope_text) or condition == "scope_boundary":
        return "scope_ambiguity"
    if DECISION_RE.search(text):
        return "missing_decision"
    if condition in ("clarification_conflict", "evaluation_conflict"):
        return "requirement_conflict"
    return CONDITION_CATEGORY.get(condition, "other")


def first_sentence(text: str) -> str:
    cleaned = re.sub(r"^Do not invent[^.]*\.\s*", "", text.strip(), flags=re.I)
    return re.split(r"(?<=[.])\s", cleaned, maxsplit=1)[0].strip()


def embed_topic(topic: str) -> str:
    short = first_sentence(topic)
    short = re.sub(r"\s+(?:versus|vs\.?)\s+.*$", "", short, flags=re.I).strip(" .")
    short = re.sub(r"^(the|a|an)\s+", "", short, flags=re.I)
    if not short:
        return "this decision"
    if short.isupper():
        return short
    return short[0].lower() + short[1:]


def approval_question(text: str) -> str:
    authority = re.search(
        r"The transcript specifies (\w+) approval while the meeting minutes specify (\w+) approval",
        text,
    )
    if authority:
        return (
            f"The transcript specifies {authority.group(1)} approval while the meeting minutes "
            f"specify {authority.group(2)} approval. Which approval authority should govern the workflow?"
        )
    named = re.search(r"whether\s+(.+?)\s+is an approver", text, re.I)
    if named:
        who = named.group(1).strip()
        return f"Who is authorized to approve, and is {who} an approver?"
    subject = re.search(
        r"\b(?:the|a|an)\s+([A-Za-z]+)\s+approval\s+(?:workflow|hierarchy|process|order)\b",
        text,
        re.I,
    )
    if subject:
        word = subject.group(1)
        if word.lower().endswith("ing") or word.lower().endswith("s"):
            label = word.lower()
        else:
            label = word.lower() + "s"
        return f"Who is authorized to approve {label} and in what order?"
    return "Who is authorized to approve, and in what order?"


def scope_question(text: str, topic: str) -> str:
    match = VERSUS_RE.search(text) or VERSUS_RE.search(topic)
    if match and REPOSITORY_RE.search(text + " " + topic):
        return f"Should {match.group(1)} or {match.group(2)} be treated as the system of record?"
    if match:
        return f"Should {match.group(1)} or {match.group(2)} be treated as in scope?"
    subject = embed_topic(topic)
    if re.fullmatch(r"markets?", subject, re.I):
        return "Which markets are in scope?"
    return f"Is {subject} in scope?"


def rule_question(text: str) -> str:
    if re.search(r"\bregional\b", text, re.I) and re.search(r"\bsend", text, re.I):
        return "What business rule governs regional sending restrictions?"
    sentence = first_sentence(text)
    sentence = re.sub(
        r"\s+was asked and not stated as a rule.*$",
        "",
        sentence,
        flags=re.I,
    )
    sentence = re.sub(r"^(a|an|the)\s+", "", sentence, flags=re.I).strip(" .")
    topic = sentence or "this behavior"
    return f"What business rule governs the {topic[0].lower() + topic[1:] if topic else topic}?"


def conflict_question(text: str, topic: str) -> str:
    authority = re.search(
        r"The transcript specifies (\w+) approval while the meeting minutes specify (\w+) approval",
        text,
    )
    if authority:
        return (
            f"The transcript specifies {authority.group(1)} approval while the meeting minutes "
            f"specify {authority.group(2)} approval. Which approval authority should govern the workflow?"
        )
    sources: list[str] = []
    if re.search(r"\btranscript\b", text, re.I):
        sources.append("the transcript")
    if re.search(r"\b(minutes|mom)\b", text, re.I):
        sources.append("the minutes")
    if re.search(r"\bpre-?read\b", text, re.I):
        sources.append("the pre-read")
    rollout = re.search(
        r"([A-Za-z][A-Za-z ]+?)\s+timing\s+versus\s+.+\brollout\b",
        topic,
        re.I,
    )
    if rollout:
        subject = rollout.group(1).strip()
        subject = subject[0].lower() + subject[1:] + " rollout"
    else:
        subject = embed_topic(topic)
    release = ""
    if re.search(r"\b(rollout|first release|future-state|future state)\b", text, re.I):
        release = " the first release scope"
    if len(sources) >= 2:
        return (
            f"{sources[0].capitalize()} and {sources[1]} disagree on {subject}. "
            f"Which source should govern{release}?"
        )
    return f"The sources disagree on {subject}. Which source should govern{release}?"


def decision_question(text: str) -> str:
    sentence = first_sentence(text)
    sentence = re.sub(
        r"\s+is (a guess|undecided|not defined|not settled|not a confirmed).*$",
        "",
        sentence,
        flags=re.I,
    )
    sentence = re.sub(r"^(the|a|an)\s+", "", sentence, flags=re.I).strip(" .")
    if not sentence:
        sentence = "this decision"
    else:
        sentence = sentence[0].lower() + sentence[1:]
    return f"What decision is required for {sentence}?"


def question_for(category: str, finding: Finding) -> str:
    """Turn a note into a stakeholder question. Register rows keep their question."""
    if finding.question.strip() and finding.origin == "register":
        return finding.question.strip()
    text = finding.text
    topic = finding.topic
    if category == "approval_gap":
        return approval_question(text)
    if category == "scope_ambiguity":
        return scope_question(text, topic)
    if category == "business_rule_gap":
        return rule_question(text)
    if category in ("source_conflict", "requirement_conflict"):
        return conflict_question(text, topic)
    if category == "exception_gap":
        if re.search(r"\bcampaign\b", text, re.I) and re.search(r"\bvalidation\b", text, re.I):
            return "What should happen when campaign validation fails?"
        if re.search(r"\bvalidation\b", text, re.I):
            return "What should happen when validation fails?"
        return f"What should happen when {embed_topic(topic)} fails?"
    if category == "success_criteria_gap":
        return f"What success criterion applies to {embed_topic(topic)}?"
    if category == "dependency_gap":
        return f"What dependency must be settled for {embed_topic(topic)}?"
    if category == "missing_decision":
        return decision_question(text)
    if finding.question.strip():
        return finding.question.strip()
    return first_sentence(text)


def _finding_from_obj(item: Any, origin: str, source_path: str) -> Finding | None:
    if isinstance(item, str):
        text = item.strip()
        if len(text) < 20:
            return None
        return Finding(id="", text=text, topic=text, origin=origin, source_path=source_path)
    if not isinstance(item, dict):
        return None
    text = str(
        item.get("statement")
        or item.get("question")
        or item.get("missing_point")
        or item.get("note")
        or ""
    ).strip()
    topic = str(item.get("topic") or item.get("capability") or text).strip()
    question = str(item.get("question") or "").strip()
    if question and question.lower() in ("question", "blank"):
        question = ""
    if not text and question:
        text = question
    if len(text) < 20 and len(question) < 20:
        return None
    return Finding(
        id=str(item.get("id") or "").strip(),
        text=text or question,
        topic=topic or text or question,
        origin=origin,
        source_path=str(item.get("source_path") or source_path),
        condition=str(item.get("condition") or ""),
        blocking=item.get("blocking") if isinstance(item.get("blocking"), bool) else None,
        question=question if origin == "register" else "",
        status=str(item.get("status") or "open"),
        source_locator=str(item.get("source_locator") or item.get("mom_locator") or ""),
        scope=str(item.get("scope") or ""),
    )


def _from_lists(payload: Any, origin: str, source_path: str) -> list[Finding]:
    found: list[Finding] = []

    def take(value: Any) -> None:
        if isinstance(value, list):
            for item in value:
                row = _finding_from_obj(item, origin, source_path)
                if row is not None:
                    found.append(row)
        elif isinstance(value, dict):
            row = _finding_from_obj(value, origin, source_path)
            if row is not None:
                found.append(row)

    if isinstance(payload, dict):
        for key, value in payload.items():
            if str(key).lower() in NOTE_LIST_KEYS:
                take(value)
            elif isinstance(value, dict):
                for inner_key, inner_value in value.items():
                    if str(inner_key).lower() in NOTE_LIST_KEYS:
                        take(inner_value)
    elif isinstance(payload, list):
        take(payload)
    return found


def load_register(path: Path) -> list[Finding]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list):
        raise ValueError(f"register has no items list: {path}")
    findings: list[Finding] = []
    for item in items:
        row = _finding_from_obj(item, "register", str(path))
        if row is None:
            continue
        row.question = str(item.get("question") or row.text)
        row.text = row.question
        row.topic = row.question
        if row.status != "open":
            continue
        findings.append(row)
    return findings


def _markdown_findings(text: str, origin: str, source_path: str) -> list[Finding]:
    findings: list[Finding] = []
    for line in text.splitlines():
        stripped = line.strip()
        bold = re.match(r"^\*\*(DQ-[A-Za-z0-9-]+)\.\*\*\s*(.+)$", stripped)
        bullet = re.match(r"^[-*]\s+\*\*(DQ-[A-Za-z0-9-]+)\.\*\*\s*(.+)$", stripped)
        matched = bold or bullet
        if matched:
            findings.append(
                Finding(
                    id=matched.group(1),
                    text=matched.group(2).strip(),
                    topic=matched.group(2).strip(),
                    origin=origin,
                    source_path=source_path,
                )
            )
            continue
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 2 or not cells[0].startswith("DQ-"):
            continue
        topic = cells[1]
        disposition = cells[-1]
        findings.append(
            Finding(
                id=cells[0],
                text=f"{topic}\n{disposition}",
                topic=topic,
                origin=origin,
                source_path=source_path,
                source_locator=disposition[:240],
            )
        )
    return findings


def load_note_file(path: Path, origin: str) -> list[Finding]:
    if path.suffix.lower() == ".json":
        return _from_lists(json.loads(path.read_text(encoding="utf-8")), origin, str(path))
    return _markdown_findings(path.read_text(encoding="utf-8"), origin, str(path))


def note_paths(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    if not path.is_dir():
        return []
    selected: list[Path] = []
    for candidate in sorted(path.rglob("*")):
        if not candidate.is_file():
            continue
        name = candidate.name.lower()
        if name.endswith("-notes.json") or "cited-facts" in name or name.endswith("-extraction.md"):
            selected.append(candidate)
    return selected


def load_sources(paths: list[Path], origin: str) -> list[Finding]:
    findings: list[Finding] = []
    for path in paths:
        for note_path in note_paths(path):
            findings.extend(load_note_file(note_path, origin))
    return findings


def question_rejected(text: str) -> bool:
    """Drop generic, procedural, file-selection, and prioritization questions."""
    return bool(REJECTED_RE.search(text or ""))


def lane_for(category: str, question: str) -> str:
    """Operational when the question can be answered without the workshop."""
    if OPERATIONAL_RE.search(question) or PRIORITY_NUMBER.get(category, 7) >= 3:
        return "operational"
    return "business"


def is_operator_viewpoint(condition: str, scope: str) -> bool:
    """Role or Domain is an operator input. Scope identifies the row."""
    return condition == "missing_required_input" and scope.strip().lower() in VIEWPOINT_SCOPES


def quality_metrics(questions: list[dict[str, Any]], primary: list[dict[str, Any]]) -> dict[str, Any]:
    measured = [row for row in primary if not row.get("operator_viewpoint")]
    business_primary = sum(1 for row in measured if row["lane"] == "business")
    total_measured = len(measured)
    if total_measured:
        ratio = business_primary / total_measured
    elif primary and all(row.get("operator_viewpoint") for row in primary):
        ratio = 1.0
    else:
        ratio = 0.0
    tracked = {
        category: sum(1 for row in questions if row["category"] == category)
        for category in TRACKED_CATEGORIES
    }
    return {
        "business_question_count": sum(1 for row in questions if row["lane"] == "business"),
        "operational_question_count": sum(1 for row in questions if row["lane"] == "operational"),
        "total_questions": len(questions),
        "primary_question_count": len(primary),
        "business_question_ratio": round(ratio, 4),
        "target": BUSINESS_RATIO_TARGET,
        "target_met": ratio >= BUSINESS_RATIO_TARGET,
        "tracked": tracked,
    }


def _similar(left: str, right: str) -> bool:
    stop = {
        "the",
        "and",
        "or",
        "for",
        "what",
        "which",
        "should",
        "who",
        "can",
        "this",
        "that",
        "with",
        "from",
        "when",
        "does",
        "into",
    }

    def tokens(value: str) -> set[str]:
        return {
            token
            for token in re.findall(r"[a-z0-9]+", value.lower())
            if token not in stop and len(token) > 2
        }

    left_tokens = tokens(left)
    right_tokens = tokens(right)
    if not left_tokens or not right_tokens:
        return False
    union = left_tokens | right_tokens
    return len(left_tokens & right_tokens) / len(union) >= 0.72


def reconcile(
    register: list[Finding],
    notes: list[Finding],
    extraction: list[Finding],
    knowledge_base: list[Finding],
) -> dict[str, Any]:
    """Collect every finding, then classify, promote, and sort."""
    collected = [*register, *notes, *extraction, *knowledge_base]
    collected_count = len(collected)

    rows: list[dict[str, Any]] = []
    for finding in collected:
        category = classify(finding.text, finding.condition)
        if finding.origin == "register":
            question = finding.question.strip() or question_for(category, finding)
            if question_rejected(question) or question_rejected(finding.text):
                continue
            row = finding.to_row(category, question, promoted=False)
            row["lane"] = lane_for(category, question)
            row["operator_viewpoint"] = is_operator_viewpoint(row["condition"], row.get("scope") or "")
            rows.append(row)
            continue
        if category not in PROMOTED_CATEGORIES or not finding.id:
            continue
        question = question_for(category, finding)
        if question_rejected(question) or question_rejected(finding.text):
            continue
        if len(question) < 12:
            continue
        row = finding.to_row(category, question, promoted=True)
        row["blocking"] = None
        row["lane"] = lane_for(category, question)
        row["operator_viewpoint"] = False
        rows.append(row)

    deduped: list[dict[str, Any]] = []
    for row in rows:
        if any(_similar(row["question"], kept["question"]) for kept in deduped):
            continue
        deduped.append(row)

    ordered = sorted(
        enumerate(deduped),
        key=lambda pair: (DISPLAY_ORDER.index(pair[1]["category"]), pair[0]),
    )
    questions = [row for _, row in ordered]
    # Fit-gap questions stay on the story section. GxP questions are asked by
    # scripts/gxp_impact_gate.py after the stories exist. Neither is this message.
    hidden = {"fit_gap_clarification", "gxp_impact_decision"}
    visible = [row for row in questions if row.get("condition") not in hidden]
    viewpoint = [row for row in visible if row.get("operator_viewpoint")]
    business = [row for row in visible if row["lane"] == "business"]
    operational = [
        row
        for row in visible
        if row["lane"] == "operational" and not row.get("operator_viewpoint")
    ]
    if viewpoint or business:
        primary = viewpoint + business
        deferred = operational
    else:
        primary = operational
        deferred = []
    return {
        "ordered_after_collection": True,
        "collected_count": collected_count,
        "source_counts": {
            "register": len(register),
            "notes": len(notes),
            "extraction": len(extraction),
            "knowledge_base": len(knowledge_base),
        },
        "questions": questions,
        "primary_questions": primary,
        "deferred_questions": deferred,
        "metrics": quality_metrics(questions, primary),
    }


def render_message(
    primary: list[dict[str, Any]],
    deferred: list[dict[str, Any]],
    blocked: bool,
) -> str:
    lines = [f"- {row['id']} {row['question']}" for row in primary]
    if not lines:
        lines = ["- (none)"]
    body = "Open Questions:\n" + "\n".join(lines)
    if deferred:
        body += (
            "\n\nAdditional run mechanics exist and will be presented "
            "after business clarification is resolved."
        )
    if not blocked:
        return body + "\n"
    return "BLOCKED\n\n" + body + "\n\nAction Required:\nAnswer or waive the listed DQs.\n"


def build_payload(
    *,
    register_path: Path | None,
    note_paths_in: list[Path],
    extraction_paths: list[Path],
    knowledge_base_paths: list[Path],
    blocked: bool,
) -> dict[str, Any]:
    register = load_register(register_path) if register_path else []
    notes = load_sources(note_paths_in, "notes")
    extraction = load_sources(extraction_paths, "extraction")
    knowledge_base = load_sources(knowledge_base_paths, "knowledge_base")
    result = reconcile(register, notes, extraction, knowledge_base)
    result["message"] = render_message(
        result["primary_questions"],
        result["deferred_questions"],
        blocked,
    )
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Order clarification questions. Does not write the register.")
    parser.add_argument("--register", type=Path)
    parser.add_argument("--notes", action="append", default=[], type=Path)
    parser.add_argument("--extraction", action="append", default=[], type=Path)
    parser.add_argument("--knowledge-base", action="append", default=[], type=Path)
    parser.add_argument("--blocked", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)

    if args.register is not None and not args.register.is_file():
        print(f"register not found: {args.register}", file=sys.stderr)
        return 1
    try:
        payload = build_payload(
            register_path=args.register,
            note_paths_in=args.notes,
            extraction_paths=args.extraction,
            knowledge_base_paths=args.knowledge_base,
            blocked=args.blocked,
        )
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    text = json.dumps(payload, indent=2) if args.json else payload["message"]
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    print(text, end="" if text.endswith("\n") else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
