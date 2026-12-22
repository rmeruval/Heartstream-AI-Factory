#!/usr/bin/env python3
"""Pre-author click-path tests. Unmatched recipes withhold case JSON."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_SCRIPT = ROOT / "scripts" / "preauthor_click_path.py"
_spec = importlib.util.spec_from_file_location("preauthor_click_path", _SCRIPT)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"cannot load {_SCRIPT}")
click = importlib.util.module_from_spec(_spec)
sys.modules["preauthor_click_path"] = click
_spec.loader.exec_module(click)


def _write_stories(path: Path, acceptance: str, title: str = "Monitor financial performance") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(
            {
                "stories": [
                    {
                        "id": "103823",
                        "title": title,
                        "description": "Management reporting of cost and revenue after allocation",
                        "acceptance_criteria": acceptance,
                        "acceptance_criteria_bullets": [acceptance],
                        "area_path": "Heartstream\\Finance\\Reporting",
                        "source_locator": "stories.json#row-2",
                    }
                ]
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def test_unmatched_recipe_opens_blocking_question_and_writes_no_case_json(tmp: Path) -> None:
    stories = tmp / "stories.json"
    paths = tmp / "click-paths.json"
    register = tmp / "open-dq.json"
    cases = tmp / "cases.json"
    _write_stories(stories, "Management P&L reports show revenue, cost and margin after allocations.")
    code = click.main(
        [
            "check",
            "--stories",
            str(stories),
            "--library",
            "FNO",
            "--register",
            str(register),
            "--out",
            str(paths),
            "--cases",
            str(cases),
        ]
    )
    assert code == 2
    assert not cases.exists()
    payload = json.loads(paths.read_text(encoding="utf-8"))
    assert payload["actions"][0]["status"] == "open"
    question = payload["actions"][0]["question"]
    assert "click path or sitemap page" in question
    assert "Trial balance" not in question
    register_doc = json.loads(register.read_text(encoding="utf-8"))
    assert register_doc["items"][0]["blocking"] is True
    assert register_doc["items"][0]["condition"] == "oob_recipe_missing"
    assert register_doc["items"][0]["status"] == "open"
    try:
        click.main(["author", "--paths", str(paths), "--library", "FNO", "--out", str(cases)])
        raise AssertionError("author wrote case JSON while the click-path question was open")
    except SystemExit as exc:
        assert exc.code != 0
    assert not cases.exists()


def test_answered_sitemap_page_writes_numbered_steps(tmp: Path) -> None:
    stories = tmp / "stories.json"
    paths = tmp / "click-paths.json"
    register = tmp / "open-dq.json"
    cases = tmp / "authored.json"
    _write_stories(stories, "Management P&L reports show revenue, cost and margin after allocations.")
    assert (
        click.main(
            [
                "check",
                "--stories",
                str(stories),
                "--library",
                "FNO",
                "--register",
                str(register),
                "--out",
                str(paths),
            ]
        )
        == 2
    )
    register_doc = json.loads(register.read_text(encoding="utf-8"))
    register_doc["items"][0]["status"] = "answered"
    register_doc["items"][0]["answer"] = "Trial balance"
    register_doc["items"][0]["resolved_at"] = "2026-12-22T00:00:00+00:00"
    register.write_text(json.dumps(register_doc, indent=2) + "\n", encoding="utf-8")
    assert (
        click.main(
            [
                "check",
                "--stories",
                str(stories),
                "--library",
                "FNO",
                "--register",
                str(register),
                "--out",
                str(paths),
            ]
        )
        == 0
    )
    payload = json.loads(paths.read_text(encoding="utf-8"))
    assert payload["actions"][0]["status"] == "answered"
    assert payload["actions"][0]["sitemap_page"] == "Trial balance"
    assert click.main(["author", "--paths", str(paths), "--library", "FNO", "--out", str(cases)]) == 0
    authored = json.loads(cases.read_text(encoding="utf-8"))
    steps = authored["cases"][0]["steps"]
    assert authored["cases"][0]["blocked"] is False
    assert steps[0]["step"] == "1"
    assert "Trial balance" in steps[0]["step_action"]
    assert all("To be confirmed" not in step["step_expected"] for step in steps)
    assert all(step["step"].isdigit() for step in steps)


def test_answered_click_path_writes_one_step_per_named_click(tmp: Path) -> None:
    stories = tmp / "stories.json"
    paths = tmp / "click-paths.json"
    register = tmp / "open-dq.json"
    cases = tmp / "authored.json"
    _write_stories(stories, "Management P&L reports show revenue, cost and margin after allocations.")
    click.main(
        [
            "check",
            "--stories",
            str(stories),
            "--library",
            "FNO",
            "--register",
            str(register),
            "--out",
            str(paths),
        ]
    )
    register_doc = json.loads(register.read_text(encoding="utf-8"))
    register_doc["items"][0]["status"] = "answered"
    register_doc["items"][0]["answer"] = "Expand the navigation pane → Click Trial balance under Inquiries and reports"
    register_doc["items"][0]["resolved_at"] = "2026-12-22T00:00:00+00:00"
    register.write_text(json.dumps(register_doc, indent=2) + "\n", encoding="utf-8")
    assert (
        click.main(
            [
                "check",
                "--stories",
                str(stories),
                "--library",
                "FNO",
                "--register",
                str(register),
                "--out",
                str(paths),
            ]
        )
        == 0
    )
    click.main(["author", "--paths", str(paths), "--library", "FNO", "--out", str(cases)])
    steps = json.loads(cases.read_text(encoding="utf-8"))["cases"][0]["steps"]
    assert [step["step"] for step in steps] == ["1", "2"]
    assert "Expand the navigation pane" in steps[0]["step_action"]
    assert "Trial balance" in steps[1]["step_action"]
    assert all("To be confirmed" not in step["step_expected"] for step in steps)


def test_waived_click_path_may_stay_blocked(tmp: Path) -> None:
    stories = tmp / "stories.json"
    paths = tmp / "click-paths.json"
    register = tmp / "open-dq.json"
    cases = tmp / "authored.json"
    _write_stories(stories, "Management P&L reports show revenue, cost and margin after allocations.")
    click.main(
        [
            "check",
            "--stories",
            str(stories),
            "--library",
            "FNO",
            "--register",
            str(register),
            "--out",
            str(paths),
        ]
    )
    register_doc = json.loads(register.read_text(encoding="utf-8"))
    register_doc["items"][0]["status"] = "waived"
    register_doc["items"][0]["answer"] = "Operator waived the click path."
    register_doc["items"][0]["resolved_at"] = "2026-12-22T00:00:00+00:00"
    register.write_text(json.dumps(register_doc, indent=2) + "\n", encoding="utf-8")
    assert (
        click.main(
            [
                "check",
                "--stories",
                str(stories),
                "--library",
                "FNO",
                "--register",
                str(register),
                "--out",
                str(paths),
            ]
        )
        == 0
    )
    click.main(["author", "--paths", str(paths), "--library", "FNO", "--out", str(cases)])
    case = json.loads(cases.read_text(encoding="utf-8"))["cases"][0]
    assert case["blocked"] is True
    assert case["steps"][0]["step_expected"] == "To be confirmed."
    assert "Trial balance" not in case["steps"][0]["step_action"]


def test_story_named_sitemap_page_is_not_asked_again(tmp: Path) -> None:
    stories = tmp / "stories.json"
    paths = tmp / "click-paths.json"
    register = tmp / "open-dq.json"
    _write_stories(stories, "Open Trial balance and review the closing balance.")
    code = click.main(
        [
            "check",
            "--stories",
            str(stories),
            "--library",
            "FNO",
            "--register",
            str(register),
            "--out",
            str(paths),
        ]
    )
    payload = json.loads(paths.read_text(encoding="utf-8"))
    assert payload["actions"][0]["sitemap_page"] == "Trial balance"
    assert payload["actions"][0]["status"] == "named_sitemap"
    assert code == 0


def main() -> None:
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        test_unmatched_recipe_opens_blocking_question_and_writes_no_case_json(Path(folder) / "unmatched")
    with tempfile.TemporaryDirectory() as folder:
        test_answered_sitemap_page_writes_numbered_steps(Path(folder) / "answered-page")
    with tempfile.TemporaryDirectory() as folder:
        test_answered_click_path_writes_one_step_per_named_click(Path(folder) / "answered-path")
    with tempfile.TemporaryDirectory() as folder:
        test_waived_click_path_may_stay_blocked(Path(folder) / "waived")
    with tempfile.TemporaryDirectory() as folder:
        test_story_named_sitemap_page_is_not_asked_again(Path(folder) / "named")
    print("PASS")


if __name__ == "__main__":
    main()
