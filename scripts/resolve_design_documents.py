#!/usr/bin/env python3
"""Match each user story to one application SDD and one feature FDD.

Reads inputs/design/<application>/SDD and FDD. The feature code in
nearest_feature_title wins. A title with no code matches the filename words.
Two files for one code exit 2. A missing file is recorded and does not borrow
another feature's document.

    python scripts/resolve_design_documents.py --stories <stories.json> --out <index.json>
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from tool_paths import asset  # noqa: E402

DEFAULT_ROOT = ROOT / "inputs" / "design"
_BPM = re.compile(r"OOB[\s_\-]*BPM[\s_\-]*(\d+)", re.I)
_LEADING_NUMBER = re.compile(r"^\s*(\d+)\b")
_WORD = re.compile(r"[A-Za-z0-9]+")
_STOP = frozenset(
    """
    a an the and or for with from that this fdd sdd oob bpm docx version
    to of into onto per via v
    """.split()
)


def feature_code(text: str) -> str | None:
    label = _label(text)
    bpm = _BPM.search(label)
    if bpm:
        return f"OOB_BPM_{int(bpm.group(1))}"
    leading = _LEADING_NUMBER.match(label)
    if leading:
        return str(int(leading.group(1)))
    return None


def significant_tokens(text: str) -> set[str]:
    label = _label(text)
    tokens: set[str] = set()
    for word in _WORD.findall(label.lower()):
        if word in _STOP or word.isdigit() or len(word) < 4:
            continue
        if re.fullmatch(r"v\d+", word):
            continue
        tokens.add(word)
    return tokens


def _label(text: str) -> str:
    normalized = text.replace("\\", "/")
    if "/" in normalized or normalized.lower().endswith(".docx"):
        return Path(normalized).name
    return text


def load_applications(config_path: Path | None = None) -> dict[str, list[str]]:
    path = config_path or asset("config.yaml")
    if not path.is_file():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    apps = (data.get("playwright_execution") or {}).get("applications") or {}
    loaded: dict[str, list[str]] = {}
    if not isinstance(apps, dict):
        return loaded
    for key, spec in apps.items():
        tokens = spec.get("application_isv_tokens") if isinstance(spec, dict) else None
        loaded[str(key)] = [str(token) for token in tokens or [] if str(token).strip()]
    return loaded


def scan_design_root(root: Path) -> list[dict[str, Any]]:
    """Return SDD and FDD files. Ignores Office lock files."""
    found: list[dict[str, Any]] = []
    if not root.is_dir():
        return found
    for application_dir in sorted(path for path in root.iterdir() if path.is_dir()):
        for role in ("SDD", "FDD"):
            folder = application_dir / role
            if not folder.is_dir():
                continue
            for path in sorted(folder.glob("*.docx")):
                if path.name.startswith("~$"):
                    continue
                found.append(
                    {
                        "application": application_dir.name,
                        "role": role,
                        "path": str(path),
                        "code": feature_code(path.name),
                        "tokens": sorted(significant_tokens(path.name)),
                    }
                )
    return found


def match_fdds(title: str, fdds: list[dict[str, Any]]) -> list[dict[str, Any]]:
    code = feature_code(title)
    if code:
        coded = [item for item in fdds if item.get("code") == code]
        if coded:
            return coded
    title_tokens = significant_tokens(title)
    if len(title_tokens) < 2:
        return []
    return [item for item in fdds if title_tokens <= set(item.get("tokens") or [])]


def cited_applications(story: dict[str, Any], applications: dict[str, list[str]]) -> list[str]:
    text = " ".join(
        str(story.get(field) or "")
        for field in ("area_path", "title", "description", "nearest_feature_title")
    )
    found: list[str] = []
    for key, tokens in applications.items():
        for token in sorted(tokens, key=len, reverse=True):
            if re.search(rf"(?<!\w){re.escape(token)}(?!\w)", text, re.I):
                found.append(key)
                break
    return found


def _stories(payload: dict[str, Any]) -> list[dict[str, Any]]:
    rows = payload.get("stories")
    if not isinstance(rows, list):
        raise SystemExit("stories JSON must contain a stories array")
    return [row for row in rows if isinstance(row, dict)]


def resolve_stories(
    stories: list[dict[str, Any]],
    root: Path,
    *,
    applications: dict[str, list[str]] | None = None,
    skip_sdd: bool = False,
    skip_fdd: bool = False,
) -> dict[str, Any]:
    catalog = scan_design_root(root)
    fdds = [item for item in catalog if item["role"] == "FDD"]
    apps = applications if applications is not None else load_applications()
    resolved: list[dict[str, Any]] = []
    findings: list[dict[str, Any]] = []
    scan: list[str] = []

    def _add_scan(path: str | None) -> None:
        if path and path not in scan:
            scan.append(path)

    for index, story in enumerate(stories, start=1):
        locator = str(story.get("source_locator") or f"row-{index}")
        title = str(story.get("nearest_feature_title") or "").strip()
        source_path = str(story.get("source_path") or "")
        row: dict[str, Any] = {
            "source_locator": locator,
            "nearest_feature_title": title,
            "application": "",
            "sdd": None,
            "fdd": None,
            "status": "unmatched",
        }
        blocking = False
        matched = match_fdds(title, fdds) if title else []
        if len(matched) == 1:
            row["application"] = matched[0]["application"]
            if not skip_fdd:
                row["fdd"] = matched[0]["path"]
                row["status"] = "matched"
                _add_scan(matched[0]["path"])
        elif len(matched) > 1 and not skip_fdd:
            blocking = True
            row["status"] = "ambiguous"
            names = "; ".join(item["path"] for item in matched)
            for item in matched:
                _add_scan(item["path"])
            findings.append(
                _finding(
                    kind="design_document_ambiguous",
                    blocking=True,
                    story=story,
                    locator=locator,
                    source_path=source_path,
                    description="Two functional design documents match this feature.",
                    question=(
                        f'Feature "{title}" matches more than one functional design document: {names}. '
                        "Which file should this run use?"
                    ),
                )
            )
        if not row["application"] and not blocking:
            cited = cited_applications(story, apps)
            if len(cited) == 1:
                row["application"] = cited[0]
            elif len(cited) > 1:
                blocking = True
                row["status"] = "ambiguous"
                findings.append(
                    _finding(
                        kind="design_document_ambiguous",
                        blocking=True,
                        story=story,
                        locator=locator,
                        source_path=source_path,
                        description="The story cites more than one application.",
                        question=(
                            "Which application's solution design should this story use: "
                            + " or ".join(cited)
                            + "?"
                        ),
                    )
                )
        application = row["application"]
        if application and not skip_sdd and not blocking:
            sdds = [item for item in catalog if item["role"] == "SDD" and item["application"] == application]
            if len(sdds) == 1:
                row["sdd"] = sdds[0]["path"]
                _add_scan(sdds[0]["path"])
                if row["status"] == "unmatched":
                    row["status"] = "matched"
            elif len(sdds) > 1:
                blocking = True
                row["status"] = "ambiguous"
                row["sdd"] = None
                names = "; ".join(item["path"] for item in sdds)
                for item in sdds:
                    _add_scan(item["path"])
                findings.append(
                    _finding(
                        kind="design_document_ambiguous",
                        blocking=True,
                        story=story,
                        locator=locator,
                        source_path=source_path,
                        description=f"Application {application} has more than one solution design document.",
                        question=(
                            f"Application {application} has more than one solution design document: {names}. "
                            "Which file should this run use?"
                        ),
                    )
                )
            else:
                findings.append(
                    _finding(
                        kind="design_document_missing_sdd",
                        blocking=False,
                        story=story,
                        locator=locator,
                        source_path=source_path,
                        description=f"Application {application} has no solution design document.",
                        question=(
                            f"Application {application} has no solution design document in inputs/design. "
                            "This story will use the user story text"
                            + (" and the matched functional design document." if row["fdd"] else ".")
                        ),
                    )
                )
        if not skip_fdd and title and row["fdd"] is None and row["status"] != "ambiguous":
            if row["sdd"]:
                detail = "This story will use the solution design document and the user story text."
            else:
                detail = "This story will use the user story text only."
            findings.append(
                _finding(
                    kind="design_document_unmatched",
                    blocking=False,
                    story=story,
                    locator=locator,
                    source_path=source_path,
                    description="No functional design document matches this feature.",
                    question=(
                        f'No functional design document in inputs/design matches feature "{title}". {detail}'
                    ),
                )
            )
        if blocking:
            row["sdd"] = None
            row["fdd"] = None
            row["status"] = "ambiguous"
        resolved.append(row)

    return {
        "schema_version": "1.0",
        "root": str(root),
        "skip_sdd": skip_sdd,
        "skip_fdd": skip_fdd,
        "scan_paths": scan,
        "stories": resolved,
        "findings": findings,
    }


def _finding(
    *,
    kind: str,
    blocking: bool,
    story: dict[str, Any],
    locator: str,
    source_path: str,
    description: str,
    question: str,
) -> dict[str, Any]:
    return {
        "kind": kind,
        "blocking": blocking,
        "description": description,
        "question": question,
        "evidence_quote": str(story.get("nearest_feature_title") or "").strip(),
        "story_locator": locator,
        "source_path": source_path,
    }


def blocking_findings(index: dict[str, Any]) -> list[dict[str, Any]]:
    return [item for item in index.get("findings") or [] if item.get("blocking") is True]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve SDD and FDD files for extracted user stories.")
    parser.add_argument("--stories", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--root", default=str(DEFAULT_ROOT))
    parser.add_argument("--config")
    parser.add_argument("--skip-sdd", action="store_true")
    parser.add_argument("--skip-fdd", action="store_true")
    args = parser.parse_args(argv)

    stories_path = Path(args.stories)
    payload = json.loads(stories_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit(f"{stories_path} must be a JSON object")
    applications = load_applications(Path(args.config) if args.config else None)
    index = resolve_stories(
        _stories(payload),
        Path(args.root),
        applications=applications,
        skip_sdd=args.skip_sdd,
        skip_fdd=args.skip_fdd,
    )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    blocked = blocking_findings(index)
    print(json.dumps({"out": str(out), "stories": len(index["stories"]), "blocking": len(blocked)}))
    if blocked:
        for item in blocked:
            print(item["question"], file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
