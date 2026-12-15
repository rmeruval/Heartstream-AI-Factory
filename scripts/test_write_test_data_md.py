#!/usr/bin/env python3
"""Regression tests for shared prerequisite test data and case execution files.

Run: python scripts/test_write_test_data_md.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_test_data_md import main as validate_main  # noqa: E402
from write_test_data_md import (  # noqa: E402
    TestDataError,
    main as write_main,
    validate_payload,
    write_all,
)


def _payload() -> dict:
    return {
        "feature": "data (19)",
        "prerequisites": [
            {
                "id": "opportunity-hs-opp-116767",
                "heading": "Opportunity HS-OPP-116767",
                "entity": "Opportunity",
                "key_field": "Topic",
                "key_value": "HS-OPP-116767",
                "share_key": "Opportunity|Topic|HS-OPP-116767|open",
                "used_by": ["TC-116767-001", "TC-116767-002"],
                "fields": [
                    {
                        "name": "Topic",
                        "value": "HS-OPP-116767",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Currency",
                        "value": "US Dollar",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Company",
                        "value": "HS Test Account",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Owner",
                        "value": "Alex Tester",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                ],
            }
        ],
        "cases": [
            {
                "test_case_id": "TC-116767-001",
                "title": "116767-AC1 — Verify: more than one contact is added on the opportunity",
                "application": "Sales Hub",
                "use": "existing",
                "blocked": False,
                "record_opened": {
                    "entity": "Opportunity",
                    "field": "Topic",
                    "value": "HS-OPP-116767",
                    "prerequisite_id": "opportunity-hs-opp-116767",
                },
                "creates": None,
                "execution_fields": [
                    {
                        "name": "Contact 1",
                        "value": "Jordan Hale",
                        "role": "execution",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Contact 2",
                        "value": "Riley Chen",
                        "role": "execution",
                        "note": "tester data, not a story fact",
                    },
                ],
            },
            {
                "test_case_id": "TC-116767-002",
                "title": "116767-AC2 — Verify: the contact role is updated",
                "application": "Sales Hub",
                "use": "existing",
                "blocked": False,
                "record_opened": {
                    "entity": "Opportunity",
                    "field": "Topic",
                    "value": "HS-OPP-116767",
                    "prerequisite_id": "opportunity-hs-opp-116767",
                },
                "creates": None,
                "execution_fields": [
                    {
                        "name": "Role",
                        "value": "Decision Maker",
                        "role": "execution",
                        "note": "tester data, not a story fact",
                    }
                ],
            },
            {
                "test_case_id": "TC-116917-001",
                "title": "116917-AC1 — Verify: the opportunity is created",
                "application": "Sales Hub",
                "use": "create",
                "blocked": False,
                "record_opened": None,
                "creates": {
                    "entity": "Opportunity",
                    "key_field": "Topic",
                    "key_value": "HS-OPP-116917",
                },
                "execution_fields": [
                    {
                        "name": "Topic",
                        "value": "HS-OPP-116917",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Currency",
                        "value": "US Dollar",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Company",
                        "value": "HS Test Account",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Owner",
                        "value": "Alex Tester",
                        "role": "required",
                        "note": "tester data, not a story fact",
                    },
                    {
                        "name": "Contact",
                        "value": "Pat Contact",
                        "role": "asked",
                        "note": "tester data, not a story fact",
                    },
                ],
            },
            {
                "test_case_id": "TC-116767-004",
                "title": "Blocked shell",
                "application": "Sales Hub",
                "use": "blocked",
                "blocked": True,
                "record_opened": None,
                "creates": None,
                "execution_fields": [],
            },
        ],
    }


def test_shared_record_is_written_once_and_case_files_stay_execution_only() -> None:
    payload = _payload()
    with tempfile.TemporaryDirectory() as tmp:
        feature_dir = Path(tmp)
        written = write_all(payload, feature_dir)
        feature = (feature_dir / "prerequisite-test-data.md").read_text(encoding="utf-8")
        assert feature.count("## Opportunity HS-OPP-116767") == 1
        assert "Used by: TC-116767-001, TC-116767-002" in feature
        assert "HS-OPP-116917" not in feature
        assert "TC-116767-004" not in feature
        assert "Jordan Hale" not in feature
        case = (feature_dir / "116767" / "TC-116767-001" / "test-data.md").read_text(encoding="utf-8")
        assert "Use: existing" in case
        assert "Opportunity Topic = HS-OPP-116767" in case
        assert "Contact 1 = Jordan Hale" in case
        assert "Currency = US Dollar" not in case
        assert (
            "Defined in ../../prerequisite-test-data.md. This file does not create that record."
            in case
        )
        assert "Defined in ../prerequisite-test-data.md." not in case
        created = (feature_dir / "116917" / "TC-116917-001" / "test-data.md").read_text(encoding="utf-8")
        assert "Use: create" in created
        assert "## Record opened\nNone." in created
        assert "Contact = Pat Contact (asked by this case, tester data, not a story fact)" in created
        blocked = (feature_dir / "116767" / "TC-116767-004" / "test-data.md").read_text(encoding="utf-8")
        assert "This case is blocked" in blocked
        json_path = feature_dir / "payload.json"
        json_path.write_text(json.dumps(payload), encoding="utf-8")
        assert validate_main(["--json", str(json_path), "--feature-dir", str(feature_dir)]) == 0
        assert write_main(["--json", str(json_path), "--feature-dir", str(feature_dir)]) == 0
        assert len(written) == 5


def test_case_that_repeats_a_prerequisite_field_fails() -> None:
    payload = _payload()
    payload["cases"][0]["execution_fields"].append(
        {
            "name": "Topic",
            "value": "HS-OPP-116767",
            "role": "required",
            "note": "tester data, not a story fact",
        }
    )
    errors = validate_payload(payload)
    assert any("repeats prerequisite field Topic" in error for error in errors)


def test_duplicate_share_key_fails() -> None:
    payload = _payload()
    extra = json.loads(json.dumps(payload["prerequisites"][0]))
    extra["id"] = "opportunity-copy"
    extra["heading"] = "Opportunity copy"
    payload["prerequisites"].append(extra)
    errors = validate_payload(payload)
    assert any("could have been one record" in error for error in errors)


def test_modification_value_in_the_feature_file_fails() -> None:
    payload = _payload()
    payload["prerequisites"][0]["fields"].append(
        {
            "name": "Role",
            "value": "Decision Maker",
            "role": "execution",
            "note": "tester data, not a story fact",
        }
    )
    errors = validate_payload(payload)
    assert any("modification field Role is in the feature file" in error for error in errors)


def test_optional_field_fails() -> None:
    payload = _payload()
    payload["prerequisites"][0]["fields"].append(
        {"name": "Budget Amount", "value": "100", "role": "optional", "note": ""}
    )
    errors = validate_payload(payload)
    assert any("optional field Budget Amount is included" in error for error in errors)


def test_story_id_that_disagrees_with_the_case_id_fails() -> None:
    payload = _payload()
    payload["cases"][0]["user_story_id"] = "999"
    errors = validate_payload(payload)
    assert any("does not match" in error for error in errors)
    with tempfile.TemporaryDirectory() as tmp:
        feature_dir = Path(tmp)
        try:
            write_all(payload, feature_dir)
        except TestDataError as exc:
            assert any("does not match" in error for error in exc.errors)
        else:
            raise AssertionError("writer accepted a mismatched story id")
        assert not (feature_dir / "999").exists()
        assert not (feature_dir / "TC-116767-001").exists()
        assert not (feature_dir / "prerequisite-test-data.md").exists()


def test_create_case_is_rejected_when_it_is_also_a_feature_row() -> None:
    payload = _payload()
    payload["prerequisites"].append(
        {
            "id": "opportunity-hs-opp-116917",
            "heading": "Opportunity HS-OPP-116917",
            "entity": "Opportunity",
            "key_field": "Topic",
            "key_value": "HS-OPP-116917",
            "share_key": "Opportunity|Topic|HS-OPP-116917|new",
            "used_by": ["TC-116917-001"],
            "fields": [
                {
                    "name": "Topic",
                    "value": "HS-OPP-116917",
                    "role": "required",
                    "note": "tester data, not a story fact",
                }
            ],
        }
    )
    errors = validate_payload(payload)
    assert any("adds the record it creates to the feature file" in error for error in errors)
    with tempfile.TemporaryDirectory() as tmp:
        try:
            write_all(payload, Path(tmp))
        except TestDataError as exc:
            assert exc.errors
        else:
            raise AssertionError("writer accepted a create record in the feature file")


def test_write_leaves_case_details_and_manual_checks() -> None:
    payload = _payload()
    with tempfile.TemporaryDirectory() as tmp:
        feature = Path(tmp)
        folder = feature / "116767" / "TC-116767-001"
        folder.mkdir(parents=True)
        details = folder / "test-case-details.md"
        checks = folder / "manual-checks.md"
        details.write_text("details stay\n", encoding="utf-8")
        checks.write_text("checks stay\n", encoding="utf-8")
        write_all(payload, feature)
        assert details.read_text(encoding="utf-8") == "details stay\n"
        assert checks.read_text(encoding="utf-8") == "checks stay\n"
        assert (folder / "test-data.md").is_file()


def main() -> None:
    test_shared_record_is_written_once_and_case_files_stay_execution_only()
    test_case_that_repeats_a_prerequisite_field_fails()
    test_duplicate_share_key_fails()
    test_modification_value_in_the_feature_file_fails()
    test_optional_field_fails()
    test_story_id_that_disagrees_with_the_case_id_fails()
    test_create_case_is_rejected_when_it_is_also_a_feature_row()
    test_write_leaves_case_details_and_manual_checks()
    print("PASS")


if __name__ == "__main__":
    main()
