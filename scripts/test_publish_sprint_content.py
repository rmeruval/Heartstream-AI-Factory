#!/usr/bin/env python3
"""Tests for the content-repo publisher. They use local git repos and do not push."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import publish_sprint_content as publisher  # noqa: E402


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "core.autocrlf=false", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )


class PublishSprintContentTest(unittest.TestCase):
    def _bare(self, root: Path, clone: Path) -> Path:
        bare = root.parent / "bare.git"
        _git(root.parent, "init", "--bare", "-b", "main", bare.as_posix())
        self._factory(root, clone)
        config = root / ".cursor" / "config.yaml"
        config.write_text(
            config.read_text(encoding="utf-8").replace("https://example.invalid/content.git", bare.as_posix()),
            encoding="utf-8",
        )
        return config

    def _factory(self, root: Path, clone: Path) -> None:
        config = root / ".cursor" / "config.yaml"
        config.parent.mkdir(parents=True)
        config.write_text(
            "\n".join(
                [
                    "content_repo:",
                    "  remote: https://example.invalid/content.git",
                    "  branch: main",
                    f"  local_clone: {clone.as_posix()}",
                    "  author_name: Santhosh Madhavan",
                    "  author_email: 314653@ust.com",
                    "  paths:",
                    "    - Sprints",
                    "    - Business_Sub_Process",
                    "",
                ]
            ),
            encoding="utf-8",
        )
        feature = root / "Sprints" / "Sprint_1" / "data (19)"
        feature.mkdir(parents=True)
        (feature / "note.md").write_text("case\n", encoding="utf-8")
        (feature / "~$lock.xlsx").write_bytes(b"lock")
        cache = feature / "__pycache__"
        cache.mkdir()
        (cache / "x.pyc").write_bytes(b"pyc")
        (feature / "shot.png").write_bytes(b"\x89PNG")
        process = root / "Business_Sub_Process" / "data (19)"
        process.mkdir(parents=True)
        (process / "prerequisite-test-data.md").write_text("shared\n", encoding="utf-8")

    def test_mirror_skips_lock_files_and_commits_once(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "factory"
            clone = Path(tmp) / "content"
            root.mkdir()
            config = self._bare(root, clone)
            out = root / "result.json"
            code = publisher.main(
                ["--command", "create-test-data", "--factory-root", str(root), "--config", str(config), "--out", str(out)]
            )
            self.assertEqual(code, 0, out.read_text(encoding="utf-8") if out.is_file() else "")
            self.assertTrue((clone / "Sprints" / "Sprint_1" / "data (19)" / "note.md").is_file())
            self.assertTrue((clone / "Sprints" / "Sprint_1" / "data (19)" / "shot.png").is_file())
            self.assertFalse((clone / "Sprints" / "Sprint_1" / "data (19)" / "~$lock.xlsx").exists())
            self.assertFalse((clone / "Sprints" / "Sprint_1" / "data (19)" / "__pycache__").exists())
            self.assertTrue((clone / "Business_Sub_Process" / "data (19)" / "prerequisite-test-data.md").is_file())
            self.assertIn("* -text", (clone / ".gitattributes").read_text(encoding="utf-8"))
            result = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(result["status"], "pushed")
            self.assertEqual(result["branch"], "main")
            note = root / "Sprints" / "Sprint_1" / "data (19)" / "note.md"
            note.write_text("case\n", encoding="utf-8")
            code = publisher.main(
                ["--command", "create-test-data", "--factory-root", str(root), "--config", str(config), "--skip-push"]
            )
            self.assertEqual(code, 0)
            log = subprocess.run(
                ["git", "rev-list", "--count", "HEAD"],
                cwd=clone,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertEqual(log.stdout.strip(), "1")

    def test_removed_file_is_removed_in_the_clone(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "factory"
            clone = Path(tmp) / "content"
            root.mkdir()
            config = self._bare(root, clone)
            publisher.main(
                ["--command", "process-flow-cases", "--factory-root", str(root), "--config", str(config), "--skip-push"]
            )
            note = root / "Sprints" / "Sprint_1" / "data (19)" / "note.md"
            note.unlink()
            code = publisher.main(
                ["--command", "process-flow-cases", "--factory-root", str(root), "--config", str(config), "--skip-push"]
            )
            self.assertEqual(code, 0)
            self.assertFalse((clone / "Sprints" / "Sprint_1" / "data (19)" / "note.md").exists())
            self.assertTrue((root / "Sprints" / "Sprint_1" / "data (19)" / "shot.png").is_file())

    def test_clone_inside_the_factory_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "factory"
            root.mkdir()
            self._factory(root, root / "nested")
            config = root / ".cursor" / "config.yaml"
            config.write_text(
                config.read_text(encoding="utf-8").replace((root / "nested").as_posix(), "nested"),
                encoding="utf-8",
            )
            code = publisher.main(
                ["--command", "create-test-data", "--factory-root", str(root), "--config", str(config), "--skip-push"]
            )
            self.assertEqual(code, 2)
            self.assertTrue((root / "Sprints" / "Sprint_1" / "data (19)" / "note.md").is_file())

    def test_second_lock_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "content"
            clone.mkdir()
            lock = publisher.PublishLock(clone.parent / f".{clone.name}.publish.lock")
            with lock:
                with self.assertRaises(publisher.PublishError):
                    with publisher.PublishLock(lock.path):
                        pass


if __name__ == "__main__":
    unittest.main()
