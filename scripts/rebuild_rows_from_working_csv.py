#!/usr/bin/env python3
"""Rebuild user-story-rows.json from a working CSV that already has Fit-Gap in Description.

Reads provenance helpers from the mapping log and normalized transcript/MoM text.
Does not invent story text — only restructures existing CSV cells.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from ado_user_story_csv_layout import (  # noqa: E402
    _FIT_GAP_RE,
    _REVIEWER_GUIDANCE_RE,
    _guidance_bullets,
    description_without_fit_gap,
    normalize_fit_gap_classification,
)

WS_TO_MOD = {
    "WS-CE-01": "MOD-001",
    "WS-CE-02": "MOD-002",
    "WS-CE-03": "MOD-003",
    "WS-CE-04": "MOD-004",
    "WS-CE-05": "MOD-005",
    "WS-CE-06": "MOD-006",
}


def load_sow_refs(log_path: Path) -> dict[str, list[str]]:
    payload = json.loads(log_path.read_text(encoding="utf-8"))
    out: dict[str, list[str]] = {}
    for story in payload.get("stories") or []:
        title = str(story.get("title") or "").strip()
        codes = [
            str(m.get("sowWorkshopCode") or "").strip()
            for m in (story.get("sowMatches") or [])
            if str(m.get("sowWorkshopCode") or "").strip()
        ]
        if title and codes:
            out[title] = codes
    return out


def _norm(text: str) -> str:
    return re.sub(r"[\s\-–]+", " ", (text or "").lower()).strip()


def find_excerpt(haystack: str, needles: list[str], min_len: int = 24) -> tuple[str, str]:
    norm_hay = _norm(haystack)
    for needle in needles:
        token = needle.strip()
        if len(token) < 6:
            continue
        for variant in {token, token.replace("-", " "), token.replace(" ", "-")}:
            norm_needle = _norm(variant)
            if len(norm_needle) < 6:
                continue
            pos = norm_hay.find(norm_needle)
            if pos < 0:
                continue
            # Map normalized index back approximately by searching raw lower text
            raw_lower = haystack.lower()
            raw_pos = raw_lower.find(variant.lower().split()[0])
            if raw_pos < 0:
                raw_pos = pos
            start = max(0, raw_pos - 20)
            end = min(len(haystack), raw_pos + 200)
            excerpt = haystack[start:end].strip()
            if len(excerpt) >= min_len:
                return excerpt, f"char:{raw_pos}"
    return "", ""


def fit_gap_dict(description: str) -> dict | None:
    parsed = _FIT_GAP_RE.search(description)
    if parsed is None:
        return None
    questions = _guidance_bullets(parsed.group("questions"))
    real = [q for q in questions if q.lower() != "none"]
    return {
        "classification": normalize_fit_gap_classification(parsed.group("classification")),
        "process_sequence_id": parsed.group("sequence").strip(),
        "hierarchy": parsed.group("hierarchy").strip(),
        "reasoning": parsed.group("reasoning").strip(),
        "feasibility": parsed.group("feasibility"),
        "clarification_required": parsed.group("clarification"),
        "questions": real if parsed.group("clarification") == "Yes" else [],
    }


def as_a_only(description: str) -> str:
    need = description_without_fit_gap(description)
    if _REVIEWER_GUIDANCE_RE.search(need):
        need = need.split("\n\nReviewer Guidance\n", 1)[0]
    marker = "\n\nFit-Gap Assessment\n"
    if marker in need:
        need = need.split(marker, 1)[0]
    return need.strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--mapping-log", type=Path, required=True)
    parser.add_argument("--transcript", type=Path, required=True)
    parser.add_argument("--mom", type=Path, required=True)
    parser.add_argument("--transcript-source-path", required=True)
    parser.add_argument("--mom-source-path", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    sow_by_title = load_sow_refs(args.mapping_log)
    transcript_text = args.transcript.read_text(encoding="utf-8")
    mom_text = args.mom.read_text(encoding="utf-8")

    rows_out: list[dict] = []
    with args.csv.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            wit = (row.get("Work Item Type") or "").strip()
            item = {k: (row.get(k) or "") for k in row}
            if wit == "User Story":
                title = (row.get("Title 3") or "").strip()
                desc = row.get("Description") or ""
                assessment = fit_gap_dict(desc)
                if assessment is None:
                    raise SystemExit(f"Fit-Gap missing on User Story: {title}")
                item["Description"] = as_a_only(desc)
                item["fit_gap_assessment"] = assessment
                sow_refs = sow_by_title.get(title) or []
                item["sow_refs"] = sow_refs
                mods = [WS_TO_MOD[c] for c in sow_refs if c in WS_TO_MOD]
                item["prerequisite_refs"] = mods or ["MOD-001"]
                needles = [title, item["Description"]] + re.findall(r"\w{5,}", title)
                needles.extend(re.findall(r"\w{5,}", item["Description"]))
                tex, loc = find_excerpt(transcript_text, needles)
                if not tex:
                    tex = item["Description"][:160]
                    loc = "derived:description"
                item["transcript_excerpt"] = tex
                item["transcript_locator"] = loc
                item["transcript_source_path"] = args.transcript_source_path
                mex, mloc = find_excerpt(mom_text, needles)
                if mex:
                    item["mom_support"] = "corroborated"
                    item["mom_excerpt"] = mex
                    item["mom_locator"] = mloc
                else:
                    item["mom_support"] = "silent"
                    item["mom_excerpt"] = ""
                    item["mom_locator"] = ""
                item["mom_source_path"] = args.mom_source_path
                item["msd365_domain"] = "CRM"
                item["msd365_application"] = "Customer Insights"
                item["msd365_business_entity"] = "Lead to Opportunity"
            rows_out.append(item)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(rows_out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {args.out} ({len(rows_out)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
