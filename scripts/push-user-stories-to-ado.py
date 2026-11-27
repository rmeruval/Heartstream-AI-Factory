#!/usr/bin/env python3
"""Create Azure DevOps work items from a user-story workbook or rows JSON.

Reads the PAT from the environment or from .env (ADO_Token). Never prints the token.

  python scripts/push-user-stories-to-ado.py --xlsx <file> --reconcile --out artifacts/intake/user_stories/<date>-ado-push-preview.json
  python scripts/push-user-stories-to-ado.py --xlsx <file> --approval artifacts/intake/user_stories/<date>-ado-push-approval.json --out artifacts/intake/user_stories/<date>-ado-push-result.json

--reconcile only reads Azure DevOps. Creating work items requires --approval.
decision must be approve, operator_phrase must be approve or yes, and preview_sha256
must match the current reconcile preview. A Feature with the same normalized title
is reused. Existing work items are not edited.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import html as html_lib
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ORG = "msnazar"
DEFAULT_PROJECT = "Heartstream_agile"
API_VERSION = "7.1"
TOKEN_KEYS = ("ADO_Token", "ADO_PAT", "AZURE_DEVOPS_PAT")
EXCERPT_LIMIT = 240
APPROVAL_PHRASES = {"approve", "yes"}

TITLE_BY_TYPE = {
    "Workshop": "Title 1",
    "Epic": "Title 1",
    "Feature": "Title 2",
    "User Story": "Title 3",
    "Issue": "Title 3",
    "Risk": "Title 3",
    "Task": "Title 3",
    "Test Case": "Title 3",
}

# Heartstream_agile uses the Agile process: Epic, Feature, User Story, Bug, Task, Issue, Test Case.
# Workshop and Risk are workbook types only. Workshop is created as Epic. Risk is created as Issue.
ADO_TYPE = {
    "Workshop": "Epic",
    "Epic": "Epic",
    "Feature": "Feature",
    "User Story": "User Story",
    "Issue": "Issue",
    "Risk": "Issue",
    "Task": "Task",
    "Test Case": "Test Case",
}
PARENT_OF = {
    "Feature": "Workshop",
    "User Story": "Feature",
    "Test Case": "Feature",
    "Task": "Feature",
    "Issue": "Workshop",
    "Risk": "Workshop",
}


def load_token(env_path: Path) -> str:
    for key in TOKEN_KEYS:
        value = _env_value(key)
        if value:
            return value
    if env_path.is_file():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            key, raw = stripped.split("=", 1)
            if key.strip() not in TOKEN_KEYS:
                continue
            token = raw.strip().strip("'").strip('"')
            if token:
                return token
    raise SystemExit(
        "FAIL: ADO token missing. Set ADO_Token in .env or the environment. The token is not printed."
    )


def _env_value(key: str) -> str:
    return (os.environ.get(key) or "").strip().strip("'").strip('"')


def _cell(value: object) -> str:
    if value is None:
        return ""
    return str(value).replace("\xa0", " ").strip()


def load_rows_xlsx(path: Path) -> list[dict[str, str]]:
    from openpyxl import load_workbook

    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb.active
    grid = list(ws.iter_rows(values_only=True))
    wb.close()
    if not grid:
        return []
    header = [_cell(c) for c in grid[0]]
    rows: list[dict[str, str]] = []
    for raw in grid[1:]:
        row = {header[i]: _cell(raw[i] if i < len(raw) else "") for i in range(len(header)) if header[i]}
        if any(row.values()):
            rows.append(row)
    return rows


def load_rows_json(path: Path) -> list[dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("rows") or data.get("stories") or []
    if not isinstance(data, list):
        raise SystemExit("FAIL: JSON must be an array of row objects")
    rows: list[dict[str, str]] = []
    for item in data:
        if isinstance(item, dict):
            rows.append({str(k): _cell(v) for k, v in item.items()})
    return rows


def row_title(row: dict[str, str]) -> str:
    wit = row.get("Work Item Type") or ""
    preferred = TITLE_BY_TYPE.get(wit, "")
    for key in (preferred, "Title 3", "Title 2", "Title 1", "Title"):
        if key and row.get(key):
            return row[key]
    return ""


def html_text(value: str) -> str:
    text = value.strip()
    if not text:
        return ""
    if text.lstrip().startswith("<"):
        return text
    escaped = (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )
    return "<div>" + escaped.replace("\n", "<br>") + "</div>"


def select_rows(rows: list[dict[str, str]], limit: int | None) -> list[dict[str, str]]:
    usable = [row for row in rows if (row.get("Work Item Type") or "") and row_title(row)]
    if limit is None:
        return usable
    return _parents_for_selected_stories(usable, limit)


def _parents_for_selected_stories(rows: list[dict[str, str]], limit: int) -> list[dict[str, str]]:
    story_indexes = [i for i, row in enumerate(rows) if row.get("Work Item Type") == "User Story"]
    chosen = set(story_indexes[:limit])
    needed: set[int] = set(chosen)
    for index in chosen:
        feature_at = None
        workshop_at = None
        for earlier in range(index - 1, -1, -1):
            wit = rows[earlier].get("Work Item Type")
            if feature_at is None and wit == "Feature":
                feature_at = earlier
            if workshop_at is None and wit == "Workshop":
                workshop_at = earlier
            if feature_at is not None and workshop_at is not None:
                break
        if feature_at is not None:
            needed.add(feature_at)
        if workshop_at is not None:
            needed.add(workshop_at)
    return [row for i, row in enumerate(rows) if i in needed]


def patch_document(row: dict[str, str], parent_url: str | None, skip_fields: set[str]) -> list[dict[str, Any]]:
    title = row_title(row)
    ops: list[dict[str, Any]] = [
        {"op": "add", "path": "/fields/System.Title", "value": title[:255]},
    ]
    description = row.get("Description") or ""
    if description and "System.Description" not in skip_fields:
        ops.append({"op": "add", "path": "/fields/System.Description", "value": html_text(description)})
    criteria = row.get("Acceptance Criteria") or ""
    if criteria and "Microsoft.VSTS.Common.AcceptanceCriteria" not in skip_fields:
        ops.append(
            {
                "op": "add",
                "path": "/fields/Microsoft.VSTS.Common.AcceptanceCriteria",
                "value": html_text(criteria),
            }
        )
    state = row.get("State") or ""
    if state and "System.State" not in skip_fields:
        ops.append({"op": "add", "path": "/fields/System.State", "value": state})
    area = row.get("Area Path") or ""
    if area and "System.AreaPath" not in skip_fields:
        ops.append({"op": "add", "path": "/fields/System.AreaPath", "value": area})
    if parent_url:
        ops.append(
            {
                "op": "add",
                "path": "/relations/-",
                "value": {
                    "rel": "System.LinkTypes.Hierarchy-Reverse",
                    "url": parent_url,
                },
            }
        )
    return ops


def ado_json(method: str, url: str, token: str, body: Any | None = None, content_type: str | None = None) -> Any:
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
        command.extend(
            [
                "-H",
                f"Content-Type: {content_type or 'application/json'}",
                "--data-binary",
                "@-",
            ]
        )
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


def _safe_error(detail: str) -> str:
    text = re.sub(r"(?i)(token|pat|authorization)[=:]\s*\S+", r"\1=<redacted>", detail)
    return text[:500]


def create_work_item(
    token: str,
    org: str,
    project: str,
    wit: str,
    row: dict[str, str],
    parent_url: str | None,
) -> dict[str, Any]:
    quoted = urllib.request.quote(wit)
    url = (
        f"https://dev.azure.com/{org}/{urllib.request.quote(project)}"
        f"/_apis/wit/workitems/${quoted}?api-version={API_VERSION}"
    )
    skip: set[str] = set()
    last_error = ""
    for _ in range(4):
        try:
            created = ado_json(
                "POST",
                url,
                token,
                patch_document(row, parent_url, skip),
                "application/json-patch+json",
            )
            return created
        except RuntimeError as exc:
            last_error = str(exc)
            if parent_url and any(word in last_error.lower() for word in ("relation", "link", "hierarchy")):
                parent_url = None
                continue
            dropped = _field_to_drop(last_error)
            if dropped is None or dropped in skip:
                break
            skip.add(dropped)
    raise RuntimeError(last_error)


def _field_to_drop(message: str) -> str | None:
    lower = message.lower()
    if "system.areapath" in lower or "area path" in lower:
        return "System.AreaPath"
    if "system.state" in lower or "state" in lower and "invalid" in lower:
        return "System.State"
    if "acceptancecriteria" in lower or "acceptance criteria" in lower:
        return "Microsoft.VSTS.Common.AcceptanceCriteria"
    if "system.description" in lower:
        return "System.Description"
    return None


def edit_url(org: str, project: str, work_item_id: int) -> str:
    return f"https://dev.azure.com/{org}/{urllib.request.quote(project)}/_workitems/edit/{work_item_id}"


def work_item_api_url(org: str, project: str, work_item_id: int) -> str:
    quoted = urllib.request.quote(project)
    return f"https://dev.azure.com/{org}/{quoted}/_apis/wit/workitems/{work_item_id}"


def normalize_label(value: str) -> str:
    text = value or ""
    text = re.sub(r"(?i)<br\s*/?>", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html_lib.unescape(text)
    text = text.replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text).strip().casefold()
    return text


def description_excerpt(value: str) -> str:
    text = normalize_label(value)
    if len(text) <= EXCERPT_LIMIT:
        return text
    return text[:EXCERPT_LIMIT]


def _as_int(value: object) -> int | None:
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _title_for(items: list[dict[str, Any]], item_id: int | None) -> str:
    if item_id is None:
        return ""
    for item in items:
        if _as_int(item.get("id")) == item_id:
            return str(item.get("title") or "")
    return ""


def _candidate_view(item: dict[str, Any], description: str) -> dict[str, Any]:
    existing = str(item.get("description") or "")
    return {
        "id": int(item["id"]),
        "title": str(item.get("title") or ""),
        "parent_id": _as_int(item.get("parent_id")),
        "description_match": normalize_label(existing) == normalize_label(description),
        "existing_description": description_excerpt(existing),
    }


def resolve_titled_item(
    title: str,
    description: str,
    candidates: list[dict[str, Any]],
    prefer_parent_id: int | None = None,
) -> dict[str, Any]:
    """Match an Epic or Feature by normalized title.

    One title match is reused even when the description differs.
    Several matches prefer children of prefer_parent_id, then the one
    candidate whose description is equal. Anything still ambiguous is choose_id.
    """
    key = normalize_label(title)
    matches = [
        item for item in candidates if normalize_label(str(item.get("title") or "")) == key
    ]
    matches.sort(key=lambda item: int(item["id"]))
    workbook_description = description_excerpt(description)
    empty = {
        "action": "create",
        "existing_id": None,
        "description_match": None,
        "workbook_description": workbook_description,
        "existing_description": "",
        "parent_id": None,
        "candidates": [],
        "also_found_under": [],
    }
    if not matches:
        return empty
    pool = matches
    if prefer_parent_id is not None:
        children = [item for item in matches if _as_int(item.get("parent_id")) == prefer_parent_id]
        if children:
            pool = children
    if len(pool) > 1:
        equal = [
            item
            for item in pool
            if normalize_label(str(item.get("description") or "")) == normalize_label(description)
        ]
        if len(equal) == 1:
            pool = equal
        else:
            return {
                "action": "choose_id",
                "existing_id": None,
                "description_match": False,
                "workbook_description": workbook_description,
                "existing_description": "",
                "parent_id": None,
                "candidates": [_candidate_view(item, description) for item in pool],
                "also_found_under": [],
            }
    chosen = pool[0]
    existing_description = str(chosen.get("description") or "")
    return {
        "action": "reuse",
        "existing_id": int(chosen["id"]),
        "description_match": normalize_label(existing_description) == normalize_label(description),
        "workbook_description": workbook_description,
        "existing_description": description_excerpt(existing_description),
        "parent_id": _as_int(chosen.get("parent_id")),
        "candidates": [],
        "also_found_under": [],
    }


def resolve_story(
    title: str,
    description: str,
    feature: dict[str, Any] | None,
    stories: list[dict[str, Any]],
    features: list[dict[str, Any]],
) -> dict[str, Any]:
    key = normalize_label(title)
    same = [item for item in stories if normalize_label(str(item.get("title") or "")) == key]
    same.sort(key=lambda item: int(item["id"]))
    target_id = None
    if feature and feature.get("action") == "reuse":
        target_id = _as_int(feature.get("existing_id"))
    children = [item for item in same if target_id is not None and _as_int(item.get("parent_id")) == target_id]
    also: list[dict[str, Any]] = []
    for item in same:
        parent_id = _as_int(item.get("parent_id"))
        if target_id is not None and parent_id == target_id:
            continue
        also.append(
            {
                "id": int(item["id"]),
                "title": str(item.get("title") or ""),
                "parent_id": parent_id,
                "parent_title": _title_for(features, parent_id),
            }
        )
    base: dict[str, Any] = {
        "workbook_description": description_excerpt(description),
        "existing_description": "",
        "description_match": None,
        "parent_id": target_id,
        "candidates": [],
        "also_found_under": also,
    }
    if len(children) == 1:
        child = children[0]
        existing_description = str(child.get("description") or "")
        base.update(
            {
                "action": "skip",
                "existing_id": int(child["id"]),
                "description_match": normalize_label(existing_description) == normalize_label(description),
                "existing_description": description_excerpt(existing_description),
            }
        )
        return base
    if len(children) > 1:
        base.update(
            {
                "action": "choose_id",
                "existing_id": None,
                "description_match": False,
                "candidates": [_candidate_view(item, description) for item in children],
            }
        )
        return base
    base.update({"action": "create", "existing_id": None})
    return base


def preview_item(
    wit: str,
    title: str,
    resolution: dict[str, Any],
    parent_title: str = "",
) -> dict[str, Any]:
    return {
        "type": wit,
        "ado_type": ADO_TYPE.get(wit, wit),
        "title": title,
        "action": resolution["action"],
        "existing_id": resolution.get("existing_id"),
        "description_match": resolution.get("description_match"),
        "workbook_description": resolution.get("workbook_description") or "",
        "existing_description": resolution.get("existing_description") or "",
        "parent_id": resolution.get("parent_id"),
        "parent_title": parent_title,
        "candidates": resolution.get("candidates") or [],
        "also_found_under": resolution.get("also_found_under") or [],
    }


def usable_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [row for row in rows if (row.get("Work Item Type") or "") and row_title(row)]


def reconcile_rows(rows: list[dict[str, str]], catalog: list[dict[str, Any]]) -> list[dict[str, Any]]:
    epics = [item for item in catalog if str(item.get("ado_type") or "") == "Epic"]
    features = [item for item in catalog if str(item.get("ado_type") or "") == "Feature"]
    stories = [item for item in catalog if str(item.get("ado_type") or "") == "User Story"]
    items: list[dict[str, Any]] = []
    epic_resolution: dict[str, Any] | None = None
    feature_resolution: dict[str, Any] | None = None
    epic_title = ""
    feature_title = ""
    for row in usable_rows(rows):
        wit = row.get("Work Item Type") or ""
        title = row_title(row)
        description = row.get("Description") or ""
        if wit in ("Workshop", "Epic"):
            epic_resolution = resolve_titled_item(title, description, epics)
            feature_resolution = None
            epic_title = title
            feature_title = ""
            items.append(preview_item(wit, title, epic_resolution))
            continue
        if wit == "Feature":
            prefer = None
            if epic_resolution and epic_resolution.get("action") == "reuse":
                prefer = _as_int(epic_resolution.get("existing_id"))
            feature_resolution = resolve_titled_item(
                title, description, features, prefer_parent_id=prefer
            )
            feature_title = title
            parent_title = epic_title
            if feature_resolution.get("action") == "reuse":
                parent_title = _title_for(epics, _as_int(feature_resolution.get("parent_id"))) or epic_title
            items.append(preview_item(wit, title, feature_resolution, parent_title=parent_title))
            continue
        if wit == "User Story":
            resolved = resolve_story(title, description, feature_resolution, stories, features)
            items.append(preview_item(wit, title, resolved, parent_title=feature_title))
            continue
        parent_id = None
        if epic_resolution and epic_resolution.get("action") == "reuse":
            parent_id = _as_int(epic_resolution.get("existing_id"))
        items.append(
            preview_item(
                wit,
                title,
                {
                    "action": "create",
                    "existing_id": None,
                    "description_match": None,
                    "workbook_description": description_excerpt(description),
                    "existing_description": "",
                    "parent_id": parent_id,
                    "candidates": [],
                    "also_found_under": [],
                },
                parent_title=epic_title,
            )
        )
    return items


def preview_hash(items: list[dict[str, Any]]) -> str:
    payload = json.dumps(items, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def confirm_reviewed_skips(
    items: list[dict[str, Any]],
    catalog: list[dict[str, Any]],
    reviewed: list[dict[str, Any]] | None,
) -> list[dict[str, Any]]:
    """Skip a new title only when a reviewed preview already paired it and the live item agrees.

    The reviewed file is not an id source. A pair is kept when that work item is
    still a User Story under the reused Feature and its live title equals the
    reviewed title. A proposed id that is not in the catalog stays a create.
    """
    if not reviewed:
        return items
    by_title: dict[str, dict[str, Any]] = {}
    for entry in reviewed:
        if not isinstance(entry, dict):
            continue
        if str(entry.get("type") or "") != "User Story" or str(entry.get("action") or "") != "skip":
            continue
        if entry.get("existing_id") is None:
            continue
        by_title[normalize_label(str(entry.get("title") or ""))] = entry
    catalog_by_id = {
        int(item["id"]): item
        for item in catalog
        if isinstance(item, dict) and _as_int(item.get("id")) is not None
    }
    feature_id: int | None = None
    adjusted: list[dict[str, Any]] = []
    for item in items:
        if str(item.get("type") or "") == "Feature" and str(item.get("action") or "") == "reuse":
            feature_id = _as_int(item.get("existing_id"))
        if str(item.get("type") or "") != "User Story" or str(item.get("action") or "") != "create":
            adjusted.append(item)
            continue
        reviewed_row = by_title.get(normalize_label(str(item.get("title") or "")))
        source = None
        if reviewed_row is not None and feature_id is not None:
            source = catalog_by_id.get(int(reviewed_row["existing_id"]))
        live_title = str((source or {}).get("title") or "")
        reviewed_title = str((reviewed_row or {}).get("existing_title") or (reviewed_row or {}).get("title") or "")
        if (
            source is None
            or str(source.get("ado_type") or "") != "User Story"
            or _as_int(source.get("parent_id")) != feature_id
            or normalize_label(live_title) != normalize_label(reviewed_title)
        ):
            adjusted.append(item)
            continue
        existing_description = str(source.get("description") or "")
        updated = dict(item)
        updated["action"] = "skip"
        updated["existing_id"] = int(source["id"])
        updated["existing_title"] = live_title
        updated["description_match"] = normalize_label(existing_description) == normalize_label(
            str(item.get("workbook_description") or "")
        )
        updated["existing_description"] = description_excerpt(existing_description)
        updated["parent_id"] = feature_id
        adjusted.append(updated)
    return adjusted


def preview_report(
    rows: list[dict[str, str]],
    catalog: list[dict[str, Any]],
    org: str,
    project: str,
    reviewed: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    items = confirm_reviewed_skips(reconcile_rows(rows, catalog), catalog, reviewed)
    return {
        "organization": org,
        "project": project,
        "items": items,
        "preview_sha256": preview_hash(items),
    }


def require_push_approval(approval_path: Path | None) -> None:
    if approval_path is None:
        raise SystemExit(
            "FAIL: ADO push requires --approval. Run --reconcile, then stop until the operator says approve or yes. No work items were created."
        )


def approval_error(approval: dict[str, Any] | None, items: list[dict[str, Any]]) -> str | None:
    if not approval:
        return (
            "FAIL: ADO push requires --approval. Run --reconcile, then stop until the operator says approve or yes. No work items were created."
        )
    decision = str(approval.get("decision") or "").strip().casefold()
    phrase = str(approval.get("operator_phrase") or "").strip().casefold()
    if decision != "approve" or phrase not in APPROVAL_PHRASES:
        return (
            "FAIL: ADO push requires explicit approval. decision must be approve and operator_phrase must be approve or yes. No work items were created."
        )
    expected = preview_hash(items)
    supplied = str(approval.get("preview_sha256") or "")
    if supplied != expected:
        return "FAIL: approval preview_sha256 does not match the current reconcile preview. No work items were created."
    return None


def apply_resolutions(
    items: list[dict[str, Any]],
    resolutions: list[dict[str, Any]] | None,
    catalog: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    chosen: dict[tuple[str, str], int] = {}
    for entry in resolutions or []:
        if not isinstance(entry, dict) or entry.get("existing_id") is None:
            continue
        title = normalize_label(str(entry.get("title") or ""))
        if not title:
            continue
        existing_id = int(entry["existing_id"])
        for label in (str(entry.get("type") or ""), str(entry.get("ado_type") or "")):
            if label:
                chosen[(label, title)] = existing_id
    by_id = {_as_int(item.get("id")): item for item in catalog}
    adjusted: list[dict[str, Any]] = []
    for item in items:
        if item.get("action") != "choose_id":
            adjusted.append(dict(item))
            continue
        title = normalize_label(str(item.get("title") or ""))
        existing_id = None
        for label in (str(item.get("type") or ""), str(item.get("ado_type") or "")):
            if (label, title) in chosen:
                existing_id = chosen[(label, title)]
                break
        candidate_ids = {int(candidate["id"]) for candidate in item.get("candidates") or []}
        if existing_id is None or existing_id not in candidate_ids:
            raise SystemExit(
                f"FAIL: choose_id for {item.get('type')} {item.get('title')!r} has no approved work item id. No work items were created."
            )
        source = by_id.get(existing_id) or {}
        updated = dict(item)
        updated["existing_id"] = existing_id
        updated["action"] = "skip" if item.get("type") == "User Story" else "reuse"
        updated["parent_id"] = _as_int(source.get("parent_id"))
        updated["existing_description"] = description_excerpt(str(source.get("description") or ""))
        updated["description_match"] = updated["existing_description"] == (item.get("workbook_description") or "")
        parent = by_id.get(updated["parent_id"])
        if parent:
            updated["parent_title"] = str(parent.get("title") or "")
        adjusted.append(updated)
    return adjusted


def reresolve_stories(
    items: list[dict[str, Any]],
    rows: list[dict[str, str]],
    catalog: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """After a Feature choose_id is resolved, skip a story that is already its child."""
    stories = [item for item in catalog if str(item.get("ado_type") or "") == "User Story"]
    features = [item for item in catalog if str(item.get("ado_type") or "") == "Feature"]
    selected = usable_rows(rows)
    if len(selected) != len(items):
        raise SystemExit("FAIL: preview rows do not match the workbook. No work items were created.")
    current_feature: dict[str, Any] | None = None
    feature_title = ""
    resolved: list[dict[str, Any]] = []
    for item, row in zip(items, selected):
        wit = str(item.get("type") or "")
        if wit in ("Workshop", "Epic"):
            current_feature = None
            feature_title = ""
            resolved.append(item)
            continue
        if wit == "Feature":
            current_feature = item
            feature_title = str(item.get("title") or "")
            resolved.append(item)
            continue
        if wit != "User Story":
            resolved.append(item)
            continue
        explicit = bool(item.get("candidates")) and item.get("existing_id") is not None and item.get("action") == "skip"
        if explicit or not current_feature or current_feature.get("action") != "reuse":
            resolved.append(item)
            continue
        story = resolve_story(
            row_title(row),
            row.get("Description") or "",
            current_feature,
            stories,
            features,
        )
        resolved.append(preview_item("User Story", row_title(row), story, parent_title=feature_title))
    return resolved


def _result_record(
    org: str,
    project: str,
    work_item_id: int,
    wit: str,
    title: str,
    parent_linked: bool,
) -> dict[str, Any]:
    return {
        "id": work_item_id,
        "type": wit,
        "ado_type": ADO_TYPE.get(wit, wit),
        "title": title,
        "url": edit_url(org, project, work_item_id),
        "parent_linked": parent_linked,
    }


def execute_preview(
    items: list[dict[str, Any]],
    rows: list[dict[str, str]],
    org: str,
    project: str,
    create_fn: Any,
) -> dict[str, list[dict[str, Any]]]:
    selected = usable_rows(rows)
    if len(selected) != len(items):
        raise SystemExit("FAIL: preview rows do not match the workbook. No work items were created.")
    for item in items:
        if item.get("action") == "choose_id":
            raise SystemExit(
                f"FAIL: unresolved choose_id for {item.get('type')} {item.get('title')!r}. No work items were created."
            )
    reused: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []
    created: list[dict[str, Any]] = []
    parent_urls: dict[str, str] = {}
    for item, row in zip(items, selected):
        wit = str(item.get("type") or "")
        title = str(item.get("title") or "")
        action = str(item.get("action") or "")
        if action in ("reuse", "skip"):
            existing_id = int(item["existing_id"])
            record = _result_record(
                org,
                project,
                existing_id,
                wit,
                title,
                parent_linked=item.get("parent_id") is not None,
            )
            if action == "reuse":
                parent_urls[wit] = work_item_api_url(org, project, existing_id)
                reused.append(record)
            else:
                skipped.append(record)
            continue
        parent_type = PARENT_OF.get(wit)
        parent_url = parent_urls.get(parent_type or "")
        if wit == "User Story" and not parent_url:
            parent_url = parent_urls.get("Workshop")
        ado_type = ADO_TYPE.get(wit, wit)
        created_item = create_fn(ado_type, row, parent_url)
        work_item_id = int(created_item["id"])
        api_url = str(created_item.get("url") or "") or work_item_api_url(org, project, work_item_id)
        parent_urls[wit] = api_url
        created.append(
            _result_record(org, project, work_item_id, wit, title, parent_linked=bool(parent_url))
        )
    return {"created": created, "reused": reused, "skipped": skipped}


def push_selected(
    rows: list[dict[str, str]],
    catalog: list[dict[str, Any]],
    approval: dict[str, Any] | None,
    org: str,
    project: str,
    create_fn: Any,
    reviewed: list[dict[str, Any]] | None = None,
) -> dict[str, list[dict[str, Any]]]:
    items = reconcile_rows(rows, catalog)
    message = approval_error(approval, items)
    if message:
        raise SystemExit(message)
    assert approval is not None
    resolutions = approval.get("resolutions") or []
    if not isinstance(resolutions, list):
        raise SystemExit("FAIL: approval resolutions must be a list. No work items were created.")
    adjusted = apply_resolutions(items, resolutions, catalog)
    adjusted = reresolve_stories(adjusted, rows, catalog)
    if any(item.get("action") == "choose_id" for item in adjusted):
        adjusted = apply_resolutions(adjusted, resolutions, catalog)
    adjusted = confirm_reviewed_skips(adjusted, catalog, reviewed)
    return execute_preview(adjusted, rows, org, project, create_fn)


def _wiql_escape(value: str) -> str:
    return value.replace("'", "''")


def wiql_ids(token: str, org: str, project: str, query: str) -> list[int]:
    url = (
        f"https://dev.azure.com/{org}/{urllib.request.quote(project)}"
        f"/_apis/wit/wiql?api-version={API_VERSION}"
    )
    payload = ado_json("POST", url, token, {"query": query})
    ids: list[int] = []
    for item in payload.get("workItems") or []:
        if isinstance(item, dict) and item.get("id") is not None:
            ids.append(int(item["id"]))
    return ids


def batch_catalog(token: str, org: str, project: str, ids: list[int]) -> list[dict[str, Any]]:
    if not ids:
        return []
    url = (
        f"https://dev.azure.com/{org}/{urllib.request.quote(project)}"
        f"/_apis/wit/workitemsbatch?api-version={API_VERSION}"
    )
    found: list[dict[str, Any]] = []
    for start in range(0, len(ids), 200):
        chunk = ids[start : start + 200]
        payload = ado_json(
            "POST",
            url,
            token,
            {
                "ids": chunk,
                "fields": [
                    "System.Id",
                    "System.Title",
                    "System.Description",
                    "System.WorkItemType",
                    "System.Parent",
                ],
            },
        )
        for item in payload.get("value") or []:
            fields = item.get("fields") or {}
            found.append(
                {
                    "id": int(item["id"]),
                    "ado_type": str(fields.get("System.WorkItemType") or ""),
                    "title": str(fields.get("System.Title") or ""),
                    "description": str(fields.get("System.Description") or ""),
                    "parent_id": _as_int(fields.get("System.Parent")),
                }
            )
    return found


def _matched_feature_ids(rows: list[dict[str, str]], features: list[dict[str, Any]]) -> list[int]:
    wanted = {
        normalize_label(row_title(row))
        for row in rows
        if (row.get("Work Item Type") or "") == "Feature" and row_title(row)
    }
    wanted.discard("")
    return [
        int(item["id"])
        for item in features
        if normalize_label(str(item.get("title") or "")) in wanted
    ]


def fetch_catalog(
    token: str,
    org: str,
    project: str,
    rows: list[dict[str, str]],
) -> list[dict[str, Any]]:
    """Read Epics, Features, and the User Stories needed to detect duplicates. No writes."""
    project_literal = _wiql_escape(project)
    parent_ids = wiql_ids(
        token,
        org,
        project,
        "SELECT [System.Id] FROM WorkItems "
        f"WHERE [System.TeamProject] = '{project_literal}' "
        "AND [System.WorkItemType] IN ('Epic', 'Feature')",
    )
    catalog = batch_catalog(token, org, project, parent_ids)
    feature_ids = _matched_feature_ids(
        rows, [item for item in catalog if item.get("ado_type") == "Feature"]
    )
    story_titles: list[str] = []
    seen_titles: set[str] = set()
    for row in rows:
        if (row.get("Work Item Type") or "") != "User Story":
            continue
        title = row_title(row)
        if title and title not in seen_titles:
            seen_titles.add(title)
            story_titles.append(title)
    story_ids: list[int] = []
    for start in range(0, len(feature_ids), 50):
        chunk = feature_ids[start : start + 50]
        id_list = ", ".join(str(item_id) for item_id in chunk)
        story_ids.extend(
            wiql_ids(
                token,
                org,
                project,
                "SELECT [System.Id] FROM WorkItems "
                f"WHERE [System.TeamProject] = '{project_literal}' "
                "AND [System.WorkItemType] = 'User Story' "
                f"AND [System.Parent] IN ({id_list})",
            )
        )
    for start in range(0, len(story_titles), 20):
        chunk = story_titles[start : start + 20]
        quoted = ", ".join("'" + _wiql_escape(title) + "'" for title in chunk)
        story_ids.extend(
            wiql_ids(
                token,
                org,
                project,
                "SELECT [System.Id] FROM WorkItems "
                f"WHERE [System.TeamProject] = '{project_literal}' "
                "AND [System.WorkItemType] = 'User Story' "
                f"AND [System.Title] IN ({quoted})",
            )
        )
    unique: list[int] = []
    seen_ids: set[int] = set()
    for story_id in story_ids:
        if story_id not in seen_ids:
            seen_ids.add(story_id)
            unique.append(story_id)
    catalog.extend(batch_catalog(token, org, project, unique))
    return catalog


def _write_json(path: Path | None, report: dict[str, Any]) -> None:
    text = json.dumps(report, indent=2)
    if path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
    print(text)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Push user-story rows to Azure DevOps.")
    parser.add_argument("--xlsx", type=Path, help="Public user-story workbook")
    parser.add_argument("--json", type=Path, dest="json_path", help="Rows JSON array")
    parser.add_argument("--org", default=DEFAULT_ORG)
    parser.add_argument("--project", default=DEFAULT_PROJECT)
    parser.add_argument("--limit", type=int, default=None, help="Create at most this many User Story rows, plus their Workshop/Feature parents")
    parser.add_argument("--out", type=Path, help="Write the preview or id/url result JSON here")
    parser.add_argument("--env", type=Path, default=ROOT / ".env")
    parser.add_argument("--list-types", action="store_true", help="Print work item type names and exit")
    parser.add_argument(
        "--reconcile",
        action="store_true",
        help="Read existing Epics and Features and write a preview. Does not create work items.",
    )
    parser.add_argument(
        "--approval",
        type=Path,
        default=None,
        help="Approval JSON required before any create. decision=approve and operator_phrase=approve or yes.",
    )
    parser.add_argument(
        "--register",
        type=Path,
        help="Open DQ register. A push runs only when DQ-US-APPROVAL-001 is answered Approve or waived.",
    )
    parser.add_argument(
        "--reviewed-preview",
        type=Path,
        default=None,
        help="Earlier reconcile preview. A skip is kept only when that work item still exists under the reused Feature.",
    )
    return parser


def load_reviewed_items(path: Path | None) -> list[dict[str, Any]] | None:
    if path is None:
        return None
    if not path.is_file():
        raise SystemExit(f"FAIL: reviewed preview was not found: {path}")
    payload = json.loads(path.read_text(encoding="utf-8"))
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list):
        raise SystemExit("FAIL: reviewed preview has no items array.")
    return [item for item in items if isinstance(item, dict)]


def _approval_from_register(register: Path, items: list[dict[str, Any]]) -> dict[str, Any]:
    """Turn an already answered package row into the preview-bound approval object.

    The register decision is the operator's. This does not answer or waive a row.
    """
    from package_approval import allows_push  # noqa: E402

    allowed, message = allows_push(register)
    if not allowed:
        raise SystemExit(message)
    return {
        "decision": "approve",
        "operator_phrase": "approve",
        "preview_sha256": preview_hash(items),
        "resolutions": [],
    }


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.list_types:
        token = load_token(args.env)
        url = (
            f"https://dev.azure.com/{args.org}/{urllib.request.quote(args.project)}"
            f"/_apis/wit/workitemtypes?api-version={API_VERSION}"
        )
        payload = ado_json("GET", url, token)
        names = [item.get("name") for item in payload.get("value") or []]
        print("\n".join(str(name) for name in names))
        return 0
    if not args.reconcile and args.approval is None and args.register is None:
        if args.json_path:
            require_push_approval(None)
        print(
            "FAIL: --register is required. ADO push is blocked until the package is approved or waived.",
            file=sys.stderr,
        )
        return 2
    if args.json_path:
        rows = load_rows_json(args.json_path)
    elif args.xlsx:
        rows = load_rows_xlsx(args.xlsx)
    else:
        raise SystemExit("FAIL: pass --xlsx or --json")
    selected = select_rows(rows, args.limit)
    if not selected:
        raise SystemExit("FAIL: no rows to create")
    if not args.reconcile and args.approval is not None:
        require_push_approval(args.approval)
        if not args.approval.is_file():
            raise SystemExit("FAIL: --approval file was not found. No work items were created.")
    token = load_token(args.env)
    catalog = fetch_catalog(token, args.org, args.project, selected)
    reviewed = load_reviewed_items(args.reviewed_preview)
    if args.reconcile:
        _write_json(args.out, preview_report(selected, catalog, args.org, args.project, reviewed))
        return 0
    if args.approval is not None:
        try:
            approval = json.loads(args.approval.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise SystemExit("FAIL: --approval is not JSON. No work items were created.") from exc
        if not isinstance(approval, dict):
            raise SystemExit("FAIL: --approval must be a JSON object. No work items were created.")
    else:
        assert args.register is not None
        try:
            approval = _approval_from_register(args.register, reconcile_rows(selected, catalog))
        except SystemExit as exc:
            print(exc, file=sys.stderr)
            return 2

    def create_fn(ado_type: str, row: dict[str, str], parent_url: str | None) -> dict[str, Any]:
        return create_work_item(token, args.org, args.project, ado_type, row, parent_url)

    outcome = push_selected(
        selected, catalog, approval, args.org, args.project, create_fn, reviewed=reviewed
    )
    _write_json(
        args.out,
        {
            "organization": args.org,
            "project": args.project,
            "created_count": len(outcome["created"]),
            "reused_count": len(outcome["reused"]),
            "skipped_count": len(outcome["skipped"]),
            "created": outcome["created"],
            "reused": outcome["reused"],
            "skipped": outcome["skipped"],
        },
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
