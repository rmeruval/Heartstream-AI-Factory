#!/usr/bin/env python3
"""Selection, reconcile, and approval tests for the Azure DevOps push script. No network."""
from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "push_user_stories_to_ado",
    ROOT / "scripts" / "push-user-stories-to-ado.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


def row(wit: str, title: str) -> dict:
    column = {"Workshop": "Title 1", "Feature": "Title 2"}.get(wit, "Title 3")
    return {"Work Item Type": wit, column: title, "Description": "As a tester, I need to push, so that ADO has the row."}


class PushSelectionTest(unittest.TestCase):
    def test_limit_keeps_two_stories_and_their_parents(self) -> None:
        rows = [
            row("Workshop", "Workshop 3"),
            row("Feature", "70 - Ingestion"),
            row("User Story", "Connect CRM"),
            row("User Story", "Ingest orders"),
            row("Feature", "61 - Research"),
            row("User Story", "Account profiles"),
        ]
        selected = MODULE.select_rows(rows, 2)
        titles = [MODULE.row_title(item) for item in selected]
        self.assertEqual(titles, ["Workshop 3", "70 - Ingestion", "Connect CRM", "Ingest orders"])

    def test_patch_escapes_plain_description_and_links_parent(self) -> None:
        body = MODULE.patch_document(
            row("User Story", "Connect CRM"),
            "https://dev.azure.com/msnazar/Heartstream/_apis/wit/workitems/10",
            set(),
        )
        paths = [op["path"] for op in body]
        self.assertIn("/fields/System.Title", paths)
        self.assertIn("/relations/-", paths)
        description = next(op for op in body if op["path"] == "/fields/System.Description")
        self.assertTrue(description["value"].startswith("<div>"))
        self.assertNotIn("<script", description["value"])


def described(wit: str, title: str, description: str) -> dict:
    item = row(wit, title)
    item["Description"] = description
    return item


def ado(item_id: int, ado_type: str, title: str, description: str = "", parent_id: int | None = None) -> dict:
    return {
        "id": item_id,
        "ado_type": ado_type,
        "title": title,
        "description": description,
        "parent_id": parent_id,
    }


def approval(items: list, resolutions: list | None = None, phrase: str = "approve") -> dict:
    return {
        "decision": "approve",
        "operator_phrase": phrase,
        "preview_sha256": MODULE.preview_hash(items),
        "resolutions": resolutions or [],
    }


def tracker() -> tuple[list, object]:
    calls: list[dict] = []

    def create_fn(ado_type: str, item: dict, parent_url: str | None) -> dict:
        calls.append({"ado_type": ado_type, "title": MODULE.row_title(item), "parent_url": parent_url})
        work_item_id = 800 + len(calls)
        return {
            "id": work_item_id,
            "url": f"https://dev.azure.com/msnazar/Heartstream_agile/_apis/wit/workitems/{work_item_id}",
        }

    return calls, create_fn


def _message(caught: SystemExit) -> str:
    code = caught.code
    return code if isinstance(code, str) else str(caught)


