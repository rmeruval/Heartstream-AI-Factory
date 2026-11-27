"""Run the already written FNO PS rows in the signed-in Chrome profile.

Does not author steps. Does not run BS rows. Leaves New, Delete, Post,
Transfer, and Lend unclicked by using the existing step runner.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CASES = ROOT / "artifacts" / "intake" / ".pipeline" / "2026-11-02-playwright-source-cases.json"
WORKBOOK = ROOT / "artifacts" / "intake" / ".pipeline" / "2026-11-02-msd-e2e-test-cases.xlsx"
OBSERVATIONS = ROOT / "artifacts" / "intake" / ".pipeline" / "2026-11-02-playwright-execution-results.json"
LOG = ROOT / "artifacts" / "intake" / ".pipeline" / "2026-11-02-playwright-run-log.json"
HOST = "heartstreamworkshop.operations.dynamics.com"
START = f"https://{HOST}/?cmp=HSUS"
REGISTER = ROOT / "scripts" / "playwright_register_results.py"


def load_runner():
    path = ROOT / "artifacts" / "intake" / ".pipeline" / "fno_execute_ps.py"
    spec = importlib.util.spec_from_file_location("fno_execute_ps", path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def record(case_id: str, step: str, status: str, actual: str) -> None:
    subprocess.run(
        [
            sys.executable,
            str(REGISTER),
            "--workbook",
            str(WORKBOOK),
            "--test-case-id",
            case_id,
            "--step",
            step,
            "--status",
            status,
            "--actual-result",
            actual,
        ],
        check=True,
    )


def close_case(case_id: str) -> None:
    subprocess.run(
        [
            sys.executable,
            str(REGISTER),
            "--workbook",
            str(WORKBOOK),
            "--test-case-id",
            case_id,
            "--close-case",
        ],
        check=True,
    )


def main() -> int:
    runner = load_runner()
    payload = json.loads(CASES.read_text(encoding="utf-8"))
    observations = []
    results = []
    with runner.sync_playwright() as playwright:
        context = playwright.chromium.launch_persistent_context(
            str(runner.PROFILE),
            channel="chrome",
            headless=False,
            viewport={"width": 1440, "height": 960},
        )
        page = context.pages[0] if context.pages else context.new_page()
        page.goto(START, wait_until="domcontentloaded", timeout=90000)
        print("WAITING_SIGNIN", flush=True)
        signed_in = False
        for _ in range(120):
            url = page.url
            if HOST in url and "login.microsoftonline.com" not in url:
                try:
                    page.locator("[data-dyn-controlname='NavigationSearchBox']").wait_for(timeout=3000)
                    signed_in = True
                    break
                except Exception:
                    pass
            page.wait_for_timeout(5000)
        if not signed_in:
            LOG.write_text(
                json.dumps({"signin": True, "url": page.url, "results": []}, indent=2),
                encoding="utf-8",
            )
            print("SIGNIN_TIMEOUT", flush=True)
            context.close()
            return 3
        print("SIGNED_IN", flush=True)
        runner.settle(page)
        for case in payload["cases"]:
            case_id = case["test_case_id"]
            print(f"case {case_id}", flush=True)
            page.goto(START, wait_until="domcontentloaded", timeout=60000)
            page.locator("[data-dyn-controlname='NavigationSearchBox']").wait_for(timeout=40000)
            runner.settle(page)
            actuals = []
            failed = False
            for step in case["steps"]:
                action = step["detailed_test_step"]
                try:
                    ok, actual = runner.run_action(page, action)
                except Exception as exc:
                    ok, actual = False, exc.__class__.__name__
                status = "Pass" if ok else "Fail / Blocked"
                actual = str(actual)[:500]
                record(case_id, step["step_number"], status, actual)
                actuals.append(actual)
                if not ok:
                    failed = True
                results.append(
                    {
                        "test_case_id": case_id,
                        "step": step["step_number"],
                        "status": status,
                        "actual_result": actual,
                    }
                )
                print(f"{case_id} {step['step_number']} {status}", flush=True)
                LOG.write_text(json.dumps({"signin": False, "results": results}, indent=2), encoding="utf-8")
            close_case(case_id)
            observations.append(
                {
                    "test_case_id": case_id,
                    "actual_result": " ".join(actuals),
                    "pass_fail_status": "Fail" if failed else "Pass",
                }
            )
        context.close()
    OBSERVATIONS.write_text(json.dumps({"observations": observations}, indent=2) + "\n", encoding="utf-8")
    print(f"done {len(results)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
