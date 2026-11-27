---
name: quality-coordination
description: Coordinate /expand-test-coverage. Never lower the CSV validator.
---

# Quality coordination

quality-agent coordinates `/expand-test-coverage` only: transcript requirements, then a strong unique Feature match whose parent Epic is in `epic.json`, then a rulebook test-case CSV. test-agent mode `from-transcript` writes the rows. `/generate-test-cases-from-user-stories` is test-agent mode `from-user-story-excel` and is not routed through quality-agent.

Public output is `artifacts/intake/test_cases/<date>-test-cases.csv`. `scripts/validate-user-story-csv.py` must exit 0. Unmatched requirements get no case row. Do not invent Epic or Feature titles. Do not lower the validator.
