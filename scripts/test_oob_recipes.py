#!/usr/bin/env python3
"""Regression tests for the Dynamics 365 OOB recipe library (synthetic fixtures only).

Run: python scripts/test_oob_recipes.py
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import cursor_tc_requirement_layer as layer  # noqa: E402
import oob_recipes  # noqa: E402
from msd_test_case_xlsx_layout import (  # noqa: E402
    check_authoring_contract,
    check_oob_expansion,
    load_rulebook,
    step_enters_multiple_fields,
)

RULEBOOK = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")

COLLAPSED = [
    ("Create a call on the opportunity timeline.", "OOB-TIMELINE-CALL-001"),
    ("Create an opportunity call on the timeline.", "OOB-TIMELINE-CALL-001"),
    ("Create a Phone Call from the activity commands.", "OOB-TIMELINE-CALL-001"),
    ("Create an email on the opportunity timeline.", "OOB-TIMELINE-EMAIL-001"),
    ("Create a meeting on the opportunity timeline.", "OOB-TIMELINE-APPOINTMENT-001"),
    ("Create a task on the opportunity timeline.", "OOB-TIMELINE-TASK-001"),
    ("Add a note on the Timeline on the Notes pane.", "OOB-TIMELINE-NOTE-001"),
    ("Select Close as won.", "OOB-OPP-CLOSE-WON-001"),
    ("Click Close as lost.", "OOB-OPP-CLOSE-LOST-001"),
    ("Select Move to the next stage.", "OOB-OPP-NEXT-STAGE-001"),
]

# Sentences the rulebook still allows as ordinary steps. A recipe must never swallow them.
ORDINARY = [
    "From the left navigation menu, select Opportunities.",
    "Select Save.",
    "Select and reopen the saved record.",
    "Click OK.",
    "Enter Status reason, Actual revenue, and Close date using Test Data.",
    "Open the opportunity returned by that search.",
]


def _case(actions: list[str]) -> list[dict[str, str]]:
    return [{"step_action": text, "step_expected": "The step should complete."} for text in actions]


def test_library_validates() -> None:
    recipes = oob_recipes.load_recipes()
    assert recipes, "no recipes loaded"
    assert oob_recipes.validate_recipes(recipes) == []
    assert all(item["tenant_verified"] is False for item in recipes), "Learn-only until Playwright confirms"


def test_collapsed_sentences_match_their_recipe() -> None:
    recipes = oob_recipes.load_recipes()
    for sentence, recipe_id in COLLAPSED:
        found = oob_recipes.match_composite(sentence, recipes)
        assert found and found["id"] == recipe_id, (sentence, found and found["id"])


def test_ordinary_steps_and_own_steps_never_match() -> None:
    recipes = oob_recipes.load_recipes()
    for sentence in ORDINARY:
        assert oob_recipes.match_composite(sentence, recipes) is None, sentence
    for recipe in recipes:
        for step in recipe["steps"]:
            assert oob_recipes.match_composite(step["action"], recipes) is None, step["action"]


def test_validator_rejects_collapsed_step_and_accepts_expansion() -> None:
    recipes = oob_recipes.load_recipes()
    collapsed = _case(["Select Save.", "Create a call on the opportunity timeline."])
    findings = check_oob_expansion("TC1", collapsed, RULEBOOK)
    assert len(findings) == 1 and "OOB-TIMELINE-CALL-001" in findings[0]
    call = oob_recipes.recipe_by_id(recipes)["OOB-TIMELINE-CALL-001"]
    expanded = _case([step["action"].replace("{fields}", "Subject") for step in call["steps"]])
    assert check_oob_expansion("TC1", expanded, RULEBOOK) == []


def test_enforcement_can_be_switched_off() -> None:
    off = {"generation": {"steps": {"oob_recipes": {"enforce": False}}}}
    assert check_oob_expansion("TC1", _case(["Create a call on the opportunity timeline."]), off) == []
    assert check_oob_expansion("TC1", _case(["Create a call on the opportunity timeline."]), {}) == []


def test_traceability_requires_the_oob_row() -> None:
    recipes = oob_recipes.load_recipes()
    call = oob_recipes.recipe_by_id(recipes)["OOB-TIMELINE-CALL-001"]
    steps = _case([step["action"].replace("{fields}", "Subject") for step in call["steps"]])
    base = {"test_case_id": "TC1", "steps": steps}
    story_row = {"source_type": "US", "source_reference": "1"}
    corpus = {"stories": [{"us_ref": "1", "acceptance_items": []}]}
    analysis = {"cited_requirements": [{"id": "1"}]}
    without = layer.validate_traceability(corpus, analysis, [], [], [{**base, "traceability": [story_row]}])
    assert any("OOB-TIMELINE-CALL-001" in item for item in without), without
    oob_row = {"source_type": "OOB", "source_reference": "OOB-TIMELINE-CALL-001", "steps": "2-5"}
    with_row = layer.validate_traceability(corpus, analysis, [], [], [{**base, "traceability": [story_row, oob_row]}])
    assert with_row == [], with_row
    unknown = {"source_type": "OOB", "source_reference": "OOB-NOPE-001"}
    bad = layer.validate_traceability(corpus, analysis, [], [], [{**base, "traceability": [story_row, oob_row, unknown]}])
    assert any("unknown OOB" in item for item in bad), bad


def test_traceability_workbook_carries_url_and_verification() -> None:
    from openpyxl import load_workbook

    cases = [
        {
            "test_case_id": "TC1",
            "test_case_title": "t",
            "traceability": [{"source_type": "OOB", "source_reference": "OOB-TIMELINE-CALL-001", "steps": "2-5"}],
        }
    ]
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder) / "trace.xlsx"
        layer.attach_traceability(cases, out)
        rows = list(load_workbook(out).active.iter_rows(values_only=True))
    assert rows[0][-3:] == ("Test Steps", "Source URL", "Tenant Verified")
    assert rows[1][5] == "2-5"
    assert "learn.microsoft.com" in rows[1][6]
    assert rows[1][7].startswith("No")


def test_both_tool_trees_load_the_skill() -> None:
    """Claude Code and Cursor must both send the generator to the OOB skill."""
    tree = {
        ".claude": [
            "commands/generate-test-cases-from-user-stories.md",
            "skills/msd-test-cases-from-user-stories/SKILL.md",
            "agents/test-agent.md",
            "agents/msd-test-case-extractor.md",
            "agents/msd-test-case-user-story-author.md",
            "rules/07-testing-and-quality.md",
            "rules/09-agent-orchestration.md",
            "rules/22-behavior-provenance-and-anti-invention.md",
            "skills/d365-crm-oob-recipes/SKILL.md",
            "skills/d365-fno-oob-recipes/SKILL.md",
            "skills/d365-scm-oob-recipes/SKILL.md",
            "skills/d365-dualwrite-oob-recipes/SKILL.md",
        ],
        ".cursor": [
            "commands/generate-test-cases-from-user-stories.md",
            "skills/msd-test-cases-from-user-stories/SKILL.md",
            "agents/test-agent.md",
            "subagents/msd-test-case-extractor.md",
            "subagents/msd-test-case-user-story-author.md",
            "rules/07-testing-and-quality.mdc",
            "rules/09-agent-orchestration.mdc",
            "rules/22-behavior-provenance-and-anti-invention.mdc",
            "skills/d365-crm-oob-recipes/SKILL.md",
            "skills/d365-fno-oob-recipes/SKILL.md",
            "skills/d365-scm-oob-recipes/SKILL.md",
            "skills/d365-dualwrite-oob-recipes/SKILL.md",
        ],
    }
    for base, files in tree.items():
        for name in files:
            text = (ROOT / base / name).read_text(encoding="utf-8")
            if name.endswith("d365-crm-oob-recipes/SKILL.md"):
                assert "d365-crm-oob-recipes" in text, f"{base}/{name} does not name the OOB skill"
                continue
            if name.endswith("d365-fno-oob-recipes/SKILL.md"):
                assert "d365-fno-oob-recipes" in text, f"{base}/{name} does not name the FNO OOB skill"
                continue
            if name.endswith("d365-scm-oob-recipes/SKILL.md"):
                assert "d365-scm-oob-recipes" in text, f"{base}/{name} does not name the SCM OOB skill"
                assert "not wired" not in text.lower(), f"{base}/{name} still says the SCM library is not wired"
                continue
            if name.endswith("d365-dualwrite-oob-recipes/SKILL.md"):
                assert "d365-dualwrite-oob-recipes" in text, f"{base}/{name} does not name the Dual-write OOB skill"
                continue
            assert "d365-crm-oob-recipes" in text, f"{base}/{name} does not name the OOB skill"
            assert "d365-fno-oob-recipes" in text, f"{base}/{name} does not name the FNO OOB skill"
            assert "d365-scm-oob-recipes" in text, f"{base}/{name} does not name the SCM OOB skill"
            assert "d365-dualwrite-oob-recipes" in text, f"{base}/{name} does not name the Dual-write OOB skill"
    for name in (".claude/templates/generic-step-denylist.md", ".cursor/templates/generic-step-denylist.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "fewer than **2**" not in text, f"{name} still has a step-count floor"
        assert "d365-fno-oob-recipes" in text, f"{name} does not name the FNO recipe folder"
        assert "d365-dualwrite-oob-recipes" in text, f"{name} does not name the Dual-write recipe folder"
    assert "OOB" in (ROOT / ".cursor/subagents/msd-test-case-extractor.md").read_text(encoding="utf-8")


def test_claude_and_cursor_assets_do_not_drift() -> None:
    """Rules, commands, agents, skills, and templates are identical in both trees (wrapper aside)."""
    import tool_asset_parity as parity

    problems = parity.compare()
    assert not problems, [f"{status} {pair.claude.relative_to(ROOT)}" for status, pair, _ in problems[:5]]


def test_either_tree_alone_is_enough() -> None:
    """Delete .claude or delete .cursor: the recipes still load and the validator check still runs."""
    import shutil

    for keep in (".claude", ".cursor"):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(ROOT / keep / "skills" / oob_recipes.SKILL_NAME, root / keep / "skills" / oob_recipes.SKILL_NAME)
            saved = oob_recipes.REPO_ROOT
            oob_recipes.REPO_ROOT = root
            oob_recipes._CACHE.clear()
            try:
                recipes = oob_recipes.load_recipes()
                assert len(recipes) > 100, (keep, len(recipes))
                cfg = RULEBOOK["generation"]["steps"]["oob_recipes"]["dirs"]
                found = check_oob_expansion("TC1", _case(["Create a call on the opportunity timeline."]), RULEBOOK)
                assert found and "OOB-TIMELINE-CALL-001" in found[0], (keep, found)
                assert oob_recipes.recipe_dir(cfg).is_dir()
            finally:
                oob_recipes.REPO_ROOT = saved
                oob_recipes._CACHE.clear()
    # With neither tree present the check fails closed instead of switching itself off.
    with tempfile.TemporaryDirectory() as folder:
        saved = oob_recipes.REPO_ROOT
        oob_recipes.REPO_ROOT = Path(folder)
        oob_recipes._CACHE.clear()
        try:
            findings = check_oob_expansion("TC1", _case(["Select Save."]), RULEBOOK)
            assert findings and "not found" in findings[0], findings
        finally:
            oob_recipes.REPO_ROOT = saved
            oob_recipes._CACHE.clear()


def test_fno_trigger_matches_only_the_fno_library() -> None:
    sentence = "Create a main account category."
    fno = oob_recipes.load_library("FNO")
    crm = oob_recipes.load_library("CRM")
    found = oob_recipes.match_composite(sentence, fno)
    assert found and str(found["id"]).startswith("OOB-GL-"), found
    assert oob_recipes.match_composite(sentence, crm) is None
    fno_case = {
        "application_isv": "Finance and Operations",
        "steps": _case([sentence]),
    }
    findings = check_oob_expansion("TC-FNO", fno_case["steps"], RULEBOOK, fno_case)
    assert findings and found["id"] in findings[0], findings
    crm_case = {"application_isv": "Sales Hub", "steps": _case([sentence])}
    assert check_oob_expansion("TC-CRM", crm_case["steps"], RULEBOOK, crm_case) == []


def test_recipe_input_row_with_several_fields_passes() -> None:
    action = "Enter Account, Debit, and Credit using Test Data."
    assert step_enters_multiple_fields(action)
    fno = oob_recipes.load_library("FNO")
    assert oob_recipes.is_recipe_input_row(action, fno)
    recipe = next(
        item
        for item in fno
        if any("{fields}" in str(step.get("action") or "") for step in item.get("steps") or [])
    )
    steps = []
    for step in recipe["steps"]:
        text = str(step["action"]).replace("{fields}", "Account, Debit, and Credit")
        steps.append({"step_action": text, "step_expected": str(step.get("expected") or "The step should complete.")})
    case = {
        "test_case_id": "TC-FNO-1",
        "test_case_title": "1-AC1 — Verify: journal lines",
        "user_story_id": "1",
        "application_isv": "Finance and Operations",
        "test_case_description": "The accountant creates the journal.",
        "description": "Requirement: journal\nTest Case ID: TC-FNO-1",
        "steps": steps,
        "traceability": [{"source_type": "OOB", "source_reference": recipe["id"]}],
        "happy_path_criteria": ["The journal is created."],
    }
    findings, _critical = check_authoring_contract([case], RULEBOOK)
    assert not any("enters more than one field" in item for item in findings), findings
    bare = {
        **case,
        "traceability": [],
        "steps": _case(["Enter Topic, Currency, Company, and Owner using Test Data."]),
    }
    bare_findings, _bare_critical = check_authoring_contract([bare], RULEBOOK)
    assert any("enters more than one field" in item for item in bare_findings), bare_findings


def test_dualwrite_trigger_matches_only_the_dualwrite_library() -> None:
    sentence = "Run the dual-write health check."
    dualwrite = oob_recipes.load_library("DualWrite")
    crm = oob_recipes.load_library("CRM")
    fno = oob_recipes.load_library("FNO")
    found = oob_recipes.match_composite(sentence, dualwrite)
    assert found and str(found["id"]).startswith("OOB-DW-"), found
    assert oob_recipes.match_composite(sentence, crm) is None
    assert oob_recipes.match_composite(sentence, fno) is None
    both_case = {
        "application_isv": "Sales Hub / Finance and Operations",
        "steps": _case([sentence]),
    }
    assert check_oob_expansion("TC-BOTH", both_case["steps"], RULEBOOK, both_case) == []
    findings = check_oob_expansion("TC-DW", both_case["steps"], RULEBOOK, both_case, dual_write=True)
    assert findings and found["id"] in findings[0], findings


def test_unflagged_both_app_cases_still_skip_library_pick() -> None:
    case = {
        "application_isv": "Sales Hub / Finance and Operations",
        "description": "Create a call on the opportunity timeline.",
    }
    assert oob_recipes.library_for_case(case) is None
    assert oob_recipes.cited_libraries("Dual-write") == []
    assert "DualWrite" not in oob_recipes.APPLICATION_TOKENS
    assert "SCM" not in oob_recipes.APPLICATION_TOKENS


def test_unflagged_area_path_node2_selects_the_library() -> None:
    crm = {"area_path": r"Day2\CRM\Sales\Lead to Opportunity"}
    finance = {"area_path": r"Day2\Finance\Record to Report\General Ledger"}
    scm = {
        "area_path": r"Day2\SCM\Inventory\Inventory Management",
        "application_isv": "Finance and Operations",
    }
    assert oob_recipes.library_for_case(crm) == "CRM"
    assert oob_recipes.library_for_case(finance) == "FNO"
    assert oob_recipes.library_for_case(scm) == "SCM"
    slash = {"area_path": "Day 2 / Finance / Record to Report / General Ledger"}
    assert oob_recipes.library_for_case(slash) == "FNO"
    spaced = {"area_path": r"Day2 \ SCM \ Inventory \ Inventory Management"}
    assert oob_recipes.library_for_case(spaced) == "SCM"
    finance_ar = {"area_path": r"Day2\Finance\Order to Cash\Accounts Receivable"}
    scm_ar = {"area_path": r"Day2\SCM\Order to Cash\Accounts Receivable"}
    assert oob_recipes.library_for_case(finance_ar) == "FNO"
    assert oob_recipes.library_for_case(scm_ar) == "SCM"
    leaf_only = {"area_path": r"Day2\Accounts Receivable"}
    assert oob_recipes.library_for_case(leaf_only) is None
    for node2 in ("PLM", "ISV", "Power Platform", "Data Migration", "Infrastructure", "E2E Business Model"):
        case = {"area_path": rf"Day2\{node2}\Something"}
        assert oob_recipes.library_for_case(case) is None, node2
    both = {"area_path": r"Day2\CRM\Sales; Day2\Finance\Record to Report"}
    assert oob_recipes.library_for_case(both) is None
    fallback = {"application_isv": "Finance and Operations"}
    assert oob_recipes.library_for_case(fallback) == "FNO"
    crm_fallback = {"application_isv": "Sales Hub"}
    assert oob_recipes.library_for_case(crm_fallback) == "CRM"


def test_area_path_expansion_uses_the_selected_library() -> None:
    fno_sentence = "Create a main account category."
    scm_sentence = "Create an item arrival journal."
    finance_case = {
        "area_path": r"Day2\Finance\Record to Report\General Ledger",
        "application_isv": "Finance and Operations",
        "steps": _case([fno_sentence]),
    }
    findings = check_oob_expansion("TC-FIN", finance_case["steps"], RULEBOOK, finance_case)
    assert findings and "OOB-GL-CATEGORY-NEW-001" in findings[0], findings
    scm_on_finance = {**finance_case, "steps": _case([scm_sentence])}
    assert check_oob_expansion("TC-FIN-SCM", scm_on_finance["steps"], RULEBOOK, scm_on_finance) == []
    scm_case = {
        "area_path": r"Day2\SCM\Inventory\Inventory Management",
        "application_isv": "Finance and Operations",
        "steps": _case([scm_sentence]),
    }
    scm_findings = check_oob_expansion("TC-SCM", scm_case["steps"], RULEBOOK, scm_case)
    assert scm_findings and "OOB-SCM-INV-ARRIVAL-JRN-NEW-001" in scm_findings[0], scm_findings
    fno_on_scm = {**scm_case, "steps": _case([fno_sentence])}
    assert check_oob_expansion("TC-SCM-FNO", fno_on_scm["steps"], RULEBOOK, fno_on_scm) == []
    crm_on_scm = {**scm_case, "steps": _case(["Create a call on the opportunity timeline."])}
    assert check_oob_expansion("TC-SCM-CRM", crm_on_scm["steps"], RULEBOOK, crm_on_scm) == []


def test_dualwrite_uses_application_isv_and_scm_area_path() -> None:
    crm_case = {
        "application_isv": "Sales Hub",
        "area_path": r"Day2\CRM\Sales\Lead to Opportunity",
    }
    finance_case = {
        "application_isv": "Finance and Operations",
        "area_path": r"Day2\Finance\Record to Report\General Ledger",
    }
    finance_token = {
        "application_isv": "Finance",
        "area_path": r"Day2\Finance\Record to Report\General Ledger",
    }
    scm_case = {
        "application_isv": "Finance and Operations",
        "area_path": r"Day2\SCM\Inventory\Inventory Management",
    }
    assert oob_recipes.library_for_case(crm_case, dual_write=True) == "CRM"
    assert oob_recipes.library_for_case(finance_case, dual_write=True) == "FNO"
    assert oob_recipes.library_for_case(finance_token, dual_write=True) == "FNO"
    assert oob_recipes.library_for_case(scm_case, dual_write=True) == "SCM"
    text_only = {"description": "Run Dual-write for the customer.", "area_path": r"Day2\CRM\Sales"}
    assert oob_recipes.library_for_case(text_only) == "CRM"
    assert oob_recipes.library_for_case(text_only, dual_write=True) is None
    assert oob_recipes.cited_libraries("Dual-write") == []
    dw_sentence = "Run the dual-write health check."
    both_case = {
        "application_isv": "Sales Hub / Finance and Operations",
        "area_path": r"Day2\SCM\Inventory\Inventory Management",
        "steps": _case([dw_sentence]),
    }
    assert check_oob_expansion("TC-BOTH", both_case["steps"], RULEBOOK, both_case) == []
    findings = check_oob_expansion("TC-DW", both_case["steps"], RULEBOOK, both_case, dual_write=True)
    dualwrite = oob_recipes.load_library("DualWrite")
    found = oob_recipes.match_composite(dw_sentence, dualwrite)
    assert found and findings and found["id"] in findings[0], findings
    scm_sentence = "Create an item arrival journal."
    scm_dw = {**scm_case, "steps": _case([scm_sentence])}
    scm_findings = check_oob_expansion("TC-DW-SCM", scm_dw["steps"], RULEBOOK, scm_dw, dual_write=True)
    assert scm_findings and "OOB-SCM-INV-ARRIVAL-JRN-NEW-001" in scm_findings[0], scm_findings


def test_fno_traceability_id_resolves() -> None:
    ids = oob_recipes.recipe_ids(oob_recipes.load_all_recipes())
    assert "OOB-TIMELINE-CALL-001" in ids
    assert any(item.startswith("OOB-GL-") for item in ids)
    assert any(item.startswith("OOB-SCM-") for item in ids)
    assert any(item.startswith("OOB-DW-") for item in ids)
    corpus = {"stories": [{"us_ref": "1", "acceptance_items": []}]}
    analysis = {"cited_requirements": [{"id": "1"}]}
    recipe_id = next(item for item in ids if item.startswith("OOB-GL-"))
    scm_id = next(item for item in ids if item.startswith("OOB-SCM-"))
    case = {
        "test_case_id": "TC1",
        "steps": _case(["Select Save."]),
        "traceability": [
            {"source_type": "US", "source_reference": "1"},
            {"source_type": "OOB", "source_reference": recipe_id},
        ],
    }
    assert layer.validate_traceability(corpus, analysis, [], [], [case]) == []
    scm_case = {
        "test_case_id": "TC-SCM",
        "steps": _case(["Select Save."]),
        "traceability": [
            {"source_type": "US", "source_reference": "1"},
            {"source_type": "OOB", "source_reference": scm_id},
        ],
    }
    assert layer.validate_traceability(corpus, analysis, [], [], [scm_case]) == []
    assert oob_recipes.expanded_recipes(["Select Save."], oob_recipes.load_all_recipes()) == []


def test_tool_paths_find_the_surviving_tree() -> None:
    import tool_paths

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / ".claude").mkdir()
        (root / ".claude" / "config.yaml").write_text("x: 1\n", encoding="utf-8")
        assert tool_paths.asset("config.yaml", root) == root / ".claude" / "config.yaml"
        (root / ".cursor").mkdir()
        (root / ".cursor" / "config.yaml").write_text("x: 2\n", encoding="utf-8")
        assert tool_paths.asset("config.yaml", root) == root / ".cursor" / "config.yaml"


def main() -> int:
    tests = [value for name, value in sorted(globals().items()) if name.startswith("test_") and callable(value)]
    failed = 0
    for test in tests:
        try:
            test()
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {test.__name__}: {exc!r}")
        else:
            print(f"PASS {test.__name__}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
