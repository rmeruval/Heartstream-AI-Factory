#!/usr/bin/env python3
"""Upload Playwright execution Status and Actual Result to existing ADO Test Cases.

Does not create Test Cases and does not patch Microsoft.VSTS.TCM.Steps.
The default upload adds one Pass or Fail tag on the Test Case work item and
posts the case Actual Result as a Discussion comment. It does not tag each
PS step and it does not post a Test Plans run.

publish() still builds that Test Plans run. It is stashed: main does not call
it. Do not delete it.

Reads ADO_Token the same way as push-test-cases-to-ado.py. Never prints the token.
Refuses to post unless DQ-TC-EXEC-APPROVAL-001 is Approve or waived.

    python scripts/push-test-execution-to-ado.py \
        --xlsx artifacts/intake/test_cases/<date>-msd-e2e-test-cases.xlsx \
        --push-result artifacts/intake/test_cases/<date>-ado-test-case-push-result.json \
        --register artifacts/intake/execution_results/<date>-playwright-execution-open-dq.json \
        --observations artifacts/intake/execution_results/<date>-playwright-execution-results.json \
        --case-id TC01-P01 \
        --out artifacts/intake/execution_results/<date>-ado-test-execution-push-result.json
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
import urllib.parse
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ORG = "msnazar"
DEFAULT_PROJECT = "Heartstream_agile"
API_VERSION = "7.1"
PASS = "Pass"
FAIL = "Fail / Blocked"
NOT_RUN = "Not Run"
OUTCOME = {PASS: "Passed", FAIL: "Failed", NOT_RUN: "NotExecuted"}
TAG_PASS = "Pass"
TAG_FAIL = "Fail"
OUTCOME_TAGS = frozenset({TAG_PASS, TAG_FAIL, "Passed", "Failed"})
COMMENTS_API = "7.1-preview.4"

_STORY_SPEC = importlib.util.spec_from_file_location(
    "push_user_stories_to_ado",
    ROOT / "scripts" / "push-user-stories-to-ado.py",
)
_STORY = importlib.util.module_from_spec(_STORY_SPEC)
assert _STORY_SPEC and _STORY_SPEC.loader
_STORY_SPEC.loader.exec_module(_STORY)

_CASE_SPEC = importlib.util.spec_from_file_location(
    "push_test_cases_to_ado",
    ROOT / "scripts" / "push-test-cases-to-ado.py",
)
_CASES = importlib.util.module_from_spec(_CASE_SPEC)
assert _CASE_SPEC and _CASE_SPEC.loader
_CASE_SPEC.loader.exec_module(_CASES)

_APPROVAL_SPEC = importlib.util.spec_from_file_location(
    "test_execution_approval",
    ROOT / "scripts" / "test_execution_approval.py",
)
_APPROVAL = importlib.util.module_from_spec(_APPROVAL_SPEC)
assert _APPROVAL_SPEC and _APPROVAL_SPEC.loader
_APPROVAL_SPEC.loader.exec_module(_APPROVAL)

Poster = Callable[[str, str, Any], Any]


class UploadError(ValueError):
    """The execution results cannot be posted."""


_INTEGER_STEP = re.compile(r"^[1-9]\d*$")
BLOCKED_MARKER = "Execution Status: Blocked - Pending Clarification"


def _step_sort(value: str) -> tuple[int, int, str]:
    text = str(value or "").strip()
    match = re.match(r"^(TS)(\d+)$", text)
    if match:
        return (0, int(match.group(2)), text)
    if _INTEGER_STEP.fullmatch(text):
        return (0, int(text), text)
    return (2, 10**9, text)


def ids_by_case(push: dict[str, Any]) -> tuple[dict[str, int], list[str]]:
    found: dict[str, set[int]] = {}
    for item in push.get("created") or []:
        if not isinstance(item, dict):
            continue
        case_id = str(item.get("test_case_id") or "").strip()
        work_item_id = item.get("id")
        if not case_id or work_item_id is None:
            continue
        found.setdefault(case_id, set()).add(int(work_item_id))
    resolved: dict[str, int] = {}
    ambiguous: list[str] = []
    for case_id, work_item_ids in found.items():
        if len(work_item_ids) == 1:
            resolved[case_id] = next(iter(work_item_ids))
        else:
            ambiguous.append(case_id)
    return resolved, ambiguous


def cases_from_register(rows: list[dict[str, str]], case_ids: list[str]) -> list[dict[str, Any]]:
    wanted = list(dict.fromkeys(case_ids))
    grouped: dict[str, dict[str, Any]] = {}
    for row in rows:
        if BLOCKED_MARKER in (row.get("Test Case Description") or ""):
            continue
        case_id = row.get("Test Case ID") or ""
        if case_id not in wanted:
            continue
        case = grouped.setdefault(
            case_id,
            {"id": case_id, "title": row.get("Test Case Title") or case_id, "steps": []},
        )
        if row.get("Test Case Title"):
            case["title"] = row["Test Case Title"]
        label = (row.get("Step #") or "").strip()
        if label.endswith(".0") and label[:-2].isdigit():
            label = str(int(float(label)))
        match = re.match(r"^(TS)", label)
        integer = bool(_INTEGER_STEP.fullmatch(label))
        case["steps"].append(
            {
                "number": label,
                "band": match.group(1) if match else ("STEP" if integer else ""),
                "status": (row.get("Status") or "").strip() or NOT_RUN,
                "actual_result": (row.get("Actual Result") or "").strip(),
            }
        )
    missing = [case_id for case_id in wanted if case_id not in grouped]
    if missing:
        raise UploadError("Test Case ID is not on the register: " + ", ".join(missing))
    cases = [grouped[case_id] for case_id in wanted]
    for case in cases:
        case["steps"].sort(key=lambda step: _step_sort(step["number"]))
        executed_ts = any(step["band"] == "TS" and step["status"] in {PASS, FAIL} for step in case["steps"])
        sheet_steps = any(step["band"] == "STEP" for step in case["steps"])
        if not executed_ts and not sheet_steps:
            raise UploadError(f"{case['id']} has no executed TS row")
    return cases


def case_outcome(steps: list[dict[str, str]]) -> str:
    playwright = [step for step in steps if step["band"] == "TS"]
    if any(step["status"] == FAIL for step in playwright):
        return "Failed"
    if playwright and all(step["status"] == PASS for step in playwright):
        return "Passed"
    raise UploadError("executed case has a TS row that is not Pass or Fail / Blocked")


def action_results(steps: list[dict[str, str]]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for index, step in enumerate(steps, start=1):
        if step["status"] not in OUTCOME:
            raise UploadError(f"{step['number']} has Status {step['status'] or '(empty)'}")
        comment = ""
        if step["band"] == "TS":
            comment = step["actual_result"]
        results.append(
            {
                "actionPath": f"{index:08d}",
                "iterationId": 1,
                "stepIdentifier": str(index),
                "outcome": OUTCOME[step["status"]],
                "comment": comment,
            }
        )
    return results


def result_body(case: dict[str, Any], work_item_id: int) -> dict[str, Any]:
    outcome = case_outcome(case["steps"])
    return {
        "testCase": {"id": str(work_item_id)},
        "testCaseId": work_item_id,
        "automatedTestName": case["id"],
        "testCaseTitle": case["title"],
        "outcome": outcome,
        "state": "Completed",
        "iterationDetails": [
            {
                "id": 1,
                "outcome": outcome,
                "actionResults": action_results(case["steps"]),
            }
        ],
    }


def build_payload(
    cases: list[dict[str, Any]],
    work_item_ids: dict[str, int],
    ambiguous: list[str],
) -> list[dict[str, Any]]:
    blocked = [
        case["id"]
        for case in cases
        if case["id"] in ambiguous or case["id"] not in work_item_ids
    ]
    if blocked:
        raise UploadError(
            "These executed test cases have no single Azure DevOps Test Case id: " + ", ".join(blocked)
        )
    return [result_body(case, work_item_ids[case["id"]]) for case in cases]


def publish(
    org: str,
    project: str,
    run_name: str,
    results: list[dict[str, Any]],
    poster: Poster,
) -> dict[str, Any]:
    """Stashed Test Plans run publisher. main does not call this. Do not delete it."""
    quoted = urllib.parse.quote(project)
    runs = f"https://dev.azure.com/{org}/{quoted}/_apis/test/runs"
    created = poster("POST", f"{runs}?api-version={API_VERSION}", {"name": run_name, "automated": True, "state": "InProgress"})
    run_id = int(created["id"])
    poster("POST", f"{runs}/{run_id}/results?api-version={API_VERSION}", results)
    poster("PATCH", f"{runs}/{run_id}?api-version={API_VERSION}", {"state": "Completed"})
    return {"run_id": run_id, "result_count": len(results)}


def case_tag(status: str) -> str:
    """One tag for the Test Case. Does not inspect PS steps."""
    text = (status or "").strip()
    if text == PASS:
        return TAG_PASS
    if text in {FAIL, "Fail"}:
        return TAG_FAIL
    raise UploadError(f"test case status {text or '(empty)'} is not Pass or Fail")


def merge_tags(existing: str, new_tag: str) -> str:
    parts = [part.strip() for part in str(existing or "").split(";")]
    kept = [part for part in parts if part and part not in OUTCOME_TAGS]
    kept.append(new_tag)
    return "; ".join(kept)


def comment_html(actual_result: str) -> str:
    lines = [line.strip() for line in str(actual_result or "").splitlines() if line.strip()]
    if not lines:
        raise UploadError("Actual Result is empty")
    items: list[str] = []
    for line in lines:
        text = line[2:].strip() if line.startswith("- ") else line
        if not text:
            raise UploadError("Actual Result pointer is empty")
        items.append("<li>" + html.escape(text) + "</li>")
    return "<ul>" + "".join(items) + "</ul>"


def load_observations(path: Path) -> dict[str, dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    raw = data.get("observations") if isinstance(data, dict) else data
    if not isinstance(raw, list):
        raise UploadError("observations JSON must be a list or {observations: [...]}")
    found: dict[str, dict[str, str]] = {}
    for item in raw:
        if not isinstance(item, dict):
            raise UploadError("each observation must be an object")
        case_id = str(item.get("test_case_id") or "").strip()
        if not case_id:
            raise UploadError("observation test_case_id is empty")
        if case_id in found:
            raise UploadError(f"duplicate observation for {case_id}")
        found[case_id] = {
            "pass_fail_status": str(item.get("pass_fail_status") or "").strip(),
            "actual_result": str(item.get("actual_result") or "").strip(),
        }
    return found


def build_work_item_updates(
    cases: list[dict[str, Any]],
    work_item_ids: dict[str, int],
    ambiguous: list[str],
    observations: dict[str, dict[str, str]],
) -> list[dict[str, Any]]:
    blocked = [
        case["id"]
        for case in cases
        if case["id"] in ambiguous or case["id"] not in work_item_ids
    ]
    if blocked:
        raise UploadError(
            "These executed test cases have no single Azure DevOps Test Case id: " + ", ".join(blocked)
        )
    updates: list[dict[str, Any]] = []
    for case in cases:
        observed = observations.get(case["id"])
        if observed is None:
            raise UploadError(f"{case['id']} has no observation")
        updates.append(
            {
                "test_case_id": case["id"],
                "ado_id": work_item_ids[case["id"]],
                "tag": case_tag(observed["pass_fail_status"]),
                "actual_result": observed["actual_result"],
            }
        )
    return updates


def _tag_state(work_item: Any) -> tuple[bool, str]:
    fields = work_item.get("fields") if isinstance(work_item, dict) else None
    if not isinstance(fields, dict) or "System.Tags" not in fields:
        return False, ""
    return True, str(fields.get("System.Tags") or "")


def publish_work_items(
    org: str,
    project: str,
    updates: list[dict[str, Any]],
    poster: Callable[[str, str, Any, str | None], Any],
) -> list[dict[str, Any]]:
    quoted = urllib.parse.quote(project)
    posted: list[dict[str, Any]] = []
    for update in updates:
        work_item_id = int(update["ado_id"])
        item_url = (
            f"https://dev.azure.com/{org}/{quoted}/_apis/wit/workitems/{work_item_id}"
            f"?api-version={API_VERSION}"
        )
        has_tags, existing = _tag_state(poster("GET", item_url, None, None))
        patch = [
            {
                "op": "replace" if has_tags else "add",
                "path": "/fields/System.Tags",
                "value": merge_tags(existing, update["tag"]),
            }
        ]
        poster("PATCH", item_url, patch, "application/json-patch+json")
        comment_url = (
            f"https://dev.azure.com/{org}/{quoted}/_apis/wit/workItems/{work_item_id}/comments"
            f"?api-version={COMMENTS_API}"
        )
        created = poster("POST", comment_url, {"text": comment_html(update["actual_result"])}, "application/json")
        if not isinstance(created, dict) or created.get("id") is None:
            raise UploadError(f"{update['test_case_id']} discussion comment was not created")
        posted.append(
            {
                "test_case_id": update["test_case_id"],
                "ado_id": work_item_id,
                "tag": update["tag"],
                "comment_id": int(created["id"]),
            }
        )
    return posted


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post Playwright execution results to existing ADO Test Cases.")
    parser.add_argument("--xlsx", type=Path, required=True)
    parser.add_argument("--push-result", type=Path, required=True)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument("--observations", type=Path, required=True)
    parser.add_argument("--case-id", action="append", default=[])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--org", default=DEFAULT_ORG)
    parser.add_argument("--project", default=DEFAULT_PROJECT)
    parser.add_argument("--env", type=Path, default=ROOT / ".env")
    args = parser.parse_args(argv)

    allowed, message = _APPROVAL.allows_upload(args.register)
    if not allowed:
        print(message, file=sys.stderr)
        return 2
    case_ids = [item.strip() for item in args.case_id if item.strip()]
    if not case_ids:
        print("At least one --case-id is required.", file=sys.stderr)
        return 2
    try:
        cases = cases_from_register(_CASES.load_register_rows(args.xlsx), case_ids)
        push = json.loads(args.push_result.read_text(encoding="utf-8"))
        work_item_ids, ambiguous = ids_by_case(push)
        observations = load_observations(args.observations)
        updates = build_work_item_updates(cases, work_item_ids, ambiguous, observations)
    except (UploadError, OSError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2

    token = _STORY.load_token(args.env)

    def poster(method: str, url: str, body: Any, content_type: str | None = None) -> Any:
        return _STORY.ado_json(method, url, token, body, content_type or "application/json")

    try:
        posted = publish_work_items(args.org, args.project, updates, poster)
    except (UploadError, RuntimeError, KeyError, TypeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    report = {
        "method": "work_item",
        "organization": args.org,
        "project": args.project,
        "source_xlsx": str(args.xlsx),
        "cases": posted,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {len(posted)} test case(s) with a Pass or Fail tag and a discussion comment.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
