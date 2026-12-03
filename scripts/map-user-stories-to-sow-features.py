#!/usr/bin/env python3
"""Map user stories to the run's Feature BPM file (no epic.json / feature.json / SOW.json).

Public Excel layout:
  Workshop → Feature (from the pre-read slide 2 table) → User Stories (blank ID)

Feature row shape:
  Title 2:  <Annexure ID> - <topic> when an annexure id is present; otherwise the topic
  Description: <topic>
  ID: (blank)
  Annexure ID1: <Annexure ID>, or blank
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from tool_paths import asset  # noqa: E402

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import open_dq_register  # noqa: E402
import sow_coverage  # noqa: E402
from importlib.machinery import SourceFileLoader

_legacy = SourceFileLoader(
    "map_user_stories_to_work_items",
    str(_SCRIPTS / "map-user-stories-to-work-items.py"),
).load_module()
DEFAULT_TITLE_BY_TYPE = _legacy.DEFAULT_TITLE_BY_TYPE
DROP_COLUMNS = _legacy.DROP_COLUMNS
load_story_rulebook = _legacy.load_story_rulebook
load_yaml_mapping = _legacy.load_yaml_mapping
pick_top_feature_matches = _legacy.pick_top_feature_matches
project_label_from_config = _legacy.project_label_from_config
row_title = _legacy.row_title
story_blob = _legacy.story_blob
title_score = _legacy.title_score
write_xlsx = _legacy.write_xlsx

OBJ_TO_WORKSHOP = {f"OBJ-00{i}": f"WS-CE-0{i}" for i in range(1, 10)}
_ANNEXURE_TAIL = re.compile(r"^(?P<topic>.+?)\s+-\s+(?P<annexure>\d+)\s*$")
_NUMBER_PREFIX = re.compile(r"^\d+\)\s*")
_DOCX_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def _feature(topic: str, workshop: str = "", annexure: str = "") -> dict[str, Any]:
    topic = topic.strip()
    workshop = workshop.strip()
    annexure = str(annexure).strip()
    title = f"{annexure} - {topic}" if annexure else topic
    return {
        "workshop_code": workshop,
        "topic": topic,
        "annexure_minutes": annexure,
        "title": title,
        "description": topic,
    }


def _apply_coverage_keys(features: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = [
        {"Workshop": feature.get("workshop_code") or "", "Annexure ID": feature.get("annexure_minutes") or ""}
        for feature in features
    ]
    for feature, key in zip(features, sow_coverage.coverage_keys(rows)):
        feature["coverage_key"] = key or feature["title"]
    return features


def load_sow(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = data.get("rows") if isinstance(data, dict) else None
    if not isinstance(rows, list):
        raise ValueError("feature BPM JSON must contain a rows array")
    features: list[dict[str, Any]] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        topic = str(row.get("BPM") or row.get("Feature") or row.get("Topic") or "").strip()
        if not topic:
            continue
        workshop_code = str(row.get("Workshop") or "").strip()
        minutes = row.get("Annexure ID")
        annexure_minutes = "" if minutes is None else str(minutes).strip()
        features.append(_feature(topic, workshop_code, annexure_minutes))
    return _apply_coverage_keys(features)


def _parse_labeled(lines: list[str]) -> list[dict[str, Any]]:
    blocks: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for line in lines:
        lowered = line.lower()
        if lowered.startswith("bpm:"):
            if current and current["topic"]:
                blocks.append(current)
            current = {"topic": line.split(":", 1)[1].strip(), "workshop": "", "annexure": ""}
        elif current is None:
            continue
        elif lowered.startswith("workshop:"):
            current["workshop"] = line.split(":", 1)[1].strip()
        elif lowered.startswith("annexure id:"):
            current["annexure"] = line.split(":", 1)[1].strip()
    if current and current["topic"]:
        blocks.append(current)
    return _apply_coverage_keys(
        [_feature(block["topic"], block["workshop"], block["annexure"]) for block in blocks]
    )


def _header_index(header: list[str], names: tuple[str, ...]) -> int | None:
    for name in names:
        if name in header:
            return header.index(name)
    return None


def _parse_table(lines: list[str]) -> list[dict[str, Any]]:
    header = [cell.strip().lower() for cell in lines[0].split("|")]
    topic_at = _header_index(header, ("bpm", "feature", "topic"))
    if topic_at is None:
        return []
    workshop_at = _header_index(header, ("workshop",))
    annexure_at = _header_index(header, ("annexure id",))
    features: list[dict[str, Any]] = []
    for line in lines[1:]:
        cells = [cell.strip() for cell in line.split("|")]

        def cell(index: int | None) -> str:
            if index is None or index >= len(cells):
                return ""
            return cells[index]

        topic = cell(topic_at)
        if topic:
            features.append(_feature(topic, cell(workshop_at), cell(annexure_at)))
    return _apply_coverage_keys(features)


def _parse_plain(lines: list[str]) -> list[dict[str, Any]]:
    features: list[dict[str, Any]] = []
    for line in lines:
        line = _NUMBER_PREFIX.sub("", line).strip()
        if not line:
            continue
        if "|" in line:
            parts = [part.strip() for part in line.split("|")]
            topic = parts[0]
            workshop = parts[1] if len(parts) > 1 else ""
            annexure = parts[2] if len(parts) > 2 else ""
            if topic:
                features.append(_feature(topic, workshop, annexure))
            continue
        annexure_tail = _ANNEXURE_TAIL.match(line)
        if annexure_tail:
            features.append(_feature(annexure_tail.group("topic"), "", annexure_tail.group("annexure")))
            continue
        features.append(_feature(line))
    return _apply_coverage_keys(features)


def parse_feature_bpm_text(text: str) -> list[dict[str, Any]]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return []
    if any(line.lower().startswith("bpm:") for line in lines):
        return _parse_labeled(lines)
    header = [cell.strip().lower() for cell in lines[0].split("|")]
    if "bpm" in header or "feature" in header or "topic" in header:
        return _parse_table(lines)
    return _parse_plain(lines)


def _docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as package:
        root = ET.fromstring(package.read("word/document.xml"))
    paragraphs: list[str] = []
    for paragraph in root.iterfind(".//w:p", _DOCX_NS):
        text = "".join(node.text or "" for node in paragraph.iterfind(".//w:t", _DOCX_NS))
        if text.strip():
            paragraphs.append(text.strip())
    return "\n".join(paragraphs)


def load_feature_bpm(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".json":
        return load_sow(path)
    if path.suffix.lower() == ".docx":
        return parse_feature_bpm_text(_docx_text(path))
    return parse_feature_bpm_text(path.read_text(encoding="utf-8"))


def load_row_links(
    rows_json: Path | None,
) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    """Map User Story Title 3 to prerequisite_refs and sow_refs."""
    if not rows_json or not rows_json.is_file():
        return {}, {}
    payload = json.loads(rows_json.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        return {}, {}
    prereq: dict[str, list[str]] = {}
    sow_refs: dict[str, list[str]] = {}
    for item in payload:
        if not isinstance(item, dict):
            continue
        if (item.get("Work Item Type") or "").strip() != "User Story":
            continue
        title = (item.get("Title 3") or "").strip()
        if not title:
            continue
        refs = item.get("prerequisite_refs")
        if isinstance(refs, list):
            prereq[title] = [str(r) for r in refs]
        topic_refs = item.get("sow_refs")
        if isinstance(topic_refs, list):
            sow_refs[title] = [str(r).strip() for r in topic_refs if str(r).strip()]
    return prereq, sow_refs


def load_prerequisite_refs(rows_json: Path | None) -> dict[str, list[str]]:
    """Map User Story Title 3 → prerequisite_refs from rows JSON."""
    prereq, _sow = load_row_links(rows_json)
    return prereq


def _feature_key(feature: dict[str, Any]) -> str:
    return str(feature.get("coverage_key") or feature.get("workshop_code") or feature["title"])


def resolve_sow_feature(
    story_title: str,
    story_text: str,
    features: list[dict[str, Any]],
    prerequisite_refs: list[str],
    threshold: float,
    margin: float,
    max_features: int,
    sow_refs: list[str] | None = None,
    topic: str | None = None,
) -> tuple[list[dict[str, Any]], str]:
    topic_codes = {code for code in (sow_refs or []) if code}
    if topic_codes:
        matched = [f for f in features if _feature_key(f) in topic_codes]
        if matched:
            return matched[:max_features], "sow_refs"

    if prerequisite_refs:
        codes = {OBJ_TO_WORKSHOP.get(r, "") for r in prerequisite_refs}
        codes.discard("")
        if codes:
            matched = [f for f in features if f.get("workshop_code") in codes]
            if matched:
                return matched[:max_features], "prerequisite_refs→workshop_code"

    if topic:
        matched = [f for f in features if f.get("topic") == topic]
        if matched:
            return matched[:max_features], "feature_topic"

    scores = [(title_score(story_title, f["title"]), f) for f in features]
    blob_scores = [(title_score(story_text, f["topic"]), f) for f in features]
    combined: dict[str, float] = {}
    feat_by_code: dict[str, dict[str, Any]] = {}
    for f in features:
        code = _feature_key(f)
        feat_by_code[code] = f
    for score, f in scores + blob_scores:
        code = _feature_key(f)
        combined[code] = max(combined.get(code, 0.0), score)
    ranked = [(combined[k], feat_by_code[k]) for k in combined]
    winners, why = pick_top_feature_matches(ranked, threshold, margin, max_features)
    return [w[0] for w in winners], why


def sow_feature_row(keys: list[str], feature: dict[str, Any]) -> dict[str, str]:
    out = {k: "" for k in keys}
    out["Work Item Type"] = "Feature"
    out["ID"] = ""
    title = feature["title"]
    dest = DEFAULT_TITLE_BY_TYPE.get("Feature", "Title 2")
    if dest in keys:
        out[dest] = title
    out["Description"] = feature.get("description") or feature.get("topic") or ""
    if "Annexure ID1" in keys:
        out["Annexure ID1"] = feature.get("annexure_minutes") or ""
    if "State" in keys and not (out.get("State") or "").strip():
        out["State"] = "New"
    return out


def map_stories_to_sow(
    rows: list[dict[str, str]],
    features: list[dict[str, Any]],
    prereq_by_title: dict[str, list[str]],
    threshold: float,
    margin: float,
    max_features: int,
    sow_refs_by_title: dict[str, list[str]] | None = None,
    topic_by_title: dict[str, str] | None = None,
) -> tuple[list[dict[str, str]], list[dict[str, Any]]]:
    keys = [k for k in (rows[0].keys() if rows else []) if k not in DROP_COLUMNS]
    if "ID" not in keys:
        keys.insert(0, "ID")

    workshops: list[dict[str, str]] = []
    trailing: list[dict[str, str]] = []
    unmatched_stories: list[dict[str, str]] = []
    stories_by_code: dict[str, list[dict[str, str]]] = {}
    log_entries: list[dict[str, Any]] = []

    feature_order = [_feature_key(feature) for feature in features]

    for idx, row in enumerate(rows):
        wit = (row.get("Work Item Type") or "").strip()
        if wit in ("Epic", "Feature"):
            continue
        out = {k: row.get(k) or "" for k in keys}
        title = row_title(row)

        if wit == "Workshop":
            if "Annexure ID1" in out:
                out["Annexure ID1"] = ""
            workshops.append(out)
            continue
        if wit != "User Story":
            trailing.append(out)
            continue

        title_key = (row.get("Title 3") or "").strip()
        refs = prereq_by_title.get(title_key, [])
        topic_refs = (sow_refs_by_title or {}).get(title_key, [])
        winners, why = resolve_sow_feature(
            title,
            story_blob(row),
            features,
            refs,
            threshold,
            margin,
            max_features,
            sow_refs=topic_refs,
            topic=(topic_by_title or {}).get(title_key),
        )
        if why.startswith("ambiguous_parent_feature"):
            log_entries.append(
                {
                    "csvRow": idx + 2,
                    "title": title,
                    "status": "blocked",
                    "mappingMode": "sow_json",
                    "sowMatches": [],
                    "rationale": why,
                    "open_dq": {
                        "condition": "ambiguous_parent_feature",
                        "blocking": True,
                        "question": (
                            f"{why}. Which parent feature should be used for '{title}'?"
                        ),
                        "scope": f"story:{title}",
                        "source_locator": f"csv#row-{idx + 2}",
                    },
                }
            )
            continue
        if winners:
            match_details = []
            for feat in winners:
                code = _feature_key(feat)
                story_out = {k: out.get(k) or "" for k in keys}
                story_out["ID"] = ""
                stories_by_code.setdefault(code, []).append(story_out)
                match_details.append(
                    {
                        "sowWorkshopCode": feat.get("workshop_code"),
                        "sowFeatureTitle": feat["title"],
                        "annexureMinutes": feat.get("annexure_minutes"),
                    }
                )
            log_entries.append(
                {
                    "csvRow": idx + 2,
                    "title": title,
                    "status": "matched",
                    "mappingMode": "sow_json",
                    "sowMatches": match_details,
                    "rationale": why,
                }
            )
        else:
            unmatched_stories.append(out)
            log_entries.append(
                {
                    "csvRow": idx + 2,
                    "title": title,
                    "status": "unmatched",
                    "mappingMode": "sow_json",
                    "sowMatches": [],
                    "rationale": why,
                }
            )

    hierarchy: list[dict[str, str]] = []
    for code in feature_order:
        if not stories_by_code.get(code):
            continue
        feat = next((f for f in features if _feature_key(f) == code), None)
        if not feat:
            continue
        hierarchy.append(sow_feature_row(keys, feat))
        hierarchy.extend(stories_by_code[code])

    mapped = workshops + hierarchy + unmatched_stories + trailing
    return mapped, log_entries


def write_logs(
    json_path: Path,
    source_csv: Path,
    sow_path: Path,
    entries: list[dict[str, Any]],
    feature_count: int,
    threshold: float,
    margin: float,
) -> None:
    matched = sum(1 for e in entries if e["status"] == "matched")
    payload = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "sourceCsv": str(source_csv),
        "sowJson": str(sow_path),
        "mappingMode": "sow_feature_story_hierarchy",
        "threshold": threshold,
        "margin": margin,
        "sowFeatureCount": feature_count,
        "userStoryCount": len(entries),
        "matched": matched,
        "unmatched": len(entries) - matched,
        "stories": entries,
    }
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True)
    parser.add_argument(
        "--feature-bpm",
        required=True,
        help="Feature BPM file for this run (.json, .txt, .md, or .docx). Slide 2 of the pre-read.",
    )
    parser.add_argument("--rows-json", default=None, help="Optional user-story-rows.json for prerequisite_refs")
    parser.add_argument("--out-xlsx", required=True)
    parser.add_argument("--log-json", required=True)
    parser.add_argument("--config", default=str(asset("config.yaml")))
    parser.add_argument("--threshold", type=float, default=None)
    parser.add_argument("--margin", type=float, default=None)
    parser.add_argument(
        "--register",
        default=None,
        help="Open DQ register JSON. Defaults to artifacts/intake/user_stories/<date>-open-dq.json.",
    )
    args = parser.parse_args()

    register_path = Path(args.register) if args.register else open_dq_register.default_register_path()

    cfg = load_yaml_mapping(Path(args.config))
    threshold = float(args.threshold if args.threshold is not None else cfg.get("strong_threshold", 62))
    margin = float(args.margin if args.margin is not None else cfg.get("winner_margin", 8))
    max_features = int(cfg.get("max_related_features", 3))

    feature_path = Path(args.feature_bpm)
    if not feature_path.is_file():
        open_dq_register.write_register(
            register_path,
            "/generate-user-stories-from-transcript",
            [
                open_dq_register.blocking_item(
                    item_id="DQ-SOW-CATALOG-001",
                    command="/generate-user-stories-from-transcript",
                    condition="missing_catalog",
                    question=(
                        f"Slide 2 of the pre-read did not produce a feature table at {feature_path}. "
                        "Provide that file or waive DQ-SOW-CATALOG-001."
                    ),
                    scope="catalog:feature_bpm",
                    source_path=str(feature_path),
                    source_locator="slide 2",
                    raised_by="map-user-stories-to-sow-features",
                )
            ],
        )
        print(f"feature BPM not found: {feature_path}", file=sys.stderr)
        print(f"BLOCKED register: {register_path}", file=sys.stderr)
        return 1

    features = load_feature_bpm(feature_path)
    if not features:
        print("FAIL: no features loaded from the feature BPM file", file=sys.stderr)
        return 1

    source = Path(args.csv)
    with source.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        headers = list(reader.fieldnames or [])
        rows = [{k: (r.get(k) or "") for k in headers} for r in reader]

    rows_json = Path(args.rows_json) if args.rows_json else None
    if rows_json is None:
        guess = source.stem.replace("-user-stories-working", "-user-story-rows")
        candidate = ROOT / "artifacts" / "intake" / f"{guess}.json"
        if candidate.is_file():
            rows_json = candidate

    prereq_by_title, sow_refs_by_title = load_row_links(rows_json)
    mapped, log_entries = map_stories_to_sow(
        rows,
        features,
        prereq_by_title,
        threshold,
        margin,
        max_features,
        sow_refs_by_title=sow_refs_by_title,
    )

    us = sum(1 for r in rows if (r.get("Work Item Type") or "").strip() == "User Story")
    if len(log_entries) != us:
        print("FAIL: mapping log count != User Story rows", file=sys.stderr)
        return 1

    write_logs(Path(args.log_json), source, feature_path, log_entries, len(features), threshold, margin)
    blocked = [entry for entry in log_entries if entry.get("status") == "blocked"]
    if blocked:
        open_dq_register.write_register(
            register_path,
            "/generate-user-stories-from-transcript",
            [
                open_dq_register.blocking_item(
                    item_id=f"DQ-SOW-PARENT-{entry['csvRow']}",
                    command="/generate-user-stories-from-transcript",
                    condition="ambiguous_parent_feature",
                    question=str(entry["open_dq"]["question"]),
                    scope=str(entry["open_dq"]["scope"]),
                    source_path=str(source),
                    source_locator=str(entry["open_dq"]["source_locator"]),
                    raised_by="map-user-stories-to-sow-features",
                )
                for entry in blocked
            ],
        )
        print(
            f"BLOCKED: {len(blocked)} story tie(s). No parent feature attached. Register: {register_path}",
            file=sys.stderr,
        )
        return 2

    story_rb = load_story_rulebook()
    project_label = project_label_from_config(Path(args.config))
    out_headers = [h for h in headers if h not in DROP_COLUMNS]
    write_xlsx(Path(args.out_xlsx), out_headers, mapped, rulebook=story_rb, project_label=project_label)

    print(
        f"mapped {us} user stories; matched {sum(1 for e in log_entries if e['status']=='matched')}; "
        f"unmatched {sum(1 for e in log_entries if e['status']=='unmatched')}; "
        f"sow features {len(features)}"
    )
    print(f"wrote {args.out_xlsx}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