class PushReconcileTest(unittest.TestCase):
    def test_reuses_feature_and_epic_when_description_differs(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08 Finance", "Workshop text"),
            ado(20, "Feature", "171 -  Asset Transaction Management", "<div>Old text</div>", 10),
            ado(31, "User Story", "Record the asset location", "elsewhere", 99),
        ]
        rows = [
            described("Workshop", "WS-08 Finance", "Different workshop"),
            described("Feature", "171 - Asset Transaction Management", "Topic text"),
            described("User Story", "Record the asset location", "Record it"),
            described("User Story", "Set service life", "Set it"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        feature = next(item for item in items if item["type"] == "Feature")
        self.assertEqual(feature["action"], "reuse")
        self.assertEqual(feature["existing_id"], 20)
        self.assertIs(feature["description_match"], False)
        self.assertEqual(feature["workbook_description"], "topic text")
        self.assertEqual(feature["existing_description"], "old text")
        self.assertEqual(feature["parent_id"], 10)
        epic = next(item for item in items if item["type"] == "Workshop")
        self.assertEqual(epic["action"], "reuse")
        self.assertEqual(epic["existing_id"], 10)
        self.assertIs(epic["description_match"], False)
        elsewhere = next(item for item in items if item["title"] == "Record the asset location")
        self.assertEqual(elsewhere["action"], "review")
        self.assertEqual(elsewhere["parent_id"], 20)
        self.assertEqual(elsewhere["also_found_under"][0]["id"], 31)
        calls, create_fn = tracker()
        outcome = MODULE.push_selected(rows, catalog, approval(items), "msnazar", "Heartstream_agile", create_fn)
        self.assertEqual([call["title"] for call in calls], ["Set service life"])
        self.assertIn("/workitems/20", calls[0]["parent_url"])
        self.assertEqual([entry["id"] for entry in outcome["reused"]], [10, 20])
        self.assertEqual(outcome["skipped"], [])
        self.assertEqual(outcome["review"][0]["id"], 31)

    def test_creates_feature_when_title_is_new(self) -> None:
        catalog = [ado(10, "Epic", "WS-08 Finance", "Workshop text")]
        rows = [
            described("Workshop", "WS-08 Finance", "Workshop text"),
            described("Feature", "999 - New topic", "New topic"),
            described("User Story", "Set service life", "Set it"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        feature = next(item for item in items if item["type"] == "Feature")
        self.assertEqual(feature["action"], "create")
        self.assertIsNone(feature["existing_id"])
        calls, create_fn = tracker()
        MODULE.push_selected(
            rows, catalog, approval(items, phrase="yes"), "msnazar", "Heartstream_agile", create_fn
        )
        self.assertEqual([call["ado_type"] for call in calls], ["Feature", "User Story"])
        self.assertIn("/workitems/10", calls[0]["parent_url"])
        self.assertIn("/workitems/801", calls[1]["parent_url"])

    def test_two_features_with_the_same_title_need_an_id(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(21, "Feature", "171 - Asset", "alpha", 10),
            ado(22, "Feature", "171 - Asset", "beta", 10),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "gamma"),
            described("User Story", "Group assets", "Need groups"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        feature = next(item for item in items if item["type"] == "Feature")
        self.assertEqual(feature["action"], "choose_id")
        self.assertEqual(sorted(candidate["id"] for candidate in feature["candidates"]), [21, 22])
        calls, create_fn = tracker()
        with self.assertRaises(SystemExit) as caught:
            MODULE.push_selected(rows, catalog, approval(items), "msnazar", "Heartstream_agile", create_fn)
        self.assertIn("choose_id", _message(caught.exception))
        self.assertEqual(calls, [])
        outcome = MODULE.push_selected(
            rows,
            catalog,
            approval(items, [{"type": "Feature", "title": "171 - Asset", "existing_id": 22}]),
            "msnazar",
            "Heartstream_agile",
            create_fn,
        )
        reused_features = [entry["id"] for entry in outcome["reused"] if entry["type"] == "Feature"]
        self.assertEqual(reused_features, [22])
        self.assertEqual(calls[0]["ado_type"], "User Story")
        self.assertIn("/workitems/22", calls[0]["parent_url"])

    def test_equal_description_picks_one_of_two_titles(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(21, "Feature", "171 - Asset", "alpha", 8),
            ado(22, "Feature", "171 - Asset", "<div>Gamma</div>", 9),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "Gamma"),
        ]
        feature = next(item for item in MODULE.reconcile_rows(rows, catalog) if item["type"] == "Feature")
        self.assertEqual(feature["action"], "reuse")
        self.assertEqual(feature["existing_id"], 22)
        self.assertIs(feature["description_match"], True)

    def test_child_of_reused_epic_is_reused_when_description_differs(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(21, "Feature", "171 - Asset", "other text", 10),
            ado(22, "Feature", "171 - Asset", "gamma", 9),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "gamma"),
        ]
        feature = next(item for item in MODULE.reconcile_rows(rows, catalog) if item["type"] == "Feature")
        self.assertEqual(feature["action"], "reuse")
        self.assertEqual(feature["existing_id"], 21)
        self.assertIs(feature["description_match"], False)

    def test_skips_story_already_under_reused_feature(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(20, "Feature", "171 - Asset", "topic", 10),
            ado(30, "User Story", "Group assets", "already", 20),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "topic changed"),
            described("User Story", "Group assets", "already"),
            described("User Story", "New need", "new"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        story = next(item for item in items if item["title"] == "Group assets")
        self.assertEqual(story["action"], "skip")
        self.assertEqual(story["existing_id"], 30)
        calls, create_fn = tracker()
        outcome = MODULE.push_selected(rows, catalog, approval(items), "msnazar", "Heartstream_agile", create_fn)
        self.assertEqual([call["title"] for call in calls], ["New need"])
        self.assertEqual(outcome["skipped"][0]["id"], 30)
        self.assertIn(30, [entry["id"] for entry in outcome["reused"]])

    def test_resolved_feature_skips_existing_child_story(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(21, "Feature", "171 - Asset", "alpha", 10),
            ado(22, "Feature", "171 - Asset", "beta", 10),
            ado(40, "User Story", "Group assets", "child", 22),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "gamma"),
            described("User Story", "Group assets", "child"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        self.assertEqual(next(item for item in items if item["type"] == "Feature")["action"], "choose_id")
        story = next(item for item in items if item["type"] == "User Story")
        self.assertEqual(story["action"], "create")
        self.assertIn(40, [entry["id"] for entry in story["also_found_under"]])
        calls, create_fn = tracker()
        outcome = MODULE.push_selected(
            rows,
            catalog,
            approval(items, [{"type": "Feature", "title": "171 - Asset", "existing_id": 22}]),
            "msnazar",
            "Heartstream_agile",
            create_fn,
        )
        self.assertEqual(calls, [])
        self.assertEqual(outcome["skipped"][0]["id"], 40)

    def test_main_refuses_push_without_approval(self) -> None:
        payload = json.dumps([described("User Story", "Group assets", "need")])
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
            handle.write(payload)
            name = handle.name
        with self.assertRaises(SystemExit) as caught:
            MODULE.main(["--json", name])
        self.assertIn("requires --approval", _message(caught.exception))

    def test_stale_approval_does_not_create(self) -> None:
        catalog = [ado(10, "Epic", "WS-08", "same")]
        rows = [described("Workshop", "WS-08", "same"), described("Feature", "999 - New", "New")]
        items = MODULE.reconcile_rows(rows, catalog)
        granted = approval(items)
        granted["preview_sha256"] = "0" * 64
        calls, create_fn = tracker()
        with self.assertRaises(SystemExit) as caught:
            MODULE.push_selected(rows, catalog, granted, "msnazar", "Heartstream_agile", create_fn)
        self.assertIn("preview_sha256", _message(caught.exception))
        self.assertEqual(calls, [])

    def test_non_approval_phrase_does_not_create(self) -> None:
        catalog = [ado(10, "Epic", "WS-08", "same")]
        rows = [described("Workshop", "WS-08", "same")]
        items = MODULE.reconcile_rows(rows, catalog)
        granted = approval(items)
        granted["operator_phrase"] = "looks good"
        calls, create_fn = tracker()
        with self.assertRaises(SystemExit) as caught:
            MODULE.push_selected(rows, catalog, granted, "msnazar", "Heartstream_agile", create_fn)
        self.assertIn("explicit approval", _message(caught.exception))
        self.assertEqual(calls, [])

    def test_id_outside_candidates_does_not_create(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(21, "Feature", "171 - Asset", "alpha", 10),
            ado(22, "Feature", "171 - Asset", "beta", 10),
        ]
        rows = [described("Workshop", "WS-08", "same"), described("Feature", "171 - Asset", "gamma")]
        items = MODULE.reconcile_rows(rows, catalog)
        calls, create_fn = tracker()
        with self.assertRaises(SystemExit) as caught:
            MODULE.push_selected(
                rows,
                catalog,
                approval(items, [{"type": "Feature", "title": "171 - Asset", "existing_id": 99}]),
                "msnazar",
                "Heartstream_agile",
                create_fn,
            )
        self.assertIn("no approved work item id", _message(caught.exception))
        self.assertEqual(calls, [])

    def test_reviewed_skip_is_kept_only_when_the_live_child_matches(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(20, "Feature", "171 - Asset", "topic", 10),
            ado(30, "User Story", "Acquire a fixed asset from a purchase order", "already", 20),
            ado(99, "User Story", "Proposed only", "", None),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "topic"),
            described("User Story", "Acquire fixed assets from purchase orders", "Acquire them"),
            described("User Story", "Use one process", "One process"),
        ]
        reviewed = [
            {
                "type": "User Story",
                "title": "Acquire fixed assets from purchase orders",
                "action": "skip",
                "existing_id": 30,
                "existing_title": "Acquire a fixed asset from a purchase order",
            },
            {
                "type": "User Story",
                "title": "Use one process",
                "action": "create",
                "existing_id": 99,
            },
        ]
        calls, create_fn = tracker()
        outcome = MODULE.push_selected(
            rows,
            catalog,
            approval(MODULE.reconcile_rows(rows, catalog)),
            "msnazar",
            "Heartstream_agile",
            create_fn,
            reviewed=reviewed,
        )
        self.assertEqual([call["title"] for call in calls], ["Use one process"])
        self.assertEqual(outcome["skipped"][0]["id"], 30)
        self.assertEqual(outcome["skipped"][0]["title"], "Acquire fixed assets from purchase orders")

    def test_issue_is_created_under_reused_epic(self) -> None:
        catalog = [ado(10, "Epic", "WS-08", "same")]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Issue", "Open question", "Need a decision"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        self.assertEqual(items[1]["action"], "create")
        calls, create_fn = tracker()
        MODULE.push_selected(rows, catalog, approval(items), "msnazar", "Heartstream_agile", create_fn)
        self.assertEqual(calls[0]["ado_type"], "Issue")
        self.assertIn("/workitems/10", calls[0]["parent_url"])

    def test_description_difference_under_feature_is_review(self) -> None:
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(20, "Feature", "171 - Asset", "topic", 10),
            ado(30, "User Story", "Group assets", "<div>Old wording</div>", 20),
            ado(32, "User Story", "Blank story", "", 20),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "topic"),
            described("User Story", "Group assets", "New wording"),
            described("User Story", "Blank story", "Now filled"),
            described("User Story", "Brand new", "fresh"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        changed = next(item for item in items if item["title"] == "Group assets")
        blank = next(item for item in items if item["title"] == "Blank story")
        self.assertEqual(changed["action"], "review")
        self.assertEqual(changed["existing_id"], 30)
        self.assertIs(changed["description_match"], False)
        self.assertEqual(changed["existing_description"], "old wording")
        self.assertEqual(blank["action"], "review")
        self.assertEqual(blank["existing_id"], 32)
        calls, create_fn = tracker()
        outcome = MODULE.push_selected(rows, catalog, approval(items), "msnazar", "Heartstream_agile", create_fn)
        self.assertEqual([call["title"] for call in calls], ["Brand new"])
        self.assertEqual(sorted(entry["id"] for entry in outcome["review"]), [30, 32])
        self.assertEqual(outcome["skipped"], [])


class PushScopeTest(unittest.TestCase):
    def _register(self) -> Path:
        handle = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
        handle.write('{"schema_version":"1.0","command":"/generate-user-stories-from-transcript","run_date":"2026-11-02","register_path":"x","items":[]}\n')
        handle.close()
        return Path(handle.name)

    def test_push_new_review_cancel_and_stale_hash(self) -> None:
        scope = _scope()
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(20, "Feature", "171 - Asset", "topic", 10),
            ado(30, "User Story", "Group assets", "already", 20),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "topic changed"),
            described("User Story", "Group assets", "already"),
            described("User Story", "New need", "new"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        digest = MODULE.preview_hash(items)
        register = self._register()
        opened = scope.ensure_open(
            register,
            question=scope.question_for(items),
            preview_sha256=digest,
            features=MODULE.compact_features(items),
        )
        self.assertEqual(opened["id"], "DQ-US-PUSH-SCOPE-001")
        self.assertEqual(opened["condition"], "human_ado_push_scope")
        self.assertIn("Skip: 1", opened["question"])
        self.assertIn("New: 1", opened["question"])
        self.assertIn("Review: 0", opened["question"])
        self.assertIn("Push new", opened["question"])
        self.assertEqual(scope.push_decision(register, digest), "pending")
        reviewed = scope.record(register, "Review")
        self.assertEqual(reviewed["status"], "open")
        self.assertEqual(reviewed["answer"], "Review")
        self.assertEqual(scope.push_decision(register, digest), "review")
        self.assertEqual(scope.push_decision(register, "0" * 64), "hash_mismatch")
        cancelled = scope.record(register, "Cancel")
        self.assertEqual(cancelled["status"], "answered")
        self.assertEqual(cancelled["answer"], "Cancel")
        self.assertEqual(scope.push_decision(register, digest), "cancel")
        scope.record(register, "Push new")
        self.assertEqual(scope.push_decision(register, digest), "push_new")

    def test_choose_id_records_one_candidate(self) -> None:
        scope = _scope()
        catalog = [
            ado(10, "Epic", "WS-08", "same"),
            ado(21, "Feature", "171 - Asset", "alpha", 10),
            ado(22, "Feature", "171 - Asset", "beta", 10),
        ]
        rows = [
            described("Workshop", "WS-08", "same"),
            described("Feature", "171 - Asset", "gamma"),
        ]
        items = MODULE.reconcile_rows(rows, catalog)
        register = self._register()
        scope.ensure_open(
            register,
            question=scope.question_for(items),
            preview_sha256=MODULE.preview_hash(items),
            features=MODULE.compact_features(items),
        )
        with self.assertRaises(SystemExit) as caught:
            scope.record(register, "99")
        self.assertIn("no approved work item id", _message(caught.exception))
        with self.assertRaises(SystemExit) as caught:
            scope.record(register, "Push new")
        self.assertIn("choose_id", _message(caught.exception))
        recorded = scope.record(register, "22")
        self.assertEqual(recorded["status"], "open")
        self.assertEqual(recorded["resolutions"][0]["existing_id"], 22)


def _scope() -> object:
    spec = importlib.util.spec_from_file_location(
        "ado_story_push_scope",
        ROOT / "scripts" / "ado_story_push_scope.py",
    )
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    unittest.main()
