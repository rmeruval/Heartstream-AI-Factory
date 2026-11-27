#!/usr/bin/env python3
"""Distinct-outcome checks for one user-story scenario.

A Scenario ID is one user story. Shared entity words across stories are not compared.

Flags a repeated title, a repeated expected-result sentence, the same
source_locator set, or a positive case whose expected results restate an
exception case. Thresholds come from the rulebook.
"""
from __future__ import annotations

import re
from typing import Any

_SENTENCE_SPLIT = re.compile(r"[.!?\n]+")
_TOKEN_SPLIT = re.compile(r"[^a-z0-9]+")
_SUFFIXES = ("ing", "ed", "es", "s", "e")


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def _cfg(rulebook: dict[str, Any] | None) -> dict[str, Any]:
    return ((rulebook or {}).get("validation") or {}).get("distinct_cases") or {}


def _stopwords(rulebook: dict[str, Any] | None) -> set[str]:
    raw = _cfg(rulebook).get("stopwords") or []
    return {str(word).strip().lower() for word in raw if str(word).strip()}


def _min_length(rulebook: dict[str, Any] | None) -> int:
    try:
        return int(_cfg(rulebook).get("min_token_length") or 4)
    except (TypeError, ValueError):
        return 4


def _min_share(rulebook: dict[str, Any] | None) -> float:
    try:
        return float(_cfg(rulebook).get("min_token_share") or 0.6)
    except (TypeError, ValueError):
        return 0.6


def _stem(token: str, min_len: int) -> str:
    word = token
    for suffix in _SUFFIXES:
        if word.endswith(suffix) and len(word) - len(suffix) >= min_len:
            return word[: -len(suffix)]
    return word


def _entity_stems(rulebook: dict[str, Any] | None) -> set[str]:
    raw = _cfg(rulebook).get("entity_tokens") or []
    min_len = _min_length(rulebook)
    stems: set[str] = set()
    for word in raw:
        token = str(word).strip().lower()
        if not token:
            continue
        stems.add(token)
        stems.add(_stem(token, min_len))
    return stems


def outcome_tokens(text: str, rulebook: dict[str, Any] | None) -> set[str]:
    """Content stems used to judge a repeated outcome. Entity words are ignored."""
    return content_tokens(text, rulebook) - _entity_stems(rulebook)


def content_tokens(text: str, rulebook: dict[str, Any] | None) -> set[str]:
    """Content stems from text. Hyphenated forms stay one token before stemming."""
    min_len = _min_length(rulebook)
    stops = _stopwords(rulebook)
    found: set[str] = set()
    for raw in _TOKEN_SPLIT.split(_norm(text).replace("-", "")):
        if not raw or raw in stops or len(raw) < min_len:
            continue
        found.add(_stem(raw, min_len))
    return found


def _sentences(text: str) -> set[str]:
    out: set[str] = set()
    for part in _SENTENCE_SPLIT.split(text or ""):
        sentence = _norm(part)
        if len(sentence) >= 12:
            out.add(sentence)
    return out


def _expected_blob(case: dict[str, Any]) -> str:
    parts: list[str] = []
    for step in case.get("steps") or []:
        if isinstance(step, dict):
            parts.append(str(step.get("expected_result") or step.get("step_expected") or ""))
    return " ".join(parts)


def _expected_sentences(case: dict[str, Any]) -> set[str]:
    found: set[str] = set()
    for step in case.get("steps") or []:
        if isinstance(step, dict):
            found |= _sentences(str(step.get("expected_result") or step.get("step_expected") or ""))
    return found


def _locators(case: dict[str, Any]) -> frozenset[str] | None:
    provenance = case.get("provenance")
    raw = ""
    if isinstance(provenance, dict):
        raw = str(provenance.get("source_locator") or "")
    if not raw:
        raw = str(case.get("source_locator") or "")
    parts = {part.strip() for part in raw.split(",") if part.strip()}
    if not parts:
        return None
    return frozenset(parts)


def _polarity(case: dict[str, Any], rulebook: dict[str, Any] | None) -> str:
    from msd_test_case_xlsx_layout import test_case_id_re

    path = str(case.get("path_type") or "").strip().lower()
    if path == "happy":
        return "P"
    if path == "negative":
        return "N"
    if path == "conditional":
        return "C"
    cid = str(case.get("test_case_id") or "")
    match = test_case_id_re(rulebook or {}).match(cid)
    if match:
        return match.group(2)
    test_type = str(case.get("test_type") or "").lower()
    if "positive" in test_type:
        return "P"
    return "N"


def _scenario(case: dict[str, Any]) -> str:
    return str(case.get("scenario_id") or "").strip()


def check_cases_distinct(
    cases: list[dict[str, Any]],
    rulebook: dict[str, Any] | None = None,
) -> list[str]:
    """Return findings for repeated outcomes inside a scenario."""
    findings: list[str] = []
    grouped: dict[str, list[dict[str, Any]]] = {}
    for case in cases:
        grouped.setdefault(_scenario(case), []).append(case)

    min_share = _min_share(rulebook)
    for scenario_cases in grouped.values():
        for index, left in enumerate(scenario_cases):
            left_id = str(left.get("test_case_id") or "?")
            left_title = _norm(str(left.get("test_case_title") or ""))
            left_sentences = _expected_sentences(left)
            left_locators = _locators(left)
            for right in scenario_cases[index + 1 :]:
                right_id = str(right.get("test_case_id") or "?")
                right_title = _norm(str(right.get("test_case_title") or ""))
                if left_title and left_title == right_title:
                    findings.append(
                        f"{left_id} and {right_id}: duplicate test case title {left_title!r}."
                    )
                shared = left_sentences & _expected_sentences(right)
                if shared:
                    sample = sorted(shared)[0]
                    findings.append(
                        f"{left_id} and {right_id}: shared expected-result sentence {sample!r}."
                    )
                right_locators = _locators(right)
                if left_locators is not None and left_locators == right_locators:
                    findings.append(
                        f"{left_id} and {right_id}: same source_locator set "
                        f"{', '.join(sorted(left_locators))}."
                    )
                _flag_exception_restated(findings, left, right, rulebook, min_share)
    return findings


def _flag_exception_restated(
    findings: list[str],
    left: dict[str, Any],
    right: dict[str, Any],
    rulebook: dict[str, Any] | None,
    min_share: float,
) -> None:
    pairs = ((left, right), (right, left))
    for positive, exception in pairs:
        if _polarity(positive, rulebook) != "P" or _polarity(exception, rulebook) != "N":
            continue
        exception_tokens = outcome_tokens(_expected_blob(exception), rulebook)
        if not exception_tokens:
            continue
        positive_tokens = outcome_tokens(_expected_blob(positive), rulebook)
        overlap = exception_tokens & positive_tokens
        share = len(overlap) / len(exception_tokens)
        if share + 1e-9 >= min_share:
            positive_id = str(positive.get("test_case_id") or "?")
            exception_id = str(exception.get("test_case_id") or "?")
            findings.append(
                f"{positive_id} and {exception_id}: positive expected results repeat "
                f"the exception outcome (token share {share:.2f})."
            )
