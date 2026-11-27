"""Workshop prerequisite scope validation for user-story-rows JSON."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

_STEP_LINE = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s+\S", re.MULTILINE)
MIN_PROCESS_STEPS = 3

ROOT = Path(__file__).resolve().parents[1]

MIN_EXCERPT_CHARS = 24
MOM_SUPPORT_CORROBORATED = "corroborated"
MOM_SUPPORT_SILENT = "silent"
ALLOWED_MOM_SUPPORT = {MOM_SUPPORT_CORROBORATED, MOM_SUPPORT_SILENT}


def _cell(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def normalize_span(text: str) -> str:
    return " ".join(text.split())


def excerpt_in_source(excerpt: str, source: str) -> bool:
    needle = normalize_span(excerpt)
    haystack = normalize_span(source)
    return bool(needle) and needle in haystack


def load_knowledge_base(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("knowledge base root must be a JSON object")
    return data


def allowed_scope_ids(knowledge_base: dict[str, Any]) -> set[str]:
    scope = knowledge_base.get("scope", {})
    if not isinstance(scope, dict):
        return set()
    ids: set[str] = set()
    for key in ("in_scope_objectives", "in_scope_modules"):
        items = scope.get(key, [])
        if not isinstance(items, list):
            continue
        for item in items:
            if isinstance(item, dict):
                item_id = _cell(item.get("id"))
                if item_id:
                    ids.add(item_id)
    return ids


def prerequisite_text_lists_steps(text: str, min_steps: int = MIN_PROCESS_STEPS) -> bool:
    return len(_STEP_LINE.findall(text or "")) >= min_steps


def validate_module_grain(
    knowledge_base: dict[str, Any],
    prerequisite_text: str | None,
) -> tuple[list[str], int]:
    """Require capability modules when the prerequisite text lists process steps."""
    if not prerequisite_text or not prerequisite_text_lists_steps(prerequisite_text):
        return [], 0
    scope = knowledge_base.get("scope", {})
    modules = scope.get("in_scope_modules") if isinstance(scope, dict) else None
    if not isinstance(modules, list) or not modules:
        return [
            "knowledge base in_scope_modules is empty but the prerequisite text lists process steps"
        ], 1
    findings: list[str] = []
    for index, item in enumerate(modules, start=1):
        if not isinstance(item, dict) or not _cell(item.get("id")) or not _cell(item.get("statement")):
            findings.append(f"in_scope_modules[{index}] needs id and statement")
        elif not _cell(item.get("source_path")) or not _cell(item.get("source_locator")):
            findings.append(
                f"in_scope_modules[{index}] needs source_path and source_locator"
            )
    return findings, len(findings)


def knowledge_base_has_scope(knowledge_base: dict[str, Any]) -> bool:
    scope = knowledge_base.get("scope", {})
    if not isinstance(scope, dict):
        return False
    for key in ("in_scope_objectives", "in_scope_modules"):
        items = scope.get(key, [])
        if isinstance(items, list) and len(items) > 0:
            return True
    return False


def _excerpt_findings(
    *,
    idx: int,
    title: str,
    field: str,
    excerpt: str,
    source_text: str | None,
    require_excerpts: bool,
) -> list[str]:
    findings: list[str] = []
    if not excerpt:
        findings.append(f"row {idx} User Story '{title}': missing {field}")
        return findings
    if len(normalize_span(excerpt)) < MIN_EXCERPT_CHARS:
        findings.append(
            f"row {idx} User Story '{title}': {field} shorter than {MIN_EXCERPT_CHARS} characters"
        )
        return findings
    if not require_excerpts:
        return findings
    if source_text is None:
        findings.append(
            f"row {idx} User Story '{title}': {field} cannot be checked without source text"
        )
        return findings
    if not excerpt_in_source(excerpt, source_text):
        findings.append(
            f"row {idx} User Story '{title}': {field} is not a span of the source text"
        )
    return findings


def validate_user_story_rows(
    rows: list[dict[str, Any]],
    knowledge_base: dict[str, Any],
    *,
    require_mom_fields: bool = False,
    require_excerpts: bool = False,
    transcript_text: str | None = None,
    mom_text: str | None = None,
    prerequisite_text: str | None = None,
) -> tuple[list[str], int]:
    findings: list[str] = []
    critical = 0

    if not knowledge_base_has_scope(knowledge_base):
        findings.append("knowledge base missing in_scope_objectives or in_scope_modules entries")
        return findings, 1

    module_findings, module_critical = validate_module_grain(knowledge_base, prerequisite_text)
    findings.extend(module_findings)
    critical += module_critical

    if require_excerpts and transcript_text is None:
        findings.append("transcript text is required to verify transcript_excerpt")
        critical += 1
    if require_excerpts and require_mom_fields and mom_text is None:
        findings.append("MoM text is required to verify mom_excerpt")
        critical += 1

    allowed = allowed_scope_ids(knowledge_base)

    for idx, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            findings.append(f"row {idx}: not an object")
            critical += 1
            continue
        if _cell(row.get("Work Item Type")) != "User Story":
            continue

        title = _cell(row.get("Title 3")) or _cell(row.get("Title 1"))
        refs = row.get("prerequisite_refs")
        if not isinstance(refs, list) or not refs:
            findings.append(
                f"row {idx} User Story '{title}': missing or empty prerequisite_refs"
            )
            critical += 1
        else:
            for ref in refs:
                ref_id = _cell(ref)
                if ref_id not in allowed:
                    findings.append(
                        f"row {idx} User Story '{title}': prerequisite_ref '{ref_id}' "
                        f"not in knowledge base scope IDs"
                    )
                    critical += 1

        if not _cell(row.get("transcript_locator")):
            findings.append(
                f"row {idx} User Story '{title}': missing transcript_locator"
            )
            critical += 1
        if not _cell(row.get("transcript_source_path")):
            findings.append(
                f"row {idx} User Story '{title}': missing transcript_source_path"
            )
            critical += 1

        if require_excerpts or require_mom_fields or _cell(row.get("transcript_excerpt")):
            excerpt_issues = _excerpt_findings(
                idx=idx,
                title=title,
                field="transcript_excerpt",
                excerpt=_cell(row.get("transcript_excerpt")),
                source_text=transcript_text,
                require_excerpts=require_excerpts,
            )
            findings.extend(excerpt_issues)
            critical += len(excerpt_issues)

        extra = row.get("transcript_excerpts")
        if extra is not None:
            if not isinstance(extra, list) or not extra:
                findings.append(
                    f"row {idx} User Story '{title}': transcript_excerpts must be a non-empty array"
                )
                critical += 1
            else:
                for extra_excerpt in extra:
                    extra_issues = _excerpt_findings(
                        idx=idx,
                        title=title,
                        field="transcript_excerpts",
                        excerpt=_cell(extra_excerpt),
                        source_text=transcript_text,
                        require_excerpts=require_excerpts,
                    )
                    findings.extend(extra_issues)
                    critical += len(extra_issues)

        if require_mom_fields:
            support = _cell(row.get("mom_support"))
            if support not in ALLOWED_MOM_SUPPORT:
                findings.append(
                    f"row {idx} User Story '{title}': mom_support must be "
                    f"'{MOM_SUPPORT_CORROBORATED}' or '{MOM_SUPPORT_SILENT}'"
                )
                critical += 1
            if not _cell(row.get("mom_source_path")):
                findings.append(
                    f"row {idx} User Story '{title}': missing mom_source_path"
                )
                critical += 1
            if support == MOM_SUPPORT_CORROBORATED:
                if not _cell(row.get("mom_locator")):
                    findings.append(
                        f"row {idx} User Story '{title}': missing mom_locator"
                    )
                    critical += 1
                mom_issues = _excerpt_findings(
                    idx=idx,
                    title=title,
                    field="mom_excerpt",
                    excerpt=_cell(row.get("mom_excerpt")),
                    source_text=mom_text,
                    require_excerpts=require_excerpts,
                )
                findings.extend(mom_issues)
                critical += len(mom_issues)
            elif support == MOM_SUPPORT_SILENT:
                if _cell(row.get("mom_locator")) or _cell(row.get("mom_excerpt")):
                    findings.append(
                        f"row {idx} User Story '{title}': silent MoM support cannot "
                        f"include mom_locator or mom_excerpt"
                    )
                    critical += 1

    return findings, critical
