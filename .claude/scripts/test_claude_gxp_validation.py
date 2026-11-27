#!/usr/bin/env python3
"""Tests for the Claude GxP validator (run: python .claude/scripts/test_claude_gxp_validation.py)."""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

import ado_user_story_csv_layout as layout  # noqa: E402
import claude_gxp_validation as g  # noqa: E402

f = g.gxp_impact_findings
WHY = (
    "Need Clarification because the cited text does not name the regulated use. "
    "The story does not name the use. Question: what use does this record control?"
)

assert f("User Story", "Yes", "", "Yes because it releases a batch.") == []
assert f("User Story", "No", "", "No because planning only.") == []
assert f("User Story", "Need Clarification", "", WHY) == []
assert f("User Story", "", "", "Pending question: whether this training status qualifies device service. Question: the use?") == []

assert f("User Story", "", "", ""), "blank without a pending question must fail"
assert f("User Story", "Requires Validation/Clarification", "", WHY), "retired waiver value must fail"
assert f("User Story", "Maybe", "", "x"), "unknown value must fail"
assert f("User Story", "Yes", "", ""), "Yes needs a reason"
assert f("User Story", "Yes", "", "Pending question: still open"), "pending is not a finished Yes"
assert f("User Story", "Yes", "GxP Impact: Yes", "Yes because it releases a batch."), "not in Description"

assert f("Feature", "", "", "") == []
assert f("Feature", "Need Clarification", "", "") != []
assert f("Issue", "", "", "x") != []

reg = {"items": [{"id": "DQ-GXP-001", "condition": "gxp_impact_decision", "blocking": True}]}
row = {"Work Item Type": "User Story", "GxP Impact": "Need Clarification", "GxP Reasoning": WHY + " DQ-GXP-001"}
assert g.register_findings([row], [reg]) == []
assert g.register_findings([row], [{"items": []}]), "missing DQ row"

original = layout.gxp_impact_findings
assert original("User Story", "Need Clarification", "", WHY) == []
g.install(layout)
assert layout.gxp_impact_findings("User Story", "Need Clarification", "", WHY) == []
assert layout.gxp_impact_findings("User Story", "Requires Validation/Clarification", "", WHY)

PENDING = {"Work Item Type": "User Story", "Title 3": "Route the quote", "GxP Impact": "",
           "GxP Reasoning": "Pending question: whether the quote controls a warranty. Question: Is it?"}
open_reg = {"items": [{"id": "DQ-GXP-001", "condition": "gxp_impact_decision", "status": "open", "scope": "Route the quote"}]}
assert g.pending_findings([PENDING], [open_reg]) == [], "gate-owned pending row passes"
assert g.pending_findings([PENDING], []), "pending with no gate row must fail"
assert g.pending_findings([PENDING], [{"items": [dict(open_reg["items"][0], status="waived")]}]), "a waived gate row is not pending"
assert g.pending_findings([dict(PENDING, **{"GxP Impact": "Yes"})], []) == [], "finished value is not pending"
print("claude gxp validation tests OK")
