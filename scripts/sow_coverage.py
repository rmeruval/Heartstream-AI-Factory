"""SOW topic coverage ledger for transcript user-story extraction."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

DISPOSITION_STORIES = "stories"
DISPOSITION_EXCLUDED = "excluded"
ALLOWED_DISPOSITIONS = {DISPOSITION_STORIES, DISPOSITION_EXCLUDED}
CANDIDATE_STORY = "story"
CANDIDATE_UNAUTHORED = "unauthored"
ALLOWED_CANDIDATE_DISPOSITIONS = {CANDIDATE_STORY, CANDIDATE_UNAUTHORED}
ALLOWED_UNAUTHORED_REASONS = {
    "not_in_transcript",
    "out_of_scope",
    "conflict",
    "no_implementable_requirement",
    "duplicate",
}
_TOKEN = re.compile(r"[a-z0-9]+")
_STOPWORDS = {
    "a",
    "an",
    "and",
    "by",
    "for",
    "from",
    "in",
    "of",
    "on",
    "or",
    "the",
    "to",
    "with",
}
DEFAULT_AFFINITY_MARGIN = 0.34
DEFAULT_AFFINITY_MIN_OTHER = 0.5


def _cell(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def sow_rows(document: dict[str, Any]) -> list[dict[str, Any]]:
    rows = document.get("rows", [])
    if not isinstance(rows, list):
        return []
    return [row for row in rows if isinstance(row, dict)]


def ledger_rows(document: Any) -> list[dict[str, Any]]:
    if isinstance(document, list):
        raw = document
    elif isinstance(document, dict):
        raw = document.get("rows", [])
    else:
        return []
    if not isinstance(raw, list):
        return []
    return [row for row in raw if isinstance(row, dict)]


def _stated_workshop(row: dict[str, Any]) -> str:
    return _cell(row.get("Workshop")) or _cell(row.get("workshop"))


def _stated_annexure(row: dict[str, Any]) -> str:
    if "Annexure ID" in row:
        return _cell(row.get("Annexure ID"))
    return _cell(row.get("Annexure ID1") or row.get("annexure_id"))


def _workshop(row: dict[str, Any]) -> str:
    """Coverage key for one row. Workshop when stated; otherwise the annexure id. Never invent a WS-CE code."""
    workshop = _stated_workshop(row)
    if workshop:
        return workshop
    return _stated_annexure(row)


def coverage_keys(rows: list[dict[str, Any]]) -> list[str]:
    """One key per catalog row.

    A Workshop code that appears once stays the key. When the same code appears
    on more than one row, each of those rows is keyed by its Annexure ID.
    A blank Workshop uses the Annexure ID. This does not invent a WS-CE code.
    """
    stated = [(_stated_workshop(row), _stated_annexure(row)) for row in rows]
    counts: dict[str, int] = {}
    for workshop, _annexure in stated:
        if workshop:
            counts[workshop] = counts.get(workshop, 0) + 1
    keys: list[str] = []
    for workshop, annexure in stated:
        if workshop and counts[workshop] == 1:
            keys.append(workshop)
        else:
            keys.append(annexure or workshop)
    return keys


def _titles(value: Any) -> list[str]:
    if not isinstance(value, list):
        return []
    return [_cell(item) for item in value if _cell(item)]


def _story_title(row: dict[str, Any]) -> str:
    return _cell(row.get("Title 3"))


def _sow_refs(row: dict[str, Any]) -> list[str]:
    refs = row.get("sow_refs")
    if not isinstance(refs, list):
        return []
    return [_cell(ref) for ref in refs if _cell(ref)]


def _tokens(text: str) -> set[str]:
    return {tok for tok in _TOKEN.findall(text.lower()) if tok not in _STOPWORDS and len(tok) > 2}


def _overlap(left: set[str], right: set[str]) -> float:
    if not right:
        return 0.0
    return len(left & right) / len(right)


def _candidates(entry: dict[str, Any]) -> list[dict[str, Any]]:
    raw = entry.get("candidates")
    if not isinstance(raw, list):
        return []
    return [item for item in raw if isinstance(item, dict)]


def validate_sow_coverage(
    sow: list[dict[str, Any]],
    ledger: list[dict[str, Any]],
    stories: list[dict[str, Any]],
    *,
    affinity_margin: float = DEFAULT_AFFINITY_MARGIN,
    affinity_min_other: float = DEFAULT_AFFINITY_MIN_OTHER,
) -> tuple[list[str], int]:
    findings: list[str] = []
    critical = 0

    if not sow:
        findings.append("feature catalog has no rows to cover")
        return findings, 1

    sow_by_workshop: dict[str, dict[str, Any]] = {}
    for row, workshop in zip(sow, coverage_keys(sow)):
        if not workshop:
            findings.append("feature row missing Workshop code and Annexure ID")
            critical += 1
            continue
        if workshop in sow_by_workshop:
            findings.append(f"SOW Workshop '{workshop}' is duplicated")
            critical += 1
            continue
        sow_by_workshop[workshop] = row

    user_stories = [
        row
        for row in stories
        if isinstance(row, dict) and _cell(row.get("Work Item Type")) == "User Story"
    ]
    titles_seen: dict[str, int] = {}
    for row in user_stories:
        title = _story_title(row)
        if not title:
            findings.append("User Story missing Title 3")
            critical += 1
            continue
        titles_seen[title] = titles_seen.get(title, 0) + 1
    for title, count in titles_seen.items():
        if count > 1:
            findings.append(f"duplicate User Story Title 3 '{title}'")
            critical += 1

    stories_by_title = {
        _story_title(row): row for row in user_stories if _story_title(row) and titles_seen[_story_title(row)] == 1
    }

    ledger_by_workshop: dict[str, dict[str, Any]] = {}
    for entry in ledger:
        workshop = _workshop(entry)
        if not workshop:
            findings.append("coverage ledger entry missing workshop")
            critical += 1
            continue
        if workshop in ledger_by_workshop:
            findings.append(f"coverage ledger duplicates Workshop '{workshop}'")
            critical += 1
            continue
        ledger_by_workshop[workshop] = entry

    for workshop in sow_by_workshop:
        if workshop not in ledger_by_workshop:
            bpm = _cell(sow_by_workshop[workshop].get("BPM"))
            findings.append(
                f"SOW topic '{workshop}' ({bpm}) has no coverage ledger entry"
            )
            critical += 1

    for workshop, entry in ledger_by_workshop.items():
        if workshop not in sow_by_workshop:
            findings.append(f"coverage ledger Workshop '{workshop}' is not in the feature catalog")
            critical += 1
            continue
        sow_row = sow_by_workshop[workshop]
        annexure = entry.get("annexure_id", entry.get("Annexure ID"))
        if annexure is not None and _cell(annexure) and _cell(annexure) != _cell(sow_row.get("Annexure ID")):
            findings.append(
                f"Workshop '{workshop}' annexure_id '{_cell(annexure)}' "
                f"does not match SOW Annexure ID '{_cell(sow_row.get('Annexure ID'))}'"
            )
            critical += 1
        bpm = _cell(entry.get("bpm") or entry.get("BPM"))
        if bpm and bpm != _cell(sow_row.get("BPM")):
            findings.append(
                f"Workshop '{workshop}' bpm does not match SOW BPM"
            )
            critical += 1

        disposition = _cell(entry.get("disposition"))
        if disposition not in ALLOWED_DISPOSITIONS:
            findings.append(
                f"Workshop '{workshop}' disposition must be "
                f"'{DISPOSITION_STORIES}' or '{DISPOSITION_EXCLUDED}'"
            )
            critical += 1
            continue

        listed = _titles(entry.get("story_titles"))
        referencing = [
            _story_title(row)
            for row in user_stories
            if workshop in _sow_refs(row) and _story_title(row)
        ]

        if disposition == DISPOSITION_EXCLUDED:
            if not _cell(entry.get("exclusion_reason")):
                findings.append(f"Workshop '{workshop}' exclusion_reason is empty")
                critical += 1
            if not _cell(entry.get("source_locator")):
                findings.append(f"Workshop '{workshop}' exclusion source_locator is empty")
                critical += 1
            if not _cell(entry.get("source_path")):
                findings.append(f"Workshop '{workshop}' exclusion source_path is empty")
                critical += 1
            if listed or referencing:
                findings.append(
                    f"Workshop '{workshop}' is excluded and still has User Stories"
                )
                critical += 1
            continue

        if not listed:
            findings.append(f"Workshop '{workshop}' disposition is stories but story_titles is empty")
            critical += 1
        inventory = _candidates(entry)
        if not inventory:
            findings.append(
                f"Workshop '{workshop}' disposition is stories but candidate inventory is missing"
            )
            critical += 1
        else:
            inventoried_titles: set[str] = set()
            for item in inventory:
                statement = _cell(item.get("statement"))
                cand_disposition = _cell(item.get("disposition"))
                if not statement:
                    findings.append(f"Workshop '{workshop}' candidate is missing statement")
                    critical += 1
                if cand_disposition not in ALLOWED_CANDIDATE_DISPOSITIONS:
                    findings.append(
                        f"Workshop '{workshop}' candidate disposition must be "
                        f"'{CANDIDATE_STORY}' or '{CANDIDATE_UNAUTHORED}'"
                    )
                    critical += 1
                    continue
                if cand_disposition == CANDIDATE_STORY:
                    cand_title = _cell(item.get("story_title"))
                    if not cand_title:
                        findings.append(
                            f"Workshop '{workshop}' story candidate is missing story_title"
                        )
                        critical += 1
                    else:
                        inventoried_titles.add(cand_title)
                        if cand_title not in listed:
                            findings.append(
                                f"Workshop '{workshop}' candidate '{cand_title}' "
                                "is not in story_titles"
                            )
                            critical += 1
                else:
                    reason = _cell(item.get("reason"))
                    if reason not in ALLOWED_UNAUTHORED_REASONS:
                        findings.append(
                            f"Workshop '{workshop}' unauthored candidate has invalid reason"
                        )
                        critical += 1
                    if not _cell(item.get("source_locator")) or not _cell(item.get("source_path")):
                        findings.append(
                            f"Workshop '{workshop}' unauthored candidate needs "
                            "source_locator and source_path"
                        )
                        critical += 1
            for title in listed:
                if title not in inventoried_titles:
                    findings.append(
                        f"Workshop '{workshop}' story '{title}' has no candidate inventory row"
                    )
                    critical += 1
        for title in listed:
            story = stories_by_title.get(title)
            if story is None:
                findings.append(
                    f"Workshop '{workshop}' lists story '{title}' which is not a User Story Title 3"
                )
                critical += 1
                continue
            if workshop not in _sow_refs(story):
                findings.append(
                    f"User Story '{title}' is listed under '{workshop}' but sow_refs omits it"
                )
                critical += 1
        for title in referencing:
            if title not in listed:
                findings.append(
                    f"User Story '{title}' references '{workshop}' but the ledger omits it"
                )
                critical += 1

    for row in user_stories:
        title = _story_title(row) or "(untitled)"
        refs = _sow_refs(row)
        if not refs:
            findings.append(f"User Story '{title}' missing sow_refs")
            critical += 1
            continue
        for ref in refs:
            entry = ledger_by_workshop.get(ref)
            if entry is None or _cell(entry.get("disposition")) != DISPOSITION_STORIES:
                findings.append(
                    f"User Story '{title}' sow_ref '{ref}' is not a covered SOW topic"
                )
                critical += 1

    affinity_findings, affinity_critical = validate_sow_story_affinity(
        sow,
        stories,
        winner_margin=affinity_margin,
        min_other_score=affinity_min_other,
    )
    findings.extend(affinity_findings)
    critical += affinity_critical

    return findings, critical


def validate_sow_story_affinity(
    sow: list[dict[str, Any]],
    stories: list[dict[str, Any]],
    *,
    winner_margin: float = DEFAULT_AFFINITY_MARGIN,
    min_other_score: float = DEFAULT_AFFINITY_MIN_OTHER,
) -> tuple[list[str], int]:
    """Fail when a story's words match another SOW topic more strongly than its sow_refs topic."""
    findings: list[str] = []
    critical = 0
    topics: list[tuple[str, str, set[str]]] = []
    for row, workshop in zip(sow, coverage_keys(sow)):
        bpm = _cell(row.get("BPM")) or _cell(row.get("bpm"))
        tokens = _tokens(bpm)
        if workshop and tokens:
            topics.append((workshop, bpm, tokens))
    if len(topics) < 2:
        return findings, critical

    for row in stories:
        if not isinstance(row, dict) or _cell(row.get("Work Item Type")) != "User Story":
            continue
        refs = _sow_refs(row)
        if len(refs) != 1:
            continue
        assigned = refs[0]
        assigned_topic = next((item for item in topics if item[0] == assigned), None)
        if assigned_topic is None:
            continue
        description = _cell(row.get("Description"))
        marker = "\n\nFit-Gap Assessment\n"
        if marker in description:
            description = description.split(marker, 1)[0]
        story_tokens = _tokens(
            f"{_story_title(row)} {description} {_cell(row.get('Title 3'))}"
        )
        if not story_tokens:
            continue
        assigned_score = _overlap(story_tokens, assigned_topic[2])
        best_other = ("", "", 0.0)
        for workshop, bpm, tokens in topics:
            if workshop == assigned:
                continue
            score = _overlap(story_tokens, tokens)
            if score > best_other[2]:
                best_other = (workshop, bpm, score)
        if (
            best_other[2] >= min_other_score
            and best_other[2] >= assigned_score + winner_margin
        ):
            title = _story_title(row) or "(untitled)"
            findings.append(
                f"User Story '{title}' is filed under '{assigned}' but matches "
                f"'{best_other[0]}' ({best_other[1]}) more strongly"
            )
            critical += 1
    return findings, critical
