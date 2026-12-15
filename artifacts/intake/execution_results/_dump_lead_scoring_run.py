"""Dump the CRM run set for the Lead Scoring execute command."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


results = load("playwright_execution_results_xlsx", ROOT / "scripts" / "playwright_execution_results_xlsx.py")
resolve = load("resolve_playwright_application", ROOT / "scripts" / "resolve_playwright_application.py")

TOKENS = ["CRM", "Sales", "Sales Hub", "Customer Service Hub"]
BOOKS = [
    ("Sprint_1", ROOT / "Sprints" / "Sprint_1" / "Lead_Scoring" / "2026-12-12_TestCases_Lead_Scoring.xlsx"),
    ("Sprint_2", ROOT / "Sprints" / "Sprint_2" / "Lead_Scoring" / "2026-12-12_TestCases_Lead_Scoring.xlsx"),
]

out = []
for sprint, path in BOOKS:
    wb = results.load_workbook(path, read_only=True, data_only=True)
    try:
        ado_rows = results._ado_parser()._rows_from_ado_grid(
            list(wb["Test Cases"].iter_rows(values_only=True))
        )
    finally:
        wb.close()
    cases = results.cases_from_ado_rows(ado_rows or [])
    selected = results.cases_for_application(cases, TOKENS)
    for case in selected:
        story = case["test_case_id"].split("-")[1]
        out.append(
            {
                "sprint": sprint,
                "test_case_id": case["test_case_id"],
                "title": case["test_case_title"],
                "application": case["application"],
                "steps": [
                    {
                        "n": step["step_number"],
                        "action": step["detailed_test_step"],
                        "expected": step["expected_result"],
                    }
                    for step in case["steps"]
                ],
            }
        )

dest = ROOT / "artifacts" / "intake" / "execution_results" / "2026-12-12-lead-scoring-crm-run-set.json"
dest.write_text(json.dumps(out, indent=2), encoding="utf-8")
print(f"cases {len(out)} steps {sum(len(c['steps']) for c in out)} -> {dest}")
