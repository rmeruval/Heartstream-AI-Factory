#!/usr/bin/env python3
"""Unified business fact model and source reconciliation.

Read the transcript, minutes, pre-read, knowledge base, and prerequisite
text together. Emit stakeholder decisions for conflicts and missing
decisions. Exit 2 while a blocking business clarification is unresolved.

A current-versus-future pair becomes a DQ only when both polarity spans
share a contiguous decision phrase. Keyword overlap, noun fragments, and
an incidental "depends on" or "success measure" stay in analysis_evidence.
They do not become blocking questions.

Affirmative claims are compared across sources even when neither source
says the decision is open. Different approval authorities, asset systems,
release-1 channels, customer-matching rules, or process owners become
blocking questions. The question quality gate still drops generic file
and prioritization questions.

Does not write the Open DQ register, does not change blocking on register
rows, and does not call the Open DQ gate, the intake-safety scan, or the
output-path gate. Question order stays with scripts/clarification_priority.py.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

_PRIORITY_PATH = Path(__file__).with_name("clarification_priority.py")
_spec = importlib.util.spec_from_file_location("clarification_priority", _PRIORITY_PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"cannot load {_PRIORITY_PATH}")
priority = importlib.util.module_from_spec(_spec)
sys.modules["clarification_priority"] = priority
_spec.loader.exec_module(priority)

FACT_BUCKETS = (
    "actors",
    "decisions",
    "business_rules",
    "scope_statements",
    "approvals",
    "repositories",
    "dependencies",
    "notifications",
    "success_criteria",
    "validation_rules",
    "exception_paths",
    "reporting_requirements",
)

ALWAYS_BLOCKING = frozenset(
    {
        "source_conflict",
        "requirement_conflict",
        "missing_decision",
        "scope_ambiguity",
        "approval_gap",
        "business_rule_gap",
    }
)
CONDITIONAL_BLOCKING = frozenset(
    {
        "exception_gap",
        "success_criteria_gap",
        "dependency_gap",
    }
)

CONDITION_FOR = {
    "source_conflict": "transcript_mom_conflict",
    "requirement_conflict": "clarification_conflict",
    "missing_decision": "uncited_term",
    "scope_ambiguity": "scope_boundary",
    "approval_gap": "uncited_term",
    "business_rule_gap": "uncited_term",
    "exception_gap": "missing_exception_evidence",
    "success_criteria_gap": "scope_boundary",
    "dependency_gap": "uncited_term",
}

BUCKET_FOR = {
    "source_conflict": "decisions",
    "requirement_conflict": "decisions",
    "missing_decision": "decisions",
    "scope_ambiguity": "scope_statements",
    "approval_gap": "approvals",
    "business_rule_gap": "business_rules",
    "exception_gap": "exception_paths",
    "success_criteria_gap": "success_criteria",
    "dependency_gap": "dependencies",
}

STOP = {
    "about",
    "after",
    "already",
    "also",
    "been",
    "being",
    "capabilities",
    "capability",
    "channel",
    "channels",
    "confirmed",
    "current",
    "currently",
    "future",
    "have",
    "into",
    "minutes",
    "repository",
    "said",
    "says",
    "should",
    "state",
    "that",
    "their",
    "there",
    "these",
    "this",
    "today",
    "transcript",
    "were",
    "which",
    "will",
    "with",
    "would",
}
# Overlap that is only these words is a noun fragment, not a decision subject.
FRAGMENT_WORDS = {
    "agreed",
    "capture",
    "define",
    "defined",
    "follow",
    "following",
    "must",
    "multiple",
    "okay",
    "process",
    "processes",
    "within",
    "workflow",
}
DISCOURSE = {
    "alright",
    "i",
    "ok",
    "okay",
    "right",
    "so",
    "thank",
    "thanks",
    "we",
    "well",
    "yeah",
    "yes",
    "you",
}
UNRESOLVED_RE = re.compile(
    r"\b(not defined|not identified|undecided|not stated|not settled|remains open|is a guess|do not invent|missing decision)\b",
    re.I,
)
DECISION_MARK_RE = re.compile(
    r"\b(the disagreement is|not defined|undecided|not stated as a rule|do not invent|is a guess|remains open|not settled|versus|vs\.)\b",
    re.I,
)

AUTHORITY_RE = re.compile(
    r"\b(managers?|directors?|supervisors?|vice president|vp)\b",
    re.I,
)
CURRENT_RE = re.compile(r"\b(already|today|current|currently|in use|existing)\b", re.I)
FUTURE_RE = re.compile(r"\b(future-state|future state|later phase|not today|not happening today)\b", re.I)
REPO_RE = re.compile(
    r"\b([A-Z][A-Za-z0-9]+(?:\s+\d+)?)\s+is the repository\b"
)
SYSTEM_LABELS = (
    (re.compile(r"\bmediavalet\b", re.I), "MediaValet"),
    (re.compile(r"\b(?:dynamics\s*365|d365)\b", re.I), "Dynamics 365"),
    (re.compile(r"\bsharepoint\b", re.I), "SharePoint"),
)
ASSET_CUE_RE = re.compile(
    r"\b(repository|asset source|assets|source of truth|system of record|content store|approved assets)\b",
    re.I,
)
RELEASE_SCOPE_RE = re.compile(r"\b(release\s*1|first release|in scope)\b", re.I)
CHANNEL_LABELS = (
    (re.compile(r"email[- ]only|only email", re.I), "email-only"),
    (re.compile(r"\bwhatsapp\b", re.I), "WhatsApp"),
    (re.compile(r"\bsocial media\b|\bsocial\b", re.I), "social"),
    (re.compile(r"\bsms\b", re.I), "SMS"),
)
EXCLUSIVE_CHANNELS = frozenset({"WhatsApp", "social", "SMS"})
MATCH_RULE_RE = re.compile(
    r"\bmatch(?:es|ed|ing)? (?:customers?|accounts?) (?:on|by|using) ([^.\n]{3,60})",
    re.I,
)
OWNER_RULE_RE = re.compile(
    r"\baccount owner(?:ship)? is ([^.\n]{3,40})",
    re.I,
)
PROCESS_OWNER_RE = re.compile(
    r"\b(lead assignment|campaign send|content approval|asset publish|account ownership)\b"
    r".{0,60}\b(?:owned by|assigned to|routes to|handled by)\s+([A-Za-z][A-Za-z ]{2,40})",
    re.I,
)
DEPENDS_RE = re.compile(
    r"\b(invent|acceptance criteria|scope depends|would have to|story would|depends on the answer)\b",
    re.I,
)
ROLE_LABEL = {
    "transcript": "the transcript",
    "mom": "the minutes",
    "preread": "the pre-read",
    "knowledge_base": "the knowledge base",
    "prerequisite": "the prerequisite",
    "notes": "the notes",
}


class Fact:
    def __init__(
        self,
        *,
        bucket: str,
        topic: str,
        statement: str,
        polarity: str,
        source_role: str,
        source_path: str,
        source_locator: str,
        category: str = "",
    ) -> None:
        self.bucket = bucket
        self.topic = topic
        self.statement = statement
        self.polarity = polarity
        self.source_role = source_role
        self.source_path = source_path
        self.source_locator = source_locator
        self.category = category


def _tokens(text: str) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z][a-z0-9]+", text.lower())
        if token not in STOP and len(token) > 3
    }


def _topic_label(shared: set[str], fallback: str, anchor: str = "") -> str:
    """Keep the phrase in the order the first source wrote it."""
    if not shared:
        return fallback.strip() or "this decision"
    if anchor:
        lower = anchor.lower()
        placed = sorted(
            ((lower.find(token), token) for token in shared if lower.find(token) >= 0),
            key=lambda item: item[0],
        )
        if placed:
            return " ".join(token for _, token in placed[:4])
    return " ".join(sorted(shared)[:3])


def _lines(text: str) -> list[tuple[int, str]]:
    rows: list[tuple[int, str]] = []
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if len(line) >= 20:
            rows.append((number, line))
    return rows


def _content_token_list(text: str) -> list[str]:
    return [
        token
        for token in re.findall(r"[a-z][a-z0-9]+", text.lower())
        if token not in STOP and token not in FRAGMENT_WORDS and len(token) > 3
    ]


def _bigrams(text: str) -> set[tuple[str, str]]:
    tokens = _content_token_list(text)
    return set(zip(tokens, tokens[1:]))


def _shared_bigrams(left: str, right: str) -> set[tuple[str, str]]:
    return _bigrams(left) & _bigrams(right)


def _bigram_phrase(bigram: tuple[str, str]) -> str:
    return f"{bigram[0]} {bigram[1]}"


def _best_bigram(anchor: str, bigrams: set[tuple[str, str]]) -> tuple[str, str]:
    lower = anchor.lower()

    def position(bigram: tuple[str, str]) -> int:
        found = lower.find(_bigram_phrase(bigram))
        return found if found >= 0 else 10**9

    return min(bigrams, key=position)


def _sentences(line: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", line.strip())
    cleaned = [part.strip() for part in parts if len(part.strip()) >= 20]
    if cleaned:
        return cleaned
    stripped = line.strip()
    return [stripped] if len(stripped) >= 20 else []


def _focus(sentence: str, pattern: re.Pattern[str], limit: int = 280) -> str:
    """Keep the polarity cue and the words next to it. A long turn is not one decision."""
    if len(sentence) <= limit:
        return sentence
    match = pattern.search(sentence)
    if match is None:
        return sentence[:limit].strip()
    start = max(0, match.start() - 120)
    end = min(len(sentence), match.end() + 120)
    return sentence[start:end].strip()


def _polarity_spans(line: str) -> list[tuple[str, str]]:
    spans: list[tuple[str, str]] = []
    for sentence in _sentences(line):
        if FUTURE_RE.search(sentence):
            spans.append(("future", _focus(sentence, FUTURE_RE)))
        elif CURRENT_RE.search(sentence):
            spans.append(("current", _focus(sentence, CURRENT_RE)))
    return spans


def _discourse_subject(text: str) -> bool:
    words = re.findall(r"[A-Za-z][A-Za-z0-9]+", text.strip())
    if not words:
        return True
    return words[0].lower() in DISCOURSE and len(_content_token_list(priority.first_sentence(text))) < 2


def _fragment_topic(topic: str) -> bool:
    words = re.findall(r"[a-z][a-z0-9]+", topic.lower())
    if not words:
        return True
    content = [word for word in words if word not in STOP and word not in FRAGMENT_WORDS and len(word) > 3]
    return len(content) < 2


def _evidence(fact: Fact) -> dict[str, str]:
    return {
        "source_role": fact.source_role,
        "source_path": fact.source_path,
        "source_locator": fact.source_locator,
        "excerpt": fact.statement,
    }


def blocking_for(category: str, text: str) -> bool:
    """Phase C. Always-blocking categories block. Conditional categories block when the story would depend on the answer."""
    if category in ALWAYS_BLOCKING:
        return True
    if category in CONDITIONAL_BLOCKING:
        if DEPENDS_RE.search(text):
            return True
        if category == "exception_gap" and re.search(
            r"validation fails|failure behavior|failure path",
            text,
            re.I,
        ):
            return True
    return False


def _system_label(text: str) -> str:
    if not ASSET_CUE_RE.search(text):
        return ""
    for pattern, label in SYSTEM_LABELS:
        if pattern.search(text):
            return label
    return ""


def _release_channels(text: str) -> list[str]:
    if not RELEASE_SCOPE_RE.search(text):
        return []
    found: list[str] = []
    for pattern, label in CHANNEL_LABELS:
        if pattern.search(text) and label not in found:
            found.append(label)
    return found


def _match_claim(text: str) -> str:
    match = MATCH_RULE_RE.search(text) or OWNER_RULE_RE.search(text)
    if match is None:
        return ""
    return re.sub(r"\s+", " ", match.group(1)).strip(" .")


def _process_owner(text: str) -> tuple[str, str]:
    match = PROCESS_OWNER_RE.search(text)
    if match is None:
        return "", ""
    process = match.group(1).strip().lower()
    owner = re.sub(r"\s+", " ", match.group(2)).strip(" .")
    return process, owner


def extract_facts(role: str, path: str, text: str) -> list[Fact]:
    facts: list[Fact] = []
    for number, line in _lines(text):
        locator = f"line {number}"
        repo = REPO_RE.search(line)
        system = _system_label(line)
        repo_topic = repo.group(1) if repo else system
        if repo_topic:
            facts.append(
                Fact(
                    bucket="repositories",
                    topic=repo_topic,
                    statement=line,
                    polarity="claim",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="scope_ambiguity",
                )
            )
        for channel in _release_channels(line):
            facts.append(
                Fact(
                    bucket="scope_statements",
                    topic=channel,
                    statement=line,
                    polarity="claim",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="source_conflict",
                )
            )
        match_claim = _match_claim(line)
        if match_claim:
            facts.append(
                Fact(
                    bucket="business_rules",
                    topic=match_claim,
                    statement=line,
                    polarity="claim",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="source_conflict",
                )
            )
        process, owner = _process_owner(line)
        if process and owner:
            facts.append(
                Fact(
                    bucket="business_rules",
                    topic=f"{process}|{owner}",
                    statement=line,
                    polarity="claim",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="source_conflict",
                )
            )
        for polarity, statement in _polarity_spans(line):
            facts.append(
                Fact(
                    bucket="decisions",
                    topic=_topic_label(_tokens(statement), statement[:80], statement),
                    statement=statement,
                    polarity=polarity,
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="source_conflict",
                )
            )
        if AUTHORITY_RE.search(line) and re.search(r"\bapprov", line, re.I):
            facts.append(
                Fact(
                    bucket="approvals",
                    topic="approval authority",
                    statement=line,
                    polarity="claim",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="source_conflict",
                )
            )
        if priority.APPROVAL_RE.search(line) and re.search(
            r"not defined|not identified|undecided|missing|do not invent",
            line,
            re.I,
        ):
            facts.append(
                Fact(
                    bucket="approvals",
                    topic=line,
                    statement=line,
                    polarity="undefined",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="approval_gap",
                )
            )
        if priority.RULE_RE.search(line):
            facts.append(
                Fact(
                    bucket="business_rules",
                    topic=line,
                    statement=line,
                    polarity="undefined",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="business_rule_gap",
                )
            )
        if priority.EXCEPTION_RE.search(line):
            facts.append(
                Fact(
                    bucket="exception_paths",
                    topic=line,
                    statement=line,
                    polarity="undefined",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="exception_gap",
                )
            )
        if priority.SUCCESS_RE.search(line):
            facts.append(
                Fact(
                    bucket="success_criteria",
                    topic=line,
                    statement=line,
                    polarity="undefined",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="success_criteria_gap",
                )
            )
        if priority.DEPENDENCY_RE.search(line):
            facts.append(
                Fact(
                    bucket="dependencies",
                    topic=line,
                    statement=line,
                    polarity="undefined",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                    category="dependency_gap",
                )
            )
        if re.search(r"\b(notify|notification)\b", line, re.I):
            facts.append(
                Fact(
                    bucket="notifications",
                    topic=line,
                    statement=line,
                    polarity="",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                )
            )
        if re.search(r"\b(report|reporting)\b", line, re.I):
            facts.append(
                Fact(
                    bucket="reporting_requirements",
                    topic=line,
                    statement=line,
                    polarity="",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                )
            )
        if re.search(r"\bvalidation rule\b", line, re.I):
            facts.append(
                Fact(
                    bucket="validation_rules",
                    topic=line,
                    statement=line,
                    polarity="",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                )
            )
        for name in dict.fromkeys(re.findall(r"\b([A-Z][a-z]{2,})\s+said\b", line)):
            facts.append(
                Fact(
                    bucket="actors",
                    topic=name,
                    statement=line,
                    polarity="",
                    source_role=role,
                    source_path=path,
                    source_locator=locator,
                )
            )
    return facts


def _authority_label(text: str) -> str:
    match = AUTHORITY_RE.search(text)
    if match is None:
        return ""
    word = match.group(1).lower()
    if word.startswith("manager"):
        return "Manager"
    if word.startswith("director"):
        return "Director"
    if word.startswith("supervisor"):
        return "Supervisor"
    return "Vice President"


def _approval_authority_conflicts(facts: list[Fact]) -> list[dict[str, Any]]:
    chosen: dict[str, Fact] = {}
    for fact in facts:
        if fact.bucket != "approvals" or fact.polarity != "claim":
            continue
        if fact.source_role in chosen:
            continue
        if _authority_label(fact.statement):
            chosen[fact.source_role] = fact
    rows: list[dict[str, Any]] = []
    roles = list(chosen)
    for left_index, left_role in enumerate(roles):
        for right_role in roles[left_index + 1 :]:
            left = chosen[left_role]
            right = chosen[right_role]
            left_label = _authority_label(left.statement)
            right_label = _authority_label(right.statement)
            if not left_label or left_label == right_label:
                continue
            if {left_role, right_role} == {"transcript", "mom"}:
                transcript_fact = left if left_role == "transcript" else right
                minutes_fact = right if right_role == "mom" else left
                text = (
                    f"The transcript specifies {_authority_label(transcript_fact.statement)} approval "
                    f"while the meeting minutes specify {_authority_label(minutes_fact.statement)} approval. "
                    "The disagreement is approval authority."
                )
                evidence = [_evidence(transcript_fact), _evidence(minutes_fact)]
            else:
                text = (
                    f"{ROLE_LABEL.get(left_role, left_role)} specifies {left_label} approval while "
                    f"{ROLE_LABEL.get(right_role, right_role)} specifies {right_label} approval. "
                    "The disagreement is approval authority."
                )
                evidence = [_evidence(left), _evidence(right)]
            rows.append(
                {
                    "category": "source_conflict",
                    "topic": "approval authority",
                    "text": text,
                    "evidence": evidence,
                }
            )
    return rows


def _channel_conflicts(facts: list[Fact]) -> list[dict[str, Any]]:
    by_role: dict[str, list[Fact]] = {}
    for fact in facts:
        if fact.bucket != "scope_statements" or fact.polarity != "claim":
            continue
        by_role.setdefault(fact.source_role, []).append(fact)
    rows: list[dict[str, Any]] = []
    roles = list(by_role)
    for left_index, left_role in enumerate(roles):
        for right_role in roles[left_index + 1 :]:
            left_labels = {fact.topic for fact in by_role[left_role]}
            right_labels = {fact.topic for fact in by_role[right_role]}
            if left_labels == right_labels:
                continue
            exclusive = (left_labels & {"email-only"} and right_labels & EXCLUSIVE_CHANNELS) or (
                right_labels & {"email-only"} and left_labels & EXCLUSIVE_CHANNELS
            )
            if not exclusive and left_labels.isdisjoint(right_labels):
                exclusive = True
            if not exclusive:
                continue
            left = by_role[left_role][0]
            right = by_role[right_role][0]
            rows.append(
                {
                    "category": "source_conflict",
                    "topic": "first release channel",
                    "text": (
                        f"{ROLE_LABEL.get(left_role, left_role)} says: {left.statement} "
                        f"{ROLE_LABEL.get(right_role, right_role)} says: {right.statement} "
                        "The disagreement is the first release channel."
                    ),
                    "evidence": [_evidence(left), _evidence(right)],
                }
            )
    return rows


def _rule_claim_conflicts(facts: list[Fact]) -> list[dict[str, Any]]:
    """Different affirmative rules for the same kind of decision."""
    rows: list[dict[str, Any]] = []
    claims = [fact for fact in facts if fact.bucket == "business_rules" and fact.polarity == "claim"]
    seen: set[tuple[str, str, str]] = set()
    for left_index, left in enumerate(claims):
        for right in claims[left_index + 1 :]:
            if left.source_role == right.source_role or left.topic == right.topic:
                continue
            left_process = left.topic.split("|", 1)[0]
            right_process = right.topic.split("|", 1)[0]
            same_process = "|" in left.topic and "|" in right.topic and left_process == right_process
            both_match = "|" not in left.topic and "|" not in right.topic
            if not same_process and not both_match:
                continue
            kind = "process ownership" if same_process else "customer matching"
            key = tuple(sorted((left.source_role, right.source_role, kind)))
            if key in seen:
                continue
            seen.add(key)
            rows.append(
                {
                    "category": "source_conflict",
                    "topic": kind,
                    "text": (
                        f"{ROLE_LABEL.get(left.source_role, left.source_role)} says: {left.statement} "
                        f"{ROLE_LABEL.get(right.source_role, right.source_role)} says: {right.statement} "
                        f"The disagreement is {kind}."
                    ),
                    "evidence": [_evidence(left), _evidence(right)],
                }
            )
    return rows


def _pair_conflicts(facts: list[Fact]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    clarifications: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    seen_subjects: set[tuple[str, str, str]] = set()
    decisions = [fact for fact in facts if fact.polarity in ("current", "future")]
    used: set[tuple[int, int]] = set()
    for left_index, left in enumerate(decisions):
        for right_index, right in enumerate(decisions):
            if right_index <= left_index or left.source_role == right.source_role:
                continue
            if {left.polarity, right.polarity} != {"current", "future"}:
                continue
            shared = _tokens(left.statement) & _tokens(right.statement)
            if len(shared) < 2:
                continue
            key = (left_index, right_index)
            if key in used:
                continue
            used.add(key)
            bigrams = _shared_bigrams(left.statement, right.statement)
            scattered = _topic_label(shared, "this decision", left.statement)
            if not bigrams:
                rejected.append(
                    {
                        "reason": "weak_phrase_overlap",
                        "category": "source_conflict",
                        "topic": scattered,
                        "text": f"The overlap {scattered} is scattered keywords, not one decision in both sources.",
                        "evidence": [_evidence(left), _evidence(right)],
                    }
                )
                continue
            phrase = _bigram_phrase(_best_bigram(left.statement, bigrams))
            if _fragment_topic(phrase):
                rejected.append(
                    {
                        "reason": "noun_fragment",
                        "category": "source_conflict",
                        "topic": phrase,
                        "text": f"The overlap {phrase} is a noun fragment.",
                        "evidence": [_evidence(left), _evidence(right)],
                    }
                )
                continue
            subject_key = (left.source_role, right.source_role, phrase)
            if subject_key in seen_subjects:
                continue
            seen_subjects.add(subject_key)
            text = (
                f"The transcript says: {left.statement} "
                f"The minutes say: {right.statement} "
                f"The disagreement is {phrase}."
            )
            if left.source_role != "transcript":
                text = (
                    f"{ROLE_LABEL.get(left.source_role, left.source_role)} says: {left.statement} "
                    f"{ROLE_LABEL.get(right.source_role, right.source_role)} says: {right.statement} "
                    f"The disagreement is {phrase}."
                )
            clarifications.append(
                {
                    "category": "source_conflict",
                    "topic": phrase,
                    "text": text,
                    "evidence": [_evidence(left), _evidence(right)],
                }
            )
    repos = [fact for fact in facts if fact.bucket == "repositories"]
    for left_index, left in enumerate(repos):
        for right in repos[left_index + 1 :]:
            if left.source_role == right.source_role or left.topic == right.topic:
                continue
            text = (
                f"{left.topic} versus {right.topic} remains undecided. "
                f"Where the approved asset is stored is undecided. "
                f"{left.statement} {right.statement}"
            )
            clarifications.append(
                {
                    "category": "scope_ambiguity",
                    "topic": f"{left.topic} versus {right.topic}",
                    "text": text,
                    "evidence": [_evidence(left), _evidence(right)],
                }
            )
    clarifications.extend(_approval_authority_conflicts(facts))
    clarifications.extend(_channel_conflicts(facts))
    clarifications.extend(_rule_claim_conflicts(facts))
    return clarifications, rejected


def _significant(item: dict[str, Any]) -> tuple[bool, str]:
    """A DQ needs a business entity, a decision, and evidence that would change the story."""
    category = str(item.get("category") or "")
    text = str(item.get("text") or "")
    topic = str(item.get("topic") or "")
    evidence = item.get("evidence") or []
    excerpts = [str(row.get("excerpt") or "").strip() for row in evidence if isinstance(row, dict)]
    if not any(excerpts) and len(text) < 40:
        return False, "missing_evidence"
    if category == "source_conflict":
        if len(excerpts) >= 2 and _shared_bigrams(excerpts[0], excerpts[1]):
            phrase = _bigram_phrase(_best_bigram(excerpts[0], _shared_bigrams(excerpts[0], excerpts[1])))
            if not _fragment_topic(phrase):
                return True, ""
        if DECISION_MARK_RE.search(text) and not _fragment_topic(topic) and excerpts:
            return True, ""
        return False, "weak_phrase_overlap"
    if category == "scope_ambiguity":
        subject = topic or text
        if _fragment_topic(subject) and _fragment_topic(text):
            return False, "noun_fragment"
        if re.search(r"\b(versus|vs\.?|repository|asset library|not decided|undecided)\b", text, re.I):
            return True, ""
        return False, "noun_fragment"
    if category in ("dependency_gap", "success_criteria_gap"):
        if not (UNRESOLVED_RE.search(text) or DEPENDS_RE.search(text)):
            return False, "incidental_mention"
        subject = priority.first_sentence(text)
        if _discourse_subject(subject) or _fragment_topic(subject):
            return False, "noun_fragment"
        return True, ""
    if category == "exception_gap":
        if priority.EXCEPTION_RE.search(text) or DEPENDS_RE.search(text):
            return True, ""
        return False, "incidental_mention"
    if category == "approval_gap":
        if priority.APPROVAL_RE.search(text) and not _fragment_topic(text):
            return True, ""
        return False, "missing_business_entity"
    if category == "business_rule_gap":
        if priority.RULE_RE.search(text) and not _fragment_topic(text):
            return True, ""
        return False, "missing_business_entity"
    if category in ALWAYS_BLOCKING:
        if DECISION_MARK_RE.search(text) and not _fragment_topic(text) and excerpts:
            return True, ""
        return False, "missing_business_entity"
    if _fragment_topic(text):
        return False, "noun_fragment"
    return True, ""


def _dedupe_evidence(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    kept: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    for item in items:
        key = (
            str(item.get("reason") or ""),
            str(item.get("category") or ""),
            str(item.get("topic") or "")[:180],
        )
        if key in seen:
            continue
        seen.add(key)
        kept.append(item)
    return kept


def _apply_business_significance(
    items: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    kept: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    for item in items:
        ok, reason = _significant(item)
        if ok:
            kept.append(item)
            continue
        row = dict(item)
        row["reason"] = reason
        rejected.append(row)
    return kept, rejected


def _gap_clarifications(facts: list[Fact]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for fact in facts:
        if fact.polarity != "undefined" or not fact.category:
            continue
        key = (fact.category, fact.statement)
        if key in seen:
            continue
        seen.add(key)
        rows.append(
            {
                "category": fact.category,
                "topic": fact.topic,
                "text": fact.statement,
                "evidence": [_evidence(fact)],
            }
        )
    return rows


def _cited_evidence(node: dict[str, Any]) -> list[dict[str, str]]:
    """Keep the transcript and minutes locators that a note already recorded."""
    rows: list[dict[str, str]] = []
    statement = str(node.get("statement") or "")[:400]
    source_path = str(node.get("source_path") or "")
    if source_path:
        role = "transcript" if "transcript" in source_path.lower() else "source"
        rows.append(
            {
                "source_role": role,
                "source_path": source_path,
                "source_locator": str(node.get("source_locator") or ""),
                "excerpt": statement,
            }
        )
    mom_locator = str(node.get("mom_locator") or "").strip()
    if mom_locator:
        rows.append(
            {
                "source_role": "mom",
                "source_path": "",
                "source_locator": mom_locator,
                "excerpt": mom_locator[:400],
            }
        )
    return rows


def _evidence_by_note_id(path: Path) -> dict[str, list[dict[str, str]]]:
    if path.suffix.lower() != ".json" or not path.is_file():
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    found: dict[str, list[dict[str, str]]] = {}

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            note_id = str(node.get("id") or "")
            if note_id.startswith("DQ-"):
                cited = _cited_evidence(node)
                if cited:
                    found[note_id] = cited
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(payload)
    return found


def _note_clarifications(paths: list[Path]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in paths:
        cited = _evidence_by_note_id(path)
        for finding in priority.load_sources([path], "notes"):
            category = priority.classify(finding.text, finding.condition)
            if category not in ALWAYS_BLOCKING | CONDITIONAL_BLOCKING:
                continue
            if not finding.id:
                continue
            evidence = cited.get(finding.id) or [
                {
                    "source_role": "notes",
                    "source_path": finding.source_path,
                    "source_locator": finding.source_locator,
                    "excerpt": finding.text[:400],
                }
            ]
            rows.append(
                {
                    "id": finding.id,
                    "category": category,
                    "topic": finding.topic,
                    "text": finding.text,
                    "evidence": evidence,
                }
            )
    return rows


def _empty_model() -> dict[str, list[dict[str, str]]]:
    return {bucket: [] for bucket in FACT_BUCKETS}


def _add_fact(model: dict[str, list[dict[str, str]]], fact: Fact, fact_id: str) -> None:
    model[fact.bucket].append(
        {
            "fact_id": fact_id,
            "topic": fact.topic,
            "statement": fact.statement,
            "polarity": fact.polarity,
            "source_role": fact.source_role,
            "source_path": fact.source_path,
            "source_locator": fact.source_locator,
        }
    )


def _resolved(register_path: Path | None) -> tuple[set[str], list[str]]:
    if register_path is None or not register_path.is_file():
        return set(), []
    payload = json.loads(register_path.read_text(encoding="utf-8"))
    ids: set[str] = set()
    questions: list[str] = []
    for item in payload.get("items", []):
        if item.get("status") in ("answered", "waived"):
            ids.add(str(item.get("id") or ""))
            question = str(item.get("question") or "").strip()
            if question:
                questions.append(question)
    return ids, questions


def _open_register_findings(register_path: Path | None) -> list[Any]:
    if register_path is None or not register_path.is_file():
        return []
    return priority.load_register(register_path)


def _read_doc(path: Path) -> str:
    if path.suffix.lower() == ".json":
        payload = json.loads(path.read_text(encoding="utf-8"))
        statements: list[str] = []

        def walk(node: Any) -> None:
            if isinstance(node, dict):
                statement = node.get("statement")
                if isinstance(statement, str) and len(statement.strip()) >= 20:
                    statements.append(statement.strip())
                for value in node.values():
                    walk(value)
            elif isinstance(node, list):
                for item in node:
                    walk(item)

        walk(payload)
        return "\n".join(statements)
    return path.read_text(encoding="utf-8")


def build_model(
    docs: list[tuple[str, Path]],
    note_paths: list[Path],
    register_path: Path | None,
) -> dict[str, Any]:
    facts: list[Fact] = []
    for role, path in docs:
        facts.extend(extract_facts(role, str(path), _read_doc(path)))
    model = _empty_model()
    for index, fact in enumerate(facts, start=1):
        _add_fact(model, fact, f"F-{index:03d}")
    next_id = len(facts) + 1
    expanded_notes: list[Path] = []
    for path in note_paths:
        expanded_notes.extend(priority.note_paths(path))
    for path in expanded_notes:
        for fact in extract_facts("notes", str(path), _read_doc(path)):
            _add_fact(model, fact, f"F-{next_id:03d}")
            next_id += 1

    paired, paired_rejects = _pair_conflicts(facts)
    raw, filtered_out = _apply_business_significance(
        paired + _gap_clarifications(facts) + _note_clarifications(note_paths)
    )
    analysis_evidence = _dedupe_evidence(paired_rejects + filtered_out)
    resolved_ids, resolved_questions = _resolved(register_path)
    findings: list[Any] = []
    evidence_by_id: dict[str, list[dict[str, str]]] = {}
    category_by_id: dict[str, str] = {}
    text_by_id: dict[str, str] = {}
    sequence = 1
    for item in raw:
        category = item["category"]
        text = item["text"]
        topic = item["topic"]
        finding = priority.Finding(
            id=str(item.get("id") or f"DQ-RECON-{sequence:03d}"),
            text=text,
            topic=topic,
            origin="notes",
            source_path=item["evidence"][0]["source_path"],
            source_locator=item["evidence"][0]["source_locator"],
            condition=CONDITION_FOR.get(category, "uncited_term"),
        )
        if not item.get("id"):
            sequence += 1
        if finding.id in resolved_ids:
            continue
        question = priority.question_for(category, finding)
        if any(priority._similar(question, resolved) for resolved in resolved_questions):
            continue
        finding.question = question
        findings.append(finding)
        evidence_by_id[finding.id] = item["evidence"]
        category_by_id[finding.id] = category
        text_by_id[finding.id] = text

    ordered = priority.reconcile(_open_register_findings(register_path), findings, [], [])
    for row in ordered["questions"]:
        if row["origin"] == "register":
            continue
        category = category_by_id.get(row["id"], row["category"])
        row["category"] = category
        row["priority"] = priority.PRIORITY_NUMBER.get(category, row["priority"])
        row["lane"] = priority.lane_for(category, row["question"])
        source_text = text_by_id.get(row["id"], row["question"])
        row["blocking"] = blocking_for(category, source_text + " " + row["question"])
        row["condition"] = CONDITION_FOR.get(category, row.get("condition") or "uncited_term")
        row["evidence"] = evidence_by_id.get(row["id"], [])
    ordered["questions"] = sorted(
        enumerate(ordered["questions"]),
        key=lambda pair: (priority.DISPLAY_ORDER.index(pair[1]["category"]), pair[0]),
    )
    ordered["questions"] = [row for _, row in ordered["questions"]]
    business = [row for row in ordered["questions"] if row["lane"] == "business"]
    operational = [row for row in ordered["questions"] if row["lane"] == "operational"]
    primary = business if business else operational
    deferred = operational if business else []
    ordered["primary_questions"] = primary
    ordered["deferred_questions"] = deferred
    blocking = [
        row
        for row in ordered["questions"]
        if row.get("blocking") is True and row.get("lane") == "business"
    ]
    ordered["fact_model"] = model
    ordered["analysis_evidence"] = analysis_evidence
    ordered["blocking_business_clarifications"] = blocking
    ordered["act_allowed"] = not blocking
    ordered["metrics"] = priority.quality_metrics(ordered["questions"], primary)
    ordered["message"] = priority.render_message(primary, deferred, blocked=bool(blocking))
    return ordered


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Reconcile business sources before story generation.")
    parser.add_argument("--transcript", type=Path)
    parser.add_argument("--mom", type=Path)
    parser.add_argument("--preread", type=Path)
    parser.add_argument("--knowledge-base", type=Path)
    parser.add_argument("--prerequisite", type=Path)
    parser.add_argument("--notes", action="append", default=[], type=Path)
    parser.add_argument("--register", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)

    docs: list[tuple[str, Path]] = []
    for role, path in (
        ("transcript", args.transcript),
        ("mom", args.mom),
        ("preread", args.preread),
        ("knowledge_base", args.knowledge_base),
        ("prerequisite", args.prerequisite),
    ):
        if path is None:
            continue
        if not path.is_file():
            print(f"{role} not found: {path}", file=sys.stderr)
            return 1
        docs.append((role, path))
    try:
        payload = build_model(docs, args.notes, args.register)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    text = json.dumps(payload, indent=2) if args.json else payload["message"]
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    print(text, end="" if text.endswith("\n") else "\n")
    return 2 if not payload["act_allowed"] else 0


if __name__ == "__main__":
    sys.exit(main())
