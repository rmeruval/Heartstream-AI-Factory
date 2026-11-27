#!/usr/bin/env python3
"""Append open gxp_impact_decision rows to the Reviewer Guidance Summary (Claude only).

Reads the existing Open DQ register. Adds one section to the summary markdown that
`scripts/reviewer_guidance_summary.py` wrote, and prints that section for chat.
Each row is rendered by the shared `scripts/open_questions.py` renderer, so it shows
DQ ID, Story ID, Story Title, Category, Question, Reason Raised, and Status, the same
as every other open question. Does not change the register, the gate, or the approval
decision. Idempotent.

Usage:
  python .claude/scripts/gxp_reviewer_guidance.py --register <open-dq.json> --summary-md <summary.md>
      [--rows-json <user-story-rows.json>]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import open_questions as oq  # noqa: E402

HEADING = "GxP Impact Decision:"
CONDITION = "gxp_impact_decision"


def build_section(register: dict, stories: list[dict] | None = None) -> str:
    rows = [i for i in oq.open_rows(register) if i.get("condition") == CONDITION]
    if not rows:
        return ""
    subset = {"items": rows}
    body = oq.render_questions(subset, stories or [])
    lines = [
        HEADING,
        f"- {len(rows)} stories still need a GxP Impact answer. Every open question is listed below.",
        "",
        body.rstrip(),
        "",
        "- Respond Yes (GxP Impact = Yes), No (GxP Impact = No), or Waive (GxP Impact = Need Clarification). "
        "Record the answer with scripts/gxp_impact_gate.py. An unanswered row stays blocking and withholds the working CSV.",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--register", required=True)
    parser.add_argument("--summary-md", required=True)
    parser.add_argument("--rows-json", default=None)
    args = parser.parse_args()
    register = json.loads(Path(args.register).read_text(encoding="utf-8"))
    rows_json = Path(args.rows_json) if args.rows_json else None
    stories = oq.load_stories(rows_json)
    oq.enrich(register, stories)  # in memory only, so the section carries story fields
    section = build_section(register, stories)
    path = Path(args.summary_md)
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if HEADING in text:
        text = text[: text.index(HEADING)].rstrip() + "\n"
    if section:
        text = text.rstrip() + "\n\n" + section
    path.write_text(text, encoding="utf-8")
    print(section or "No open GxP validation rows.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
