#!/usr/bin/env python3
"""Look up cited FDD passages for a feature and optional user story.

    python scripts/lookup_fdd_knowledge.py --feature-title "67 - Lead Scoring & Qualification" --story-id 110464
    python scripts/lookup_fdd_knowledge.py --feature-title "OOB BPM 6 - Case Handling Operating Model" --query "queue routing category"
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from fdd_knowledge_base import lookup  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feature-title", required=True)
    parser.add_argument("--story-id", default="")
    parser.add_argument("--title", default="")
    parser.add_argument("--description", default="")
    parser.add_argument("--acceptance-criteria", default="")
    parser.add_argument("--query", default="")
    parser.add_argument("--out-dir", type=Path)
    args = parser.parse_args(argv)
    story = {
        "id": args.story_id,
        "title": args.title,
        "description": args.description,
        "acceptance_criteria": args.acceptance_criteria,
    }
    payload = lookup(
        feature_title=args.feature_title,
        story=story if any(story.values()) else None,
        query=args.query,
        out_dir=args.out_dir,
    )
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload.get("matched") else 2


if __name__ == "__main__":
    raise SystemExit(main())
