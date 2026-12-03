#!/usr/bin/env python3
"""Create Azure DevOps Test Case work items from a user-story test-case workbook.

Reads ADO_Token from the environment or .env. Never prints the token.
Heartstream already has the Test Case type. Each workbook test-case id becomes
one Test Case. Step text and expected result go in Microsoft.VSTS.TCM.Steps.

  python scripts/push-test-cases-to-ado.py --xlsx artifacts/intake/test_cases/<date>_TestCases_<FeatureName>.xlsx --stories-json artifacts/intake/test_cases/<date>-msd-source-stories.json --feature-push-result artifacts/intake/user_stories/<date>-ado-push-result.json --register artifacts/intake/test_cases/<date>-msd-open-dq.json --out artifacts/intake/test_cases/<date>-ado-test-case-push-result.json

The register must already show DQ-TC-APPROVAL-001 as Approve or waived.
Each new Test Case links to that one User Story id. The parent Feature id is
added when nearest_feature_title resolves to one id. A missing Feature id does
not block the push.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ORG = "msnazar"
DEFAULT_PROJECT = "Heartstream_agile"
LEGACY_SHEET_NAME = "E2E Test Cases"
ID_HEADER = "Test Case ID"

_STORY_SPEC = importlib.util.spec_from_file_location(
    "push_user_stories_to_ado",
    ROOT / "scripts" / "push-user-stories-to-ado.py",
)
_STORY = importlib.util.module_from_spec(_STORY_SPEC)
assert _STORY_SPEC and _STORY_SPEC.loader
_STORY_SPEC.loader.exec_module(_STORY)


def _cell(value: object) -> str:
    if value is None:
        return ""
    return str(value).replace("\xa0", " ").strip()


def register_sheet_names() -> list[str]:
    names = ["User Story Test Cases", LEGACY_SHEET_NAME]
    rulebook_path = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"
    try:
        from msd_test_case_xlsx_layout import load_rulebook

        rulebook = load_rulebook(rulebook_path)
        current = str(rulebook["workbook"]["sheets"]["register"]["name"])
        if current and current not in names:
            names.insert(0, current)
        elif current in names:
            names.remove(current)
            names.insert(0, current)
    except Exception:
        pass
    return names


_CASE_ID_RE = re.compile(r"Test Case ID:\s*(TC-[^\s|]+)")
_STORY_TITLE_RE = re.compile(r"User Story:\s*\S+\s+[—-]\s*([^|]+)")


def _rows_from_ado_grid(grid: list[tuple]) -> list[dict[str, str]] | None:
    """Register-shaped rows from the public Test Cases sheet. None when that sheet is not this layout."""
    header_index = None
    for index, raw in enumerate(grid):
        headers = [_cell(cell) for cell in raw]
        if "Work Item Type" in headers and "Step Action" in headers and "Title" in headers:
            header_index = index
            break
    if header_index is None:
        return None
    header = [_cell(cell) for cell in grid[header_index]]
    pretest_header = next(
        (name for name in header if name.startswith("PreTest Setup")),
        "PreTest Setup / Test Data / Security Role",
    )
    priority_header = next((name for name in header if name.startswith("Priority Category")), "")
    rows: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for raw in grid[header_index + 1 :]:
        values = {
            header[i]: _cell(raw[i] if i < len(raw) else "")
            for i in range(len(header))
            if header[i]
        }
        title = values.get("Title") or ""
        step = values.get("Test Step") or ""
        action = values.get("Step Action") or ""
        if title and not step:
            description = values.get("Description") or ""
            match = _CASE_ID_RE.search(description)
            story = _STORY_TITLE_RE.search(description)
            current = {
                "Test Case ID": match.group(1) if match else title,
                "Test Case Title": title,
                "Test Case Description": description,
                "Preconditions": values.get(pretest_header) or "",
                "Priority": values.get(priority_header) or "",
                "Business Process": story.group(1).strip() if story else "",
                "Area Path": values.get("Area Path") or "",
                "_import_title": "yes",
            }
            continue
        if current and (step or action):
            row = dict(current)
            row["Step #"] = step
            row["Detailed Test Step"] = action
            row["Expected Result"] = values.get("Step Expected") or ""
            rows.append(row)
    return rows


def load_register_rows(path: Path) -> list[dict[str, str]]:
    from openpyxl import load_workbook

    wb = load_workbook(path, read_only=True, data_only=True)
    if "Test Cases" in wb.sheetnames:
        ado_rows = _rows_from_ado_grid(list(wb["Test Cases"].iter_rows(values_only=True)))
        if ado_rows is not None:
            wb.close()
            return ado_rows
    sheet_name = next((name for name in register_sheet_names() if name in wb.sheetnames), "")
    if not sheet_name:
        names = ", ".join(wb.sheetnames)
        wb.close()
        raise SystemExit(f"FAIL: workbook has no user-story test register sheet (found {names})")
    ws = wb[sheet_name]
    grid = list(ws.iter_rows(values_only=True))
    wb.close()
    header_index = None
    for index, raw in enumerate(grid):
        headers = [_cell(cell) for cell in raw]
        if ID_HEADER in headers and "Detailed Test Step" in headers:
            header_index = index
            break
    if header_index is None:
        raise SystemExit(f"FAIL: {sheet_name} has no Test Case ID header row")
    header = [_cell(cell) for cell in grid[header_index]]
    rows: list[dict[str, str]] = []
    for raw in grid[header_index + 1 :]:
        row = {header[i]: _cell(raw[i] if i < len(raw) else "") for i in range(len(header)) if header[i]}
        if row.get(ID_HEADER):
            rows.append(row)
    return rows


def group_cases(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    order: list[str] = []
    grouped: dict[str, dict[str, Any]] = {}
    for row in rows:
        case_id = row.get(ID_HEADER) or ""
        if case_id not in grouped:
            order.append(case_id)
            grouped[case_id] = {
                "id": case_id,
                "title": row.get("Test Case Title") or case_id,
                "test_type": row.get("Test Type") or "",
                "priority": row.get("Priority") or "",
                "preconditions": row.get("Preconditions") or "",
                "business_process": row.get("Business Process") or "",
                "application": row.get("Application / ISV") or "",
                "test_case_description": row.get("Test Case Description") or "",
                "area_path": row.get("Area Path") or "",
                "import_title": row.get("_import_title") == "yes",
                "steps": [],
            }
        step_no = row.get("Step #") or str(len(grouped[case_id]["steps"]) + 1)
        grouped[case_id]["steps"].append(
            {
                "number": step_no,
                "action": row.get("Detailed Test Step") or "",
                "expected": row.get("Expected Result") or "",
                "data": row.get("Test Data / Input") or "",
                "owner": row.get("Step Owner") or "",
            }
        )
    cases = [grouped[case_id] for case_id in order]
    for case in cases:
        case["steps"].sort(key=lambda step: _step_sort(step["number"]))
    return cases


def _step_sort(value: str) -> tuple[int, int, str]:
    text = str(value or "").strip()
    match = re.match(r"^(TS)(\d+)$", text)
    if match:
        return (0, int(match.group(2)), text)
    try:
        return (0, int(float(text)), text)
    except ValueError:
        return (2, 10**9, text)


def _encoded_html(text: str) -> str:
    safe = html.escape(text or "", quote=False)
    return html.escape(f"<DIV><P>{safe}</P></DIV>", quote=False)


def steps_xml(steps: list[dict[str, str]]) -> str:
    last = len(steps)
    parts = [f'<steps id="0" last="{last}">']
    for index, step in enumerate(steps, start=1):
        label = str(step.get("number") or "").strip()
        action = step.get("action") or ""
        if label:
            action = f"{label}. {action}".strip()
        if step.get("data"):
            action = f"{action} Data: {step['data']}"
        parts.append(
            f'<step id="{index}" type="ActionStep">'
            f'<parameterizedString isformatted="true">{_encoded_html(action)}</parameterizedString>'
            f'<parameterizedString isformatted="true">{_encoded_html(step.get("expected") or "")}</parameterizedString>'
            "<description/>"
            "</step>"
        )
    parts.append("</steps>")
    return "".join(parts)


def case_description(case: dict[str, Any]) -> str:
    setup_label = "PreTest Setup" if case.get("import_title") else "Preconditions"
    lines = [
        f"Test case {case['id']}.",
        f"Business process: {case['business_process']}" if case["business_process"] else "",
        f"Type: {case['test_type']}" if case["test_type"] else "",
        f"Path: {case['path_type']}" if case.get("path_type") else "",
        f"Priority: {case['priority']}" if case["priority"] else "",
        f"Application: {case['application']}" if case["application"] else "",
        f"{setup_label}: {case['preconditions']}" if case["preconditions"] else "",
        case.get("test_case_description") or "",
    ]
    text = "\n".join(line for line in lines if line)
    return "<div>" + html.escape(text).replace("\n", "<br>") + "</div>"


def patch_for_case(case: dict[str, Any], requirement_urls: list[str]) -> list[dict[str, Any]]:
    if case.get("import_title"):
        title = str(case.get("title") or "")[:255]
    else:
        title = f"{case['id']} {case['title']}"[:255]
    ops: list[dict[str, Any]] = [
        {"op": "add", "path": "/fields/System.Title", "value": title},
        {"op": "add", "path": "/fields/System.Description", "value": case_description(case)},
        {"op": "add", "path": "/fields/Microsoft.VSTS.TCM.Steps", "value": steps_xml(case["steps"])},
    ]
    area_path = str(case.get("area_path") or "").strip()
    if area_path:
        ops.append({"op": "add", "path": "/fields/System.AreaPath", "value": area_path})
    for requirement_url in requirement_urls:
        ops.append(
            {
                "op": "add",
                "path": "/relations/-",
                "value": {
                    "rel": "Microsoft.VSTS.Common.TestedBy-Reverse",
                    "url": requirement_url,
                },
            }
        )
    return ops


def _ids_by_title(push: dict[str, Any], work_item_type: str) -> dict[str, int | None]:
    """Title to work item id. An existing id wins over a created id.

    Reused is read first, then skipped, then created. Two different ids in the
    same bucket leave the title unresolved (None).
    """
    buckets: dict[str, dict[str, set[int]]] = {"reused": {}, "skipped": {}, "created": {}}
    for key in ("reused", "skipped", "created"):
        for item in push.get(key) or []:
            if not isinstance(item, dict) or item.get("type") != work_item_type:
                continue
            title = str(item.get("title") or "").strip()
            if not title or item.get("id") is None:
                continue
            buckets[key].setdefault(title, set()).add(int(item["id"]))
    resolved: dict[str, int | None] = {}
    titles = set(buckets["reused"]) | set(buckets["skipped"]) | set(buckets["created"])
    for title in titles:
        reused = buckets["reused"].get(title, set())
        skipped = buckets["skipped"].get(title, set())
        created = buckets["created"].get(title, set())
        if len(reused) > 1:
            resolved[title] = None
        elif len(reused) == 1:
            resolved[title] = next(iter(reused))
        elif len(skipped) > 1:
            resolved[title] = None
        elif len(skipped) == 1:
            resolved[title] = next(iter(skipped))
        elif len(created) > 1:
            resolved[title] = None
        elif len(created) == 1:
            resolved[title] = next(iter(created))
    return resolved


def _story_title(story: dict[str, Any]) -> str:
    return str(story.get("title") or story.get("source_story_title") or "").strip()


def build_feature_links(
    stories: dict[str, Any],
    cases: list[dict[str, Any]],
    push: dict[str, Any],
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Map each test case id to one User Story id and an optional Feature id.

    The User Story id is the push-result story whose title equals this case's
    source story. source_locator wins when the case carries it. Otherwise the
    case title is source_story_title, then Business Process. The Feature id is
    that story's nearest_feature_title when that title has one id. A missing
    or duplicate Feature id still links the User Story. Two ids for the story
    title, or no story match, leave the case unlinked. Sibling stories are not
    attached. Explicit --links-json replaces this map.
    """
    feature_ids = _ids_by_title(push, "Feature")
    story_ids = _ids_by_title(push, "User Story")
    by_locator: dict[str, dict[str, Any]] = {}
    by_title: dict[str, list[dict[str, Any]]] = {}
    for story in stories.get("stories") or []:
        if not isinstance(story, dict):
            continue
        locator = str(story.get("source_locator") or "").strip()
        title = _story_title(story)
        if locator:
            by_locator[locator] = story
        if title:
            by_title.setdefault(title, []).append(story)

    links: dict[str, dict[str, Any]] = {}
    unlinked: list[str] = []
    for case in cases:
        case_id = str(case.get("id") or case.get("test_case_id") or "").strip()
        if not case_id:
            continue
        locator = str(case.get("source_locator") or "").strip()
        wanted = str(case.get("source_story_title") or case.get("business_process") or "").strip()
        story = by_locator.get(locator) if locator else None
        if story is None and wanted:
            matches = by_title.get(wanted) or []
            story = matches[0] if len(matches) == 1 else None
        title = _story_title(story) if story else ""
        story_id = story_ids.get(title) if title else None
        if story_id is None and story is not None:
            raw_story_id = str(story.get("id") or "").strip()
            if raw_story_id.isdigit():
                story_id = int(raw_story_id)
        if story is None or story_id is None:
            unlinked.append(case_id)
            continue
        feature_title = str(story.get("nearest_feature_title") or "").strip()
        feature_id = feature_ids.get(feature_title) if feature_title else None
        links[case_id] = {"feature_id": feature_id, "user_story_ids": [story_id]}
    return links, unlinked


