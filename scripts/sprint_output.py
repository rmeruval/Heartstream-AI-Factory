#!/usr/bin/env python3
"""Resolve Sprint output folders and write the per-test-case pack.

Finished workbooks go in <content-clone>/Sprints/<current>/<feature>/.
Each test-case folder is <content-clone>/Sprints/<current>/<feature>/<user-story-id>/<Test Case ID>/.
The content clone is content_repo.local_clone. These folders are not written inside the factory.
Test-case working JSON stays under artifacts/intake/test_cases/<input-stem>/.

  python scripts/sprint_output.py resolve --input <workbook> --json
  python scripts/sprint_output.py pack-cases --cases <rows.json> --register <open-dq.json> --feature-dir <dir>
  python scripts/sprint_output.py execution-results --workbook <xlsx> --observations <json> --feature-dir <dir>
  python scripts/sprint_output.py evidence-docx --manifest <json> --feature-dir <dir> --workbook <xlsx> --observations <json>
  python scripts/sprint_output.py nest-existing --sprints-root Sprints

resolve exits 2 when no input filename, Feature name, or Feature ID is supplied.
The question is: What is the Feature ID?
A user-story workbook uses the Feature title inside the file for the sprint folder.
The file stem stays the working directory. No Feature title, or more than one,
exits 2 and asks. Silence is not a confirmation.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

INVALID_PATH_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_TC_STORY = re.compile(r"^TC-(.+)-(\d{3})$")
_USER_STORY_LABEL = re.compile(r"User Story:\s*([^—|\r\n]+)")
_FLAT_PREREQ_LINK = re.compile(r"(?<!\.)\.\./prerequisite-test-data\.md")
ABSENT = "Not stated in the source."
FEATURE_QUESTION = "What is the Feature ID?"
NESTED_PREREQ_LINK = "../../prerequisite-test-data.md"


class StoryFolderError(Exception):
    """The case has no single user story folder."""


def sanitize_feature_name(name: str) -> str:
    cleaned = INVALID_PATH_CHARS.sub("_", str(name or "")).strip(" .")
    return cleaned or "feature"


def _config_data() -> dict[str, Any]:
    try:
        import yaml
    except ImportError:
        return {}
    for relative in (".cursor/config.yaml", ".claude/config.yaml"):
        path = ROOT / relative
        if path.is_file():
            return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return {}


def load_sprint_config() -> tuple[str, str]:
    root_name = "Sprints"
    current = "Sprint_1"
    sprints = _config_data().get("sprints")
    if isinstance(sprints, dict):
        root_name = str(sprints.get("root") or root_name)
        current = str(sprints.get("current") or current)
    return root_name, current


def content_clone() -> Path:
    """Local test-suite checkout. Sprint and process folders are written only here."""
    block = _config_data().get("content_repo")
    raw = ""
    if isinstance(block, dict):
        raw = str(block.get("local_clone") or "").strip()
    if not raw:
        raise SystemExit("FAIL: content_repo.local_clone is not set")
    clone = Path(raw)
    if not clone.is_absolute():
        clone = ROOT / clone
    return clone.resolve()


def sprint_dir() -> Path:
    _root_name, current = load_sprint_config()
    return content_clone() / "Sprints" / current


def process_dir() -> Path:
    return content_clone() / "Business_Sub_Process"


def working_dir(stem: str) -> Path:
    return ROOT / "artifacts" / "intake" / "test_cases" / sanitize_feature_name(stem)


def _stem_from_path(path: Path) -> str:
    return sanitize_feature_name(path.stem)


def _rulebooks() -> tuple[dict[str, Any], dict[str, Any]]:
    from msd_test_case_xlsx_layout import load_rulebook

    source = load_rulebook(ROOT / "docs" / "intake" / "user-story-csv-rulebook.yaml")
    msd = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")
    return source, msd


def _feature_titles(path: Path) -> list[str]:
    """Distinct Feature titles in workbook order, using the test-case rulebook bind."""
    from msd_test_case_xlsx import _find_header_row, _read_tabular, _row_dict
    from msd_test_case_xlsx_layout import cell_str, html_unescape_cell, resolve_title

    source_rulebook, msd_rulebook = _rulebooks()
    grid = _read_tabular(path)
    unescape = bool(((msd_rulebook.get("input") or {}).get("cell_normalize") or {}).get("html_unescape"))
    if unescape:
        grid = [[html_unescape_cell(c, True) for c in row] for row in grid]
    try:
        header_idx, header = _find_header_row(grid, msd_rulebook, source_rulebook)
    except SystemExit as exc:
        if str(exc).startswith("FAIL: could not find a header"):
            return []
        raise
    type_col = msd_rulebook["input"]["row_filter"]["type_column"]
    feature_type = msd_rulebook["input"]["grouping"]["nearest_preceding_feature"]["type_value"]
    bind = msd_rulebook["input"]["field_bind"]
    titles: list[str] = []
    for cells in grid[header_idx + 1 :]:
        if all(c == "" for c in cells):
            continue
        row = _row_dict(header, cells)
        if cell_str(row.get(type_col)) != feature_type:
            continue
        title = resolve_title(row, feature_type, msd_rulebook, bind["title"])
        if title and title not in titles:
            titles.append(title)
    return titles


def _proposed_feature_name(path: Path) -> str:
    """Worksheet tab for a workbook, or the file stem for a csv."""
    if path.suffix.lower() in {".xlsx", ".xlsm"}:
        try:
            from openpyxl import load_workbook
        except ImportError as exc:
            raise SystemExit("FAIL: openpyxl required (pip install openpyxl)") from exc
        wb = load_workbook(path, read_only=True, data_only=True)
        try:
            title = wb.active.title if wb.active is not None else ""
        finally:
            wb.close()
        if str(title or "").strip():
            return sanitize_feature_name(title)
    return _stem_from_path(path)


def _blocked(question: str) -> dict[str, Any]:
    return {
        "ok": False,
        "condition": "missing_required_input",
        "blocking": True,
        "question": question,
    }


def _workbook_sprint_feature(workbook: Path) -> Path | None:
    """Return the feature folder when the workbook already sits under the current sprint.

    ``<content-clone>/Sprints/Sprint_1/<feature>/...`` returns that feature folder.
    A workbook placed directly in the sprint directory returns None.
    """
    sprint = sprint_dir().resolve()
    parent = workbook.resolve().parent
    if parent == sprint:
        return None
    try:
        relative = parent.relative_to(sprint)
    except ValueError:
        return None
    if not relative.parts:
        return None
    return sprint_dir() / relative.parts[0]


def resolve_feature(
    *,
    input_path: Path | None = None,
    feature_name: str = "",
    feature_id: str = "",
    workbook: Path | None = None,
) -> dict[str, Any]:
    """Return feature folder fields, or a blocking question when none can be named.

    A test-case workbook already stored under the current sprint keeps that
    feature folder. A workbook outside that tree uses the sanitized file stem
    when that folder already exists, and names the same path when it does not.
    This function does not create the folder.
    """
    root_name, _current = load_sprint_config()
    workbook_ready = workbook is not None and str(workbook).strip()
    sprint_feature = _workbook_sprint_feature(workbook) if workbook_ready else None
    if sprint_feature is not None:
        feature = sprint_feature.name
        feature_path = sprint_feature
        stem = feature
    elif (
        workbook_ready
        and workbook.parent.resolve() != sprint_dir().resolve()
        and workbook.parent.parent.name == root_name
    ):
        feature = workbook.parent.name
        feature_path = workbook.parent
        stem = feature
    elif workbook_ready and input_path is None and not str(feature_name or "").strip() and not str(feature_id or "").strip():
        stem = _stem_from_path(workbook)
        feature = stem
        feature_path = sprint_dir() / feature
    elif input_path is not None and str(input_path).strip():
        path = Path(input_path)
        if not path.is_file():
            raise SystemExit(f"FAIL: input workbook was not found: {path}")
        stem = _stem_from_path(path)
        titles = _feature_titles(path)
        supplied = sanitize_feature_name(feature_name) if str(feature_name or "").strip() else ""
        if len(titles) == 1:
            feature = sanitize_feature_name(titles[0])
        elif supplied:
            feature = supplied
        elif not titles:
            proposed = _proposed_feature_name(path)
            return _blocked(
                "The workbook has no Feature title. "
                f"Confirm this feature name, or give another: {proposed}"
            )
        else:
            listed = "\n".join(f"- {title}" for title in titles)
            return _blocked(
                "The workbook has more than one Feature title. "
                "Which feature name should the sprint folder use?\n"
                f"{listed}"
            )
        feature_path = sprint_dir() / feature
    elif str(feature_name or "").strip():
        stem = sanitize_feature_name(feature_name)
        feature = stem
        feature_path = sprint_dir() / feature
    elif str(feature_id or "").strip():
        stem = sanitize_feature_name(feature_id)
        feature = stem
        feature_path = sprint_dir() / feature
    else:
        return {
            "ok": False,
            "condition": "missing_required_input",
            "blocking": True,
            "question": FEATURE_QUESTION,
        }
    return {
        "ok": True,
        "feature": feature,
        "feature_dir": str(feature_path),
        "sprint_dir": str(sprint_dir()),
        "process_dir": str(process_dir()),
        "process_feature_dir": str(process_dir() / feature),
        "working_dir": str(working_dir(stem)),
        "question": None,
    }


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _cases(document: Any) -> list[dict]:
    if isinstance(document, list):
        return [item for item in document if isinstance(item, dict)]
    if isinstance(document, dict) and isinstance(document.get("cases"), list):
        return [item for item in document["cases"] if isinstance(item, dict)]
    raise SystemExit(f"FAIL: cases JSON must contain a cases array")


def _case_id(case: dict) -> str:
    return str(case.get("test_case_id") or case.get("public_case_id") or "").strip()


def _case_title(case: dict) -> str:
    title = str(case.get("test_case_title") or case.get("title") or "").strip()
    return title or _case_id(case) or "test-case"


def _mentions(text: str, case_id: str) -> bool:
    if not case_id:
        return False
    return re.search(rf"(?<![\w-]){re.escape(case_id)}(?![\w-])", text) is not None


def _case_folder_name(case_id: str, title: str) -> str:
    return sanitize_feature_name(case_id or title)


def _story_id(case: dict) -> str:
    return str(case.get("user_story_id") or "").strip()


def story_id_from_case_id(case_id: str) -> str:
    match = _TC_STORY.match(str(case_id or "").strip())
    if not match:
        return ""
    return match.group(1).strip()


def story_id_from_description(description: str) -> str:
    match = _USER_STORY_LABEL.search(str(description or ""))
    if not match:
        return ""
    return match.group(1).strip()


def resolve_story_folder(case_id: str, user_story_id: str = "") -> str:
    """Folder name for the user story that owns this case.

    An explicit id and the id inside ``TC-<story>-<nnn>`` must name the same
    story. A case with neither is not written under the feature root.
    """
    explicit = str(user_story_id or "").strip()
    from_id = story_id_from_case_id(case_id)
    if explicit and from_id and explicit != from_id:
        raise StoryFolderError(
            f"{case_id} user story id {explicit} does not match {from_id}"
        )
    chosen = explicit or from_id
    if not chosen:
        label = str(case_id or "").strip() or "(blank)"
        raise StoryFolderError(f"{label} has no user story id")
    return sanitize_feature_name(chosen)


def case_output_dir(
    feature_dir: Path, case_id: str, title: str = "", user_story_id: str = ""
) -> Path:
    story = resolve_story_folder(case_id, user_story_id)
    return feature_dir / story / _case_folder_name(case_id, title)


def _require_case_dir(
    feature_dir: Path, case_id: str, title: str = "", user_story_id: str = ""
) -> Path:
    try:
        return case_output_dir(feature_dir, case_id, title, user_story_id)
    except StoryFolderError as exc:
        raise SystemExit(f"FAIL: {exc}") from exc


def _is_choice(line: str) -> bool:
    return line.startswith("- ")


_CASE_LABEL = re.compile(r"^TC-[\w.-]+\s*:")
_QUERY_CUT = re.compile(r"\bDQ-[A-Z0-9-]+\b|Operator message:")


def _register_items(path: Path | None) -> list[dict]:
    if path is None or not path.is_file():
        return []
    payload = _load_json(path)
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict)]


def _detail_value(value: object) -> str:
    text = str(value or "").strip()
    return text or ABSENT


def _details_pretest(case: dict) -> str:
    from msd_test_case_xlsx_layout import ensure_pretest_headings, load_rulebook

    rulebook = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")
    return ensure_pretest_headings(case, rulebook)


def _case_details(case: dict) -> str:
    title = _case_title(case) or ABSENT
    case_id = _case_id(case) or ABSENT
    story = _story_id(case) or ABSENT
    description = _detail_value(case.get("description") or case.get("test_case_description"))
    lines = [
        f"# {title}",
        "",
        f"Test Case ID: {case_id}",
        f"User Story: {story}",
        "",
        "## Description",
        description,
        "",
        "## PreTest Setup",
        _details_pretest(case),
        "",
        "## Steps",
    ]
    steps = case.get("steps") or []
    wrote_step = False
    if isinstance(steps, list):
        for index, step in enumerate(steps, start=1):
            if not isinstance(step, dict):
                continue
            action = _detail_value(step.get("step_action") or step.get("detailed_test_step") or step.get("action"))
            expected = _detail_value(step.get("step_expected") or step.get("expected_result") or step.get("expected"))
            lines.append(f"{index}. {action}")
            lines.append(f"   Expected: {expected}")
            wrote_step = True
    if not wrote_step:
        lines.append(ABSENT)
    return "\n".join(lines) + "\n"


def _question_lead(question: str) -> str:
    lead: list[str] = []
    for raw in question.splitlines():
        line = raw.strip()
        if not line:
            if lead:
                break
            continue
        if _CASE_LABEL.match(line) or _is_choice(line):
            break
        lead.append(line)
    return " ".join(lead).strip()


def _about_case(question: str, case_id: str) -> str:
    collected: list[str] = []
    capturing = False
    for raw in question.splitlines():
        line = raw.strip()
        if _mentions(line, case_id):
            capturing = True
            rest = re.sub(rf"^{re.escape(case_id)}\s*:?\s*", "", line).strip()
            if rest and not _is_choice(rest):
                collected.append(rest)
            continue
        if not capturing:
            continue
        if not line:
            if collected:
                break
            continue
        if _CASE_LABEL.match(line) or _is_choice(line):
            break
        collected.append(line)
    return "\n".join(collected)


def _story_question(question: str) -> str:
    lines = [
        line.strip()
        for line in question.splitlines()
        if line.strip() and not _is_choice(line.strip())
    ]
    return " ".join(lines).strip()


def _query_text(case: dict) -> str:
    query_id = str(case.get("query_id") or "").strip()
    comments = str(case.get("comments") or "").strip()
    if not query_id or not comments:
        return ""
    text = comments
    prefix = f"{query_id}."
    if text.startswith(prefix):
        text = text[len(prefix) :].strip()
    elif text.startswith(query_id):
        text = text[len(query_id) :].lstrip(" .")
    cut = _QUERY_CUT.search(text)
    if cut:
        text = text[: cut.start()].strip()
    return text.strip()


def _dq_block(item: dict, question: str, about: str) -> str:
    lines = [
        f"## {item.get('id') or 'DQ'}",
        f"Status: {item.get('status') or 'open'}",
        f"Answer: {item.get('answer') or '(none)'}",
    ]
    if question:
        lines.append(f"Question: {question}")
    if about:
        lines.append("About this case:")
        lines.append(about)
    return "\n".join(lines)


def _manual_checks(case: dict, items: list[dict]) -> str:
    case_id = _case_id(case)
    story_id = _story_id(case)
    rows: list[str] = []
    query_id = str(case.get("query_id") or "").strip()
    query = _query_text(case)
    if query_id and query:
        rows.append(
            "\n".join(
                [
                    f"## {query_id}",
                    "Status: open",
                    "Answer: (none)",
                    f"Question: {query}",
                ]
            )
        )
    for item in items:
        question = str(item.get("question") or "")
        if case_id and _mentions(
            "\n".join(str(item.get(key) or "") for key in ("question", "answer", "id", "scope")),
            case_id,
        ):
            rows.append(_dq_block(item, _question_lead(question), _about_case(question, case_id)))
            continue
        if story_id and _mentions(str(item.get("scope") or ""), story_id):
            rows.append(_dq_block(item, _story_question(question), f"Story {story_id}"))
    if not rows:
        return "No manual check was recorded.\n"
    return "\n\n".join(rows) + "\n"


def pack_cases(cases_path: Path, register_path: Path | None, feature_dir: Path) -> list[str]:
    cases = _cases(_load_json(cases_path))
    items = _register_items(register_path)
    written: list[str] = []
    for case in cases:
        case_id = _case_id(case)
        title = _case_title(case)
        folder = _require_case_dir(feature_dir, case_id, title, _story_id(case))
        folder.mkdir(parents=True, exist_ok=True)
        details_path = folder / "test-case-details.md"
        checks_path = folder / "manual-checks.md"
        details_path.write_text(_case_details(case), encoding="utf-8")
        checks_path.write_text(
            f"# {case_id or title}\n\n{_manual_checks(case, items)}",
            encoding="utf-8",
        )
        written.append(str(folder))
    return written


def write_execution_results(workbook: Path, observations_path: Path, feature_dir: Path) -> list[str]:
    from playwright_execution_results_xlsx import (  # noqa: WPS433
        build_rows,
        load_cases_from_workbook,
        load_observations,
    )
    import yaml

    rulebook_path = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"
    rulebook = yaml.safe_load(rulebook_path.read_text(encoding="utf-8"))
    cases = load_cases_from_workbook(workbook, rulebook)
    observations = load_observations(observations_path)
    rows = build_rows(cases, observations)
    story_by_case = {
        str(case.get("test_case_id") or "").strip(): story_id_from_description(
            str(case.get("test_case_description") or "")
        )
        for case in cases
    }
    written: list[str] = []
    for row in rows:
        case_id = str(row.get("Test Case ID") or "").strip()
        title = row["Test Description"] or case_id
        folder = _require_case_dir(
            feature_dir, case_id, title, story_by_case.get(case_id, "")
        )
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / "execution-result.md"
        path.write_text(
            "\n".join(
                [
                    f"# {row['Test Case ID']}",
                    "",
                    f"Title: {row['Test Description']}",
                    "",
                    f"Pass/Fail: {row['Pass/Fail Status']}",
                    "",
                    "## Steps",
                    row["Test Steps"],
                    "",
                    "## Expected result",
                    row["Expected Result"],
                    "",
                    "## Actual result",
                    row["Actual Result"],
                    "",
                ]
            ),
            encoding="utf-8",
        )
        written.append(str(path))
    return written


def _step_number(value: Any) -> str:
    number = str(value or "").strip()
    if number.endswith(".0") and number[:-2].isdigit():
        number = str(int(float(number)))
    if number.isdigit():
        return str(int(number))
    return ""


def evidence_step_gaps(
    expected: dict[str, list[str]], cases: list[Any]
) -> list[str]:
    """Each executed integer step needs one screenshot, in sheet order."""
    gaps: list[str] = []
    seen: set[str] = set()
    for case in cases:
        if not isinstance(case, dict):
            gaps.append("evidence case is not an object")
            continue
        case_id = str(case.get("test_case_id") or "").strip() or "test-case"
        if case_id in seen:
            gaps.append(f"{case_id}: duplicate evidence case")
            continue
        seen.add(case_id)
        wanted = expected.get(case_id)
        if wanted is None:
            gaps.append(f"{case_id}: evidence case was not executed")
            continue
        steps = case.get("steps")
        if not isinstance(steps, list):
            gaps.append(f"{case_id}: evidence steps are missing")
            continue
        numbers: list[str] = []
        for step in steps:
            if not isinstance(step, dict):
                gaps.append(f"{case_id}: evidence step is not an object")
                continue
            number = _step_number(step.get("step"))
            if not number:
                gaps.append(f"{case_id}: evidence step {step.get('step')!r} is not an integer Test Step")
                continue
            if not str(step.get("image") or "").strip():
                gaps.append(f"{case_id}: step {number} has no screenshot")
            numbers.append(number)
        if numbers == wanted:
            continue
        missing = [number for number in wanted if number not in numbers]
        extra = [number for number in numbers if number not in wanted]
        if missing:
            gaps.append(f"{case_id}: missing screenshot for step {', '.join(missing)}")
        if extra:
            gaps.append(
                f"{case_id}: screenshot for step {', '.join(extra)} is not an executed step"
            )
        if not missing and not extra:
            gaps.append(f"{case_id}: screenshots are not in step order")
    for case_id, wanted in expected.items():
        if case_id not in seen:
            gaps.append(f"{case_id}: missing screenshot for step {', '.join(wanted)}")
    return gaps


def require_evidence_covers_executed_steps(
    workbook: Path, observations_path: Path, manifest_path: Path
) -> None:
    """Stop before evidence.docx when any executed step has no screenshot."""
    import yaml

    from playwright_execution_results_xlsx import (  # noqa: WPS433
        executed_steps,
        load_cases_from_workbook,
        load_observations,
    )

    rulebook_path = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"
    rulebook = yaml.safe_load(rulebook_path.read_text(encoding="utf-8"))
    cases = load_cases_from_workbook(workbook, rulebook)
    observations = load_observations(observations_path)
    expected = {
        case_id: [_step_number(step.get("step_number")) for step in steps]
        for case_id, steps in executed_steps(cases, observations).items()
    }
    payload = _load_json(manifest_path)
    manifest_cases = payload.get("cases") if isinstance(payload, dict) else None
    if not isinstance(manifest_cases, list):
        raise SystemExit("FAIL: evidence manifest must contain cases")
    gaps = evidence_step_gaps(expected, manifest_cases)
    if gaps:
        raise SystemExit("FAIL: " + "; ".join(gaps))


def write_evidence(manifest_path: Path, feature_dir: Path) -> list[str]:
    try:
        from docx import Document
        from docx.shared import Inches
    except ImportError as exc:
        raise SystemExit("FAIL: python-docx is required to write evidence.docx") from exc
    payload = _load_json(manifest_path)
    cases = payload.get("cases") if isinstance(payload, dict) else None
    if not isinstance(cases, list):
        raise SystemExit("FAIL: evidence manifest must contain cases")
    written: list[str] = []
    for case in cases:
        if not isinstance(case, dict):
            raise SystemExit("FAIL: each evidence case must be an object")
        case_id = str(case.get("test_case_id") or "").strip()
        title = str(case.get("title") or case_id or "test-case").strip()
        steps = case.get("steps")
        if not isinstance(steps, list) or not steps:
            raise SystemExit(f"FAIL: {case_id or title} has no evidence steps")
        folder = _require_case_dir(feature_dir, case_id, title)
        folder.mkdir(parents=True, exist_ok=True)
        document = Document()
        document.add_heading(case_id or title, level=1)
        evidence_dir = folder / "evidence"
        evidence_dir.mkdir(parents=True, exist_ok=True)
        for step in steps:
            if not isinstance(step, dict):
                raise SystemExit(f"FAIL: {case_id or title} has a step that is not an object")
            number = step.get("step")
            action = str(step.get("action") or "").strip()
            image = Path(str(step.get("image") or ""))
            if not image.is_file():
                raise SystemExit(
                    f"FAIL: screenshot missing for {case_id or title} step {number}"
                )
            label = _step_number(number) or str(number)
            try:
                filename = f"{int(label):02d}.png"
            except ValueError:
                filename = f"{label}.png"
            kept = evidence_dir / filename
            if image.resolve() != kept.resolve():
                kept.write_bytes(image.read_bytes())
                if evidence_dir.resolve() not in image.resolve().parents:
                    image.unlink()
            document.add_paragraph(f"{number}. {action}")
            document.add_picture(str(kept), width=Inches(6.0))
        out = folder / "evidence.docx"
        document.save(out)
        written.append(str(out))
    return written


def _rewrite_prerequisite_links(folder: Path) -> None:
    for path in folder.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".md", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8")
        updated = _FLAT_PREREQ_LINK.sub(NESTED_PREREQ_LINK, text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")


def nest_existing(sprints_root: Path) -> dict[str, list[str]]:
    """Move feature/TC-<story>-<nnn> folders under feature/<story>/.

    Workbooks, prerequisite-test-data.md, and Excel lock files stay in the
    feature folder. A destination that already exists is not overwritten.
    A folder whose name starts with TC and whose story id cannot be read
    stays put and is reported.
    """
    root = sprints_root.resolve()
    if not root.is_dir():
        raise SystemExit(f"FAIL: {sprints_root} is not a directory")
    planned: list[tuple[Path, Path]] = []
    reported: list[str] = []
    for sprint in sorted(path for path in root.iterdir() if path.is_dir()):
        for feature in sorted(path for path in sprint.iterdir() if path.is_dir()):
            for child in sorted(path for path in feature.iterdir() if path.is_dir()):
                if child.name.startswith("~$"):
                    continue
                story = story_id_from_case_id(child.name)
                if not story:
                    if child.name.startswith("TC"):
                        reported.append(str(child))
                    continue
                dest = feature / sanitize_feature_name(story) / child.name
                if dest.exists():
                    raise SystemExit(f"FAIL: destination already exists: {dest}")
                planned.append((child, dest))
    moved: list[str] = []
    for source, dest in planned:
        dest.parent.mkdir(parents=True, exist_ok=True)
        source.rename(dest)
        _rewrite_prerequisite_links(dest)
        moved.append(str(dest))
    return {"moved": moved, "reported": reported}


def _print_resolve(result: dict[str, Any]) -> int:
    print(json.dumps(result, indent=2))
    return 0 if result.get("ok") else 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    resolve = sub.add_parser("resolve")
    resolve.add_argument("--input", type=Path)
    resolve.add_argument("--feature-name", default="")
    resolve.add_argument("--feature-id", default="")
    resolve.add_argument("--workbook", type=Path)
    resolve.add_argument("--json", action="store_true")

    pack = sub.add_parser("pack-cases")
    pack.add_argument("--cases", type=Path, required=True)
    pack.add_argument("--register", type=Path)
    pack.add_argument("--feature-dir", type=Path, required=True)

    results = sub.add_parser("execution-results")
    results.add_argument("--workbook", type=Path, required=True)
    results.add_argument("--observations", type=Path, required=True)
    results.add_argument("--feature-dir", type=Path, required=True)

    evidence = sub.add_parser("evidence-docx")
    evidence.add_argument("--manifest", type=Path, required=True)
    evidence.add_argument("--feature-dir", type=Path, required=True)
    evidence.add_argument("--workbook", type=Path, required=True)
    evidence.add_argument("--observations", type=Path, required=True)

    nest = sub.add_parser("nest-existing")
    nest.add_argument("--sprints-root", type=Path, default=ROOT / "Sprints")

    args = parser.parse_args(argv)
    if args.command == "resolve":
        result = resolve_feature(
            input_path=args.input,
            feature_name=args.feature_name,
            feature_id=args.feature_id,
            workbook=args.workbook,
        )
        return _print_resolve(result)
    if args.command == "pack-cases":
        written = pack_cases(args.cases, args.register, args.feature_dir)
        print(json.dumps({"folders": written}, indent=2))
        return 0
    if args.command == "execution-results":
        written = write_execution_results(args.workbook, args.observations, args.feature_dir)
        print(json.dumps({"files": written}, indent=2))
        return 0
    if args.command == "nest-existing":
        result = nest_existing(args.sprints_root)
        print(json.dumps(result, indent=2))
        return 0
    require_evidence_covers_executed_steps(args.workbook, args.observations, args.manifest)
    written = write_evidence(args.manifest, args.feature_dir)
    print(json.dumps({"files": written}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
