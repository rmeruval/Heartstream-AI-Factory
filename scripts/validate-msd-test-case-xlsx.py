#!/usr/bin/env python3
"""Validate an MSD user-story test-case xlsx against docs/intake/msd-test-case-rulebook.yaml.

Usage:
  python scripts/validate-msd-test-case-xlsx.py --xlsx path/to/out.xlsx
  python scripts/validate-msd-test-case-xlsx.py --xlsx out.xlsx --report artifacts/intake/test_cases/validation.json

Exit 0 when the shape check passes and the Open DQ gate exits 0 (COMPLETE).
Exit 1 when the shape check fails and the gate does not block.
Exit 2 when the Open DQ gate exits 2 or fails unexpectedly (BLOCKED). COMPLETE is not emitted.
Does not read the bootstrap execution-plan workbook.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from msd_test_case_coherence import check_cases_coherence  # noqa: E402
from msd_test_case_distinct import check_cases_distinct  # noqa: E402
from msd_test_case_xlsx_layout import (  # noqa: E402
    check_acceptance_coverage,
    check_authoring_contract,
    load_rulebook,
    validate_workbook,
)
from open_dq_enforcement import add_register_arguments, attach_open_dq_gate, write_blocked  # noqa: E402
from workflow_status_report import emit_workflow_status  # noqa: E402

DEFAULT_RULEBOOK = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"


def _load_authored(cases_json: str | None) -> tuple[list, dict]:
    if not cases_json:
        return [], {}
    payload = json.loads(Path(cases_json).read_text(encoding="utf-8"))
    if isinstance(payload, list):
        return [case for case in payload if isinstance(case, dict)], {}
    if isinstance(payload, dict):
        authored = payload.get("cases") if isinstance(payload.get("cases"), list) else []
        meta = payload.get("meta") if isinstance(payload.get("meta"), dict) else {}
        gaps = payload.get("gaps") if isinstance(payload.get("gaps"), list) else []
        meta = dict(meta)
        meta["gaps"] = gaps
        return [case for case in authored if isinstance(case, dict)], meta
    return [], {}


def _normalize_case(case: dict) -> dict:
    """Map import-sheet role names onto the checks that read the legacy keys."""
    out = dict(case)
    if not out.get("preconditions"):
        out["preconditions"] = out.get("pretest_setup") or ""
    if not out.get("test_case_description"):
        out["test_case_description"] = out.get("description") or ""
    if not out.get("test_case_title"):
        out["test_case_title"] = out.get("title") or ""
    if not out.get("area_path"):
        out["area_path"] = out.get("Area Path") or ""
    steps = []
    for step in out.get("steps") or []:
        if not isinstance(step, dict):
            continue
        copied = dict(step)
        copied["detailed_test_step"] = copied.get("detailed_test_step") or copied.get("step_action") or ""
        copied["expected_result"] = copied.get("expected_result") or copied.get("step_expected") or ""
        steps.append(copied)
    out["steps"] = steps
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--xlsx", required=True, help="Generated user-story test-case workbook")
    parser.add_argument("--rulebook", default=str(DEFAULT_RULEBOOK))
    parser.add_argument("--report", help="Optional JSON report path")
    parser.add_argument(
        "--cases-json",
        help="Optional case JSON. Used for source_locator overlap; text checks still use the workbook.",
    )
    parser.add_argument(
        "--dual-write",
        action="store_true",
        help="Enforce OOB expansion against the CRM, FNO, SCM, and Dual-write recipe libraries.",
    )
    parser.add_argument(
        "--companion",
        help="Optional consultant companion workbook. Validated when supplied.",
    )
    add_register_arguments(parser)
    args = parser.parse_args()

    xlsx_path = Path(args.xlsx).resolve()
    rulebook_path = Path(args.rulebook).resolve()
    if not rulebook_path.is_file():
        print(f"FAIL: rulebook not found: {rulebook_path}", file=sys.stderr)
        return 1
    if not xlsx_path.is_file():
        print(f"FAIL: xlsx not found: {xlsx_path}", file=sys.stderr)
        return 1

    rulebook = load_rulebook(rulebook_path)
    findings, critical = validate_workbook(rulebook, xlsx_path)

    authored, meta = _load_authored(args.cases_json)
    cases = [_normalize_case(case) for case in authored]

    coherence_cfg = (rulebook.get("validation") or {}).get("precondition_coherence") or {}
    if coherence_cfg.get("enabled", True) and critical == 0 and cases:
        try:
            coh_findings, coh_critical = check_cases_coherence(cases, rulebook)
            findings.extend(coh_findings)
            critical += coh_critical
        except Exception as exc:  # noqa: BLE001
            findings.append(f"precondition coherence check error: {exc}")
            critical += 1

    coverage_cfg = (rulebook.get("validation") or {}).get("acceptance_coverage") or {}
    if coverage_cfg.get("enabled", True) and cases:
        try:
            cov_findings, cov_critical = check_acceptance_coverage(cases, rulebook)
            findings.extend(cov_findings)
            critical += cov_critical
            contract_findings, contract_critical = check_authoring_contract(
                cases, rulebook, meta, dual_write=args.dual_write
            )
            findings.extend(contract_findings)
            critical += contract_critical
        except Exception as exc:  # noqa: BLE001
            findings.append(f"acceptance coverage check error: {exc}")
            critical += 1

    distinct_cfg = (rulebook.get("validation") or {}).get("distinct_cases") or {}
    if distinct_cfg.get("enabled", True) and cases:
        try:
            distinct_findings = check_cases_distinct(cases, rulebook)
            findings.extend(distinct_findings)
            if str(distinct_cfg.get("severity") or "critical") == "critical":
                critical += len(distinct_findings)
        except Exception as exc:  # noqa: BLE001
            findings.append(f"distinct outcome check error: {exc}")
            critical += 1
    if args.companion:
        try:
            from write_functional_tc_companion import validate_companion

            companion_findings = validate_companion(Path(args.companion), cases or None)
            findings.extend(companion_findings)
            critical += len(companion_findings)
        except Exception as exc:  # noqa: BLE001
            findings.append(f"companion workbook check error: {exc}")
            critical += 1
    status = "FAIL" if critical else "PASS"
    result = {
        "status": status,
        "critical": critical,
        "findings": findings,
        "xlsx": str(xlsx_path),
        "rulebook": str(rulebook_path),
        "rulebook_id": rulebook.get("rulebook_id"),
    }
    code = attach_open_dq_gate(
        result,
        register=args.register,
        no_require_register=args.no_require_register,
    )
    if args.report:
        out = Path(args.report)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    if code == 2:
        write_blocked(result)
    else:
        emit_workflow_status(result)
    return code


if __name__ == "__main__":
    sys.exit(main())
