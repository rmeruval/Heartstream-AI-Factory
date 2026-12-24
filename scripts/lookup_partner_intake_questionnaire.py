#!/usr/bin/env python3
"""Look up cited partner-intake questionnaire passages for a user story.

    python scripts/lookup_partner_intake_questionnaire.py --story-id 122834 --title "Case intake form validations" --query "mandatory"
    python scripts/lookup_partner_intake_questionnaire.py --query "Q10"
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from partner_intake_questionnaire_kb import ensure_current, lookup  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--story-id", default="")
    parser.add_argument("--title", default="")
    parser.add_argument("--description", default="")
    parser.add_argument("--acceptance-criteria", default="")
    parser.add_argument("--area-path", default="")
    parser.add_argument("--query", default="")
    args = parser.parse_args(argv)
    ensure_current()
    story = {
        "id": args.story_id,
        "title": args.title,
        "description": args.description,
        "acceptance_criteria": args.acceptance_criteria,
        "area_path": args.area_path,
    }
    payload = lookup(
        story=story if any(story.values()) else None,
        query=args.query,
    )
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload.get("matched") else 2


if __name__ == "__main__":
    raise SystemExit(main())