def _normalize_link(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        feature = value.get("feature_id")
        stories = value.get("user_story_ids") or []
        return {
            "feature_id": None if feature is None else int(feature),
            "user_story_ids": [int(item) for item in stories],
        }
    return {"feature_id": int(value), "user_story_ids": []}


def load_links(path: Path | None) -> dict[str, dict[str, Any]]:
    if path is None:
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(
            "FAIL: --links-json must map a test case id to feature_id and user_story_ids"
        )
    return {str(key): _normalize_link(value) for key, value in data.items()}


def apply_explicit_links(
    cases: list[dict[str, Any]],
    raw: dict[str, dict[str, Any]],
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    links: dict[str, dict[str, Any]] = {}
    unlinked: list[str] = []
    for case in cases:
        case_id = str(case.get("id") or "")
        link = raw.get(case_id)
        story_ids = (link or {}).get("user_story_ids") or []
        if link and story_ids:
            links[case_id] = link
        else:
            unlinked.append(case_id)
    return links, unlinked


def requirement_url(org: str, project: str, work_item_id: int) -> str:
    quoted = urllib.request.quote(project)
    return f"https://dev.azure.com/{org}/{quoted}/_apis/wit/workitems/{work_item_id}"


def _relation_failure(exc: BaseException) -> bool:
    text = str(exc).lower()
    return "relation" in text or "link" in text


def create_test_case(
    token: str,
    org: str,
    project: str,
    case: dict[str, Any],
    link: dict[str, Any] | None,
) -> dict[str, Any]:
    quoted_type = urllib.request.quote("Test Case")
    quoted_project = urllib.request.quote(project)
    url = (
        f"https://dev.azure.com/{org}/{quoted_project}"
        f"/_apis/wit/workitems/${quoted_type}?api-version={_STORY.API_VERSION}"
    )
    feature_id = None if not link else link.get("feature_id")
    story_ids = [] if not link else [int(item) for item in link.get("user_story_ids") or []]
    work_item_ids: list[int] = []
    if feature_id is not None:
        work_item_ids.append(int(feature_id))
    work_item_ids.extend(story_ids)
    urls = [requirement_url(org, project, item) for item in work_item_ids]
    try:
        created = _STORY.ado_json(
            "POST", url, token, patch_for_case(case, urls), "application/json-patch+json"
        )
    except RuntimeError as exc:
        if not urls or not _relation_failure(exc):
            raise
        created = _STORY.ado_json(
            "POST",
            url,
            token,
            patch_for_case(case, []),
            "application/json-patch+json",
        )
        feature_id = None
        story_ids = []
    work_item_id = int(created["id"])
    return {
        "id": work_item_id,
        "test_case_id": case["id"],
        "title": f"{case['id']} {case['title']}",
        "step_count": len(case["steps"]),
        "feature_id": None if feature_id is None else int(feature_id),
        "user_story_ids": story_ids,
        "requirement_id": None if feature_id is None else int(feature_id),
        "url": _STORY.edit_url(org, project, work_item_id),
    }


def cases_from_rows_json(path: Path) -> list[dict[str, Any]]:
    """Load functional cases. The import title is the ADO title. ID stays blank."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    raw_cases = payload.get("cases") if isinstance(payload, dict) else payload
    if not isinstance(raw_cases, list):
        raise SystemExit("FAIL: rows JSON must contain a cases array")
    cases: list[dict[str, Any]] = []
    for case in raw_cases:
        if not isinstance(case, dict):
            continue
        title = str(case.get("test_case_title") or case.get("title") or "").strip()
        token = str(case.get("test_case_id") or title).strip()
        steps: list[dict[str, str]] = []
        for index, step in enumerate(case.get("steps") or [], start=1):
            if not isinstance(step, dict):
                continue
            steps.append(
                {
                    "number": str(step.get("step_number") or index),
                    "action": str(step.get("step_action") or step.get("detailed_test_step") or ""),
                    "expected": str(step.get("step_expected") or step.get("expected_result") or ""),
                    "data": str(step.get("test_data") or ""),
                }
            )
        description = str(case.get("description") or case.get("test_case_description") or "")
        cases.append(
            {
                "id": token,
                "title": title,
                "import_title": True,
                "test_type": str(case.get("test_type") or ""),
                "path_type": str(case.get("path_type") or ""),
                "priority": str(case.get("priority") or ""),
                "preconditions": str(case.get("pretest_setup") or case.get("preconditions") or ""),
                "business_process": str(case.get("business_process") or case.get("source_story_title") or ""),
                "application": str(case.get("application_isv") or ""),
                "test_case_description": description,
                "area_path": str(case.get("area_path") or ""),
                "source_locator": str(case.get("source_locator") or ""),
                "source_story_title": str(case.get("source_story_title") or ""),
                "steps": steps,
            }
        )
    return cases


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Push user-story test cases to Azure DevOps Test Cases.")
    parser.add_argument("--xlsx", type=Path, default=None)
    parser.add_argument(
        "--rows-json",
        type=Path,
        default=None,
        help="Functional case JSON. When set, this is the create source instead of the import sheet.",
    )
    parser.add_argument("--org", default=DEFAULT_ORG)
    parser.add_argument("--project", default=DEFAULT_PROJECT)
    parser.add_argument("--limit", type=int, default=None, help="Create at most this many test cases")
    parser.add_argument(
        "--links-json",
        type=Path,
        default=None,
        help="Map of Test Case ID to feature_id and user_story_ids; replaces the title map",
    )
    parser.add_argument("--stories-json", type=Path, default=None, help="extract-stories JSON with nearest_feature_title")
    parser.add_argument(
        "--feature-push-result",
        type=Path,
        default=None,
        help="User-story ADO push result; titles map to Feature and User Story ids",
    )
    parser.add_argument(
        "--register",
        type=Path,
        default=None,
        help="Open DQ register. Push runs only when DQ-TC-APPROVAL-001 is answered Approve or waived.",
    )
    parser.add_argument("--out", type=Path)
    parser.add_argument("--env", type=Path, default=ROOT / ".env")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.register is None:
        print(
            "FAIL: --register is required. ADO push is blocked until the package is approved or waived.",
            file=sys.stderr,
        )
        return 2
    scripts_dir = str(Path(__file__).resolve().parent)
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    from test_case_approval import allows_push, link_question, link_waived  # noqa: E402

    allowed, message = allows_push(args.register)
    if not allowed:
        print(message, file=sys.stderr)
        return 2
    if args.rows_json:
        cases = cases_from_rows_json(args.rows_json)
    elif args.xlsx:
        cases = group_cases(load_register_rows(args.xlsx))
    else:
        raise SystemExit("FAIL: pass --rows-json or --xlsx")
    if args.limit is not None:
        cases = cases[: args.limit]
    if not cases:
        raise SystemExit("FAIL: no test cases in the workbook")
    unlinked: list[str] = []
    if args.links_json:
        links, unlinked = apply_explicit_links(cases, load_links(args.links_json))
    elif args.stories_json and args.feature_push_result:
        stories = json.loads(args.stories_json.read_text(encoding="utf-8"))
        push = json.loads(args.feature_push_result.read_text(encoding="utf-8"))
        links, unlinked = build_feature_links(stories, cases, push)
    else:
        links = {}
        unlinked = [str(case["id"]) for case in cases]
    if unlinked and not link_waived(args.register):
        print(link_question(unlinked), file=sys.stderr)
        return 2
    token = _STORY.load_token(args.env)
    created = [
        create_test_case(token, args.org, args.project, case, links.get(case["id"]))
        for case in cases
    ]
    report = {
        "organization": args.org,
        "project": args.project,
        "created_count": len(created),
        "created": created,
        "unlinked_test_case_ids": unlinked,
    }
    text = json.dumps(report, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
