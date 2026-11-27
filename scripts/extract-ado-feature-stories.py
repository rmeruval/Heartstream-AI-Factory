#!/usr/bin/env python3
"""Read a Feature and its User Stories from Azure DevOps into a User Story workbook.

A supplied User Story workbook is returned as-is. This script does not call Azure DevOps
on that path. A Feature ID or Feature Name, with no workbook, is read with ADO_Token1.
The token is never printed. Create and update calls are refused.

  python scripts/extract-ado-feature-stories.py --user-story-excel <path>
  python scripts/extract-ado-feature-stories.py --feature-id <id> --project <project>
  python scripts/extract-ado-feature-stories.py --feature-name "<name>" --project <project>
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import os
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ORG = "Heartstream"
TOKEN_KEY = "ADO_Token1"
API_VERSION = "7.1"
CHILD_LINK = "System.LinkTypes.Hierarchy-Forward"
RELATED_LINK = "System.LinkTypes.Related"
ALLOWED_LINKS = {CHILD_LINK, RELATED_LINK}
SAMPLE_HEADER_CSV = ROOT / "67 - Lead Scoring & Qualification Business Process User Stories.csv"
INVALID_PATH_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')

SYSTEM_FIELD = {
    "ID": "System.Id",
    "Work Item Type": "System.WorkItemType",
    "Title": "System.Title",
    "State": "System.State",
    "Description": "System.Description",
    "Acceptance Criteria": "Microsoft.VSTS.Common.AcceptanceCriteria",
    "Area Path": "System.AreaPath",
}

Request = Callable[[str, str, dict[str, Any] | None], Any]


def _cell(value: object) -> str:
    if value is None:
        return ""
    return str(value).replace("\xa0", " ").strip()


def _env_value(key: str) -> str:
    return (os.environ.get(key) or "").strip().strip("'").strip('"')


def load_token(env_path: Path) -> str:
    """Read ADO_Token1 only. ADO_Token is a different credential and is ignored."""
    value = _env_value(TOKEN_KEY)
    if value:
        return value
    if env_path.is_file():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            key, raw = stripped.split("=", 1)
            if key.strip() != TOKEN_KEY:
                continue
            token = raw.strip().strip("'").strip('"')
            if token:
                return token
    raise SystemExit(
        "FAIL: ADO_Token1 missing. Set ADO_Token1 in .env or the environment. The token is not printed."
    )


def _safe_error(detail: str) -> str:
    text = re.sub(r"(?i)(token|pat|authorization)[=:]\s*\S+", r"\1=<redacted>", detail)
    return text[:500]


def assert_read_only(method: str, url: str) -> None:
    """Allow WIQL, work-item batch read, and the fields list. Refuse every other call."""
    verb = method.upper()
    path = urllib.parse.urlparse(url).path.rstrip("/").lower()
    if verb not in {"GET", "POST"} or "workitems/$" in path:
        raise SystemExit("FAIL: Azure DevOps call refused.")
    if verb == "POST" and (
        path.endswith("/_apis/wit/wiql") or path.endswith("/_apis/wit/workitemsbatch")
    ):
        return
    if verb == "GET" and path.endswith("/_apis/wit/fields"):
        return
    raise SystemExit("FAIL: Azure DevOps call refused.")


def guarded_request(
    method: str,
    url: str,
    transport: Request,
    body: dict[str, Any] | None = None,
) -> Any:
    assert_read_only(method, url)
    return transport(method, url, body)


def ado_json(method: str, url: str, token: str, body: Any | None = None) -> Any:
    assert_read_only(method, url)
    basic = base64.b64encode(f":{token}".encode()).decode()
    command = [
        "curl",
        "-sS",
        "-X",
        method,
        url,
        "-H",
        f"Authorization: Basic {basic}",
    ]
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        command.extend(["-H", "Content-Type: application/json", "--data-binary", "@-"])
    command.extend(["-w", "\n%{http_code}"])
    completed = subprocess.run(command, input=data, capture_output=True)
    if completed.returncode != 0:
        detail = completed.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(f"request failed: {_safe_error(detail)}")
    raw = completed.stdout.decode("utf-8")
    payload, _, code_text = raw.rpartition("\n")
    code = int(code_text or "0")
    if code >= 400:
        raise RuntimeError(f"HTTP {code}: {_safe_error(payload)}")
    return json.loads(payload) if payload else {}


def select_source(
    user_story_excel: str | None,
    feature_id: str | None,
    feature_name: str | None,
) -> dict[str, Any]:
    """Workbook wins. Otherwise one of Feature ID or Feature Name starts a read."""
    excel = _cell(user_story_excel)
    feature = _cell(feature_id)
    name = _cell(feature_name)
    if excel:
        return {"branch": "workbook", "ado": False, "user_story_excel": excel}
    if feature or name:
        return {
            "branch": "feature",
            "ado": True,
            "feature_id": feature,
            "feature_name": "" if feature else name,
        }
    raise SystemExit(
        "FAIL: missing_required_input. Provide a User Story workbook, a Feature ID, or a Feature Name."
    )


def sanitize_feature_name(name: str) -> str:
    cleaned = INVALID_PATH_CHARS.sub("_", _cell(name)).strip(" .")
    return cleaned or "feature"


def workbook_path(out_dir: Path, feature_name: str) -> Path:
    safe = sanitize_feature_name(feature_name)
    return out_dir / safe / f"{safe}.xlsx"


def load_headers(path: Path) -> list[str]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        headers = [_cell(cell) for cell in next(csv.reader(handle))]
    if "ID" not in headers or "Work Item Type" not in headers or "Title" not in headers:
        raise SystemExit("FAIL: header row is missing ID, Work Item Type, or Title.")
    return headers


def wiql_escape(value: str) -> str:
    return value.replace("'", "''")


def project_url(org: str, project: str, suffix: str) -> str:
    quoted = urllib.parse.quote(project, safe="")
    return f"https://dev.azure.com/{urllib.parse.quote(org, safe='')}/{quoted}{suffix}"


def feature_wiql(project: str, feature_id: str, feature_name: str) -> str:
    project_literal = wiql_escape(project)
    query = (
        "SELECT [System.Id] FROM WorkItems "
        f"WHERE [System.TeamProject] = '{project_literal}' "
        "AND [System.WorkItemType] = 'Feature' "
    )
    if feature_id:
        if not feature_id.isdigit():
            raise SystemExit("FAIL: feature_id must be an integer.")
        return query + f"AND [System.Id] = {int(feature_id)}"
    return query + f"AND [System.Title] = '{wiql_escape(feature_name)}'"


def story_link_wiql(project: str, feature_id: int) -> str:
    project_literal = wiql_escape(project)
    return (
        "SELECT [System.Id] FROM WorkItemLinks "
        f"WHERE [Source].[System.TeamProject] = '{project_literal}' "
        f"AND [Source].[System.Id] = {int(feature_id)} "
        "AND [Source].[System.WorkItemType] = 'Feature' "
        "AND [System.Links.LinkType] IN "
        "('System.LinkTypes.Hierarchy-Forward', 'System.LinkTypes.Related') "
        "AND [Target].[System.WorkItemType] = 'User Story' "
        "AND [Target].[System.State] <> 'Removed' "
        "MODE (MustContain)"
    )


def wiql_work_item_ids(payload: dict[str, Any]) -> list[int]:
    ids: list[int] = []
    for item in payload.get("workItems") or []:
        if isinstance(item, dict) and item.get("id") is not None:
            ids.append(int(item["id"]))
    return ids


def relation_story_ids(payload: dict[str, Any], feature_id: int) -> list[int]:
    """Keep Child and Related targets of this Feature. Drop every other link type."""
    ids: list[int] = []
    seen: set[int] = set()
    for rel in payload.get("workItemRelations") or []:
        if not isinstance(rel, dict) or str(rel.get("rel") or "") not in ALLOWED_LINKS:
            continue
        source = rel.get("source") or {}
        target = rel.get("target") or {}
        if int(source.get("id") or 0) != int(feature_id):
            continue
        target_id = int(target.get("id") or 0)
        if target_id and target_id not in seen:
            seen.add(target_id)
            ids.append(target_id)
    return ids


def field_reference_map(fields_payload: dict[str, Any], headers: list[str]) -> dict[str, str]:
    by_name: dict[str, str] = {}
    for field in fields_payload.get("value") or []:
        if not isinstance(field, dict):
            continue
        name = _cell(field.get("name"))
        ref = _cell(field.get("referenceName"))
        if name and ref:
            by_name[name.casefold()] = ref
    mapping: dict[str, str] = {}
    for header in headers:
        if not header or header == "Parent":
            continue
        if header in SYSTEM_FIELD:
            mapping[header] = SYSTEM_FIELD[header]
            continue
        ref = by_name.get(header.casefold())
        if not ref:
            stripped = re.sub(r"\d+$", "", header).strip()
            if stripped and stripped.casefold() != header.casefold():
                ref = by_name.get(stripped.casefold(), "")
        if ref:
            mapping[header] = ref
    return mapping


def batch_field_refs(field_map: dict[str, str]) -> list[str]:
    refs = [
        "System.Id",
        "System.WorkItemType",
        "System.Title",
        "System.State",
        "System.Description",
        "Microsoft.VSTS.Common.AcceptanceCriteria",
        "System.AreaPath",
    ]
    for ref in field_map.values():
        if ref not in refs:
            refs.append(ref)
    return refs


def batch_items(
    request: Request,
    org: str,
    project: str,
    ids: list[int],
    field_refs: list[str],
) -> list[dict[str, Any]]:
    if not ids:
        return []
    url = project_url(org, project, f"/_apis/wit/workitemsbatch?api-version={API_VERSION}")
    found: list[dict[str, Any]] = []
    for start in range(0, len(ids), 200):
        payload = request(
            "POST",
            url,
            {"ids": ids[start : start + 200], "fields": field_refs},
        )
        for item in (payload or {}).get("value") or []:
            if isinstance(item, dict) and item.get("id") is not None:
                found.append(item)
    return found


def keep_story(item: dict[str, Any]) -> bool:
    fields = item.get("fields") or {}
    return (
        _cell(fields.get("System.WorkItemType")) == "User Story"
        and _cell(fields.get("System.State")) != "Removed"
    )


def _field_text(fields: dict[str, Any], ref: str) -> str:
    if not ref:
        return ""
    value = fields.get(ref)
    if value is None:
        return ""
    if isinstance(value, dict):
        return _cell(value.get("displayName") or value.get("uniqueName"))
    return str(value)


def row_from_item(
    headers: list[str],
    item: dict[str, Any],
    field_map: dict[str, str],
    parent: str,
) -> dict[str, str]:
    fields = item.get("fields") or {}
    if "System.Id" not in fields and item.get("id") is not None:
        fields = {**fields, "System.Id": item["id"]}
    row = {header: "" for header in headers}
    if "Parent" in row:
        row["Parent"] = parent
    for header, ref in field_map.items():
        if header in row:
            row[header] = _field_text(fields, ref)
    if "ID" in row and not row["ID"]:
        row["ID"] = _cell(item.get("id"))
    return row


def build_rows(
    headers: list[str],
    feature: dict[str, Any],
    stories: list[dict[str, Any]],
    field_map: dict[str, str],
) -> list[dict[str, str]]:
    feature_id = _cell(feature.get("id"))
    rows = [row_from_item(headers, feature, field_map, parent="")]
    for story in stories:
        rows.append(row_from_item(headers, story, field_map, parent=feature_id))
    return rows


def write_xlsx(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
    from openpyxl import Workbook

    path.parent.mkdir(parents=True, exist_ok=True)
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "User Stories"
    sheet.append(headers)
    for row in rows:
        sheet.append([row.get(header, "") for header in headers])
    workbook.save(path)


def resolve_feature_ids(payload: dict[str, Any], feature_id: str, feature_name: str) -> list[int]:
    ids = wiql_work_item_ids(payload)
    if feature_id and not ids:
        raise SystemExit(f"FAIL: Feature {feature_id} was not found.")
    if not feature_id and not ids:
        raise SystemExit(f"FAIL: no Feature titled {feature_name!r}.")
    if not feature_id and len(ids) > 1:
        listed = ", ".join(str(item_id) for item_id in ids)
        raise SystemExit(f"FAIL: several Features titled {feature_name!r}. Ids: {listed}.")
    return ids


def extract_feature(
    *,
    request: Request,
    org: str,
    project: str,
    feature_id: str,
    feature_name: str,
    headers: list[str],
    out_dir: Path,
) -> dict[str, Any]:
    fields_url = project_url(org, project, f"/_apis/wit/fields?api-version={API_VERSION}")
    fields_payload = request("GET", fields_url, None)
    field_map = field_reference_map(fields_payload or {}, headers)
    wiql_url = project_url(org, project, f"/_apis/wit/wiql?api-version={API_VERSION}")
    feature_payload = request(
        "POST",
        wiql_url,
        {"query": feature_wiql(project, feature_id, feature_name)},
    )
    ids = resolve_feature_ids(feature_payload or {}, feature_id, feature_name)
    refs = batch_field_refs(field_map)
    features = batch_items(request, org, project, ids[:1], refs)
    if not features:
        raise SystemExit("FAIL: Feature fields were not returned.")
    feature = features[0]
    title = _field_text(feature.get("fields") or {}, "System.Title") or feature_name or f"Feature {feature.get('id')}"
    link_payload = request(
        "POST",
        wiql_url,
        {"query": story_link_wiql(project, int(feature["id"]))},
    )
    story_ids = relation_story_ids(link_payload or {}, int(feature["id"]))
    stories = [
        item
        for item in batch_items(request, org, project, story_ids, refs)
        if keep_story(item)
    ]
    by_id = {int(item["id"]): item for item in stories}
    ordered = [by_id[item_id] for item_id in story_ids if item_id in by_id]
    rows = build_rows(headers, feature, ordered, field_map)
    path = workbook_path(out_dir, title)
    write_xlsx(path, headers, rows)
    return {
        "branch": "feature",
        "ado": True,
        "user_story_excel": str(path),
        "feature_id": int(feature["id"]),
        "feature_name": title,
        "story_count": len(ordered),
    }


def resolve_user_story_excel(
    *,
    user_story_excel: str | None = None,
    feature_id: str | None = None,
    feature_name: str | None = None,
    org: str = DEFAULT_ORG,
    project: str = "",
    out_dir: Path | None = None,
    headers: list[str] | None = None,
    request: Request | None = None,
) -> dict[str, Any]:
    choice = select_source(user_story_excel, feature_id, feature_name)
    if not choice["ado"]:
        return choice
    if not _cell(project):
        raise SystemExit("FAIL: --project is required when extracting a Feature.")
    if request is None:
        raise SystemExit("FAIL: Azure DevOps client is missing.")
    if not headers:
        raise SystemExit("FAIL: workbook headers are missing.")
    return extract_feature(
        request=request,
        org=org,
        project=_cell(project),
        feature_id=_cell(choice.get("feature_id")),
        feature_name=_cell(choice.get("feature_name")),
        headers=headers,
        out_dir=out_dir or (ROOT / "inputs"),
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Return a User Story workbook, or read one Feature from Azure DevOps."
    )
    parser.add_argument("--user-story-excel", help="Existing User Story .xlsx or .csv")
    parser.add_argument("--feature-id", help="Azure DevOps Feature ID")
    parser.add_argument("--feature-name", help="Azure DevOps Feature title")
    parser.add_argument("--org", default=DEFAULT_ORG)
    parser.add_argument("--project", default="", help="Required when no workbook is supplied")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "inputs")
    parser.add_argument("--header-csv", type=Path, default=SAMPLE_HEADER_CSV)
    parser.add_argument("--env", type=Path, default=ROOT / ".env")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    choice = select_source(args.user_story_excel, args.feature_id, args.feature_name)
    if not choice["ado"]:
        print(json.dumps(choice))
        return 0
    if not _cell(args.project):
        raise SystemExit("FAIL: --project is required when extracting a Feature.")
    token = load_token(args.env)
    headers = load_headers(args.header_csv)

    def request(method: str, url: str, body: dict[str, Any] | None = None) -> Any:
        return ado_json(method, url, token, body)

    result = extract_feature(
        request=request,
        org=_cell(args.org) or DEFAULT_ORG,
        project=_cell(args.project),
        feature_id=_cell(choice.get("feature_id")),
        feature_name=_cell(choice.get("feature_name")),
        headers=headers,
        out_dir=args.out_dir,
    )
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
