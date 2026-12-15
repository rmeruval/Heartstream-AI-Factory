#!/usr/bin/env python3
"""Tests for the test-suite clone pull and push. They use local git repos."""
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


def _commit_file(repo: Path, relative: str, text: str) -> None:
    path = repo / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    env = {
        **dict(**{k: v for k, v in __import__("os").environ.items()}),
        "GIT_AUTHOR_NAME": "Santhosh Madhavan",
        "GIT_AUTHOR_EMAIL": "314653@ust.com",
        "GIT_COMMITTER_NAME": "Santhosh Madhavan",
        "GIT_COMMITTER_EMAIL": "314653@ust.com",
    }
    subprocess.run(["git", "add", "--", relative], cwd=repo, check=True, env=env)
    subprocess.run(["git", "commit", "-m", "seed"], cwd=repo, check=True, env=env)


class PublishSprintContentTest(unittest.TestCase):
    def _config(self, root: Path, clone: Path, bare: Path) -> Path:
        config = root / ".cursor" / "config.yaml"
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text(
            "\n".join(
                [
                    "content_repo:",
                    f"  remote: {bare.as_posix()}",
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
        return config

    def _bare(self, tmp: Path) -> Path:
        bare = tmp / "bare.git"
        _git(tmp, "init", "--bare", "-b", "main", bare.as_posix())
        return bare

    def test_pull_fast_forwards_and_does_not_push(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            clone = tmp / "content"
            other = tmp / "other"
            root.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, clone, bare)
            other.mkdir()
            _git(other, "clone", bare.as_posix(), other.as_posix())
            _commit_file(other, "Sprints/Sprint_1/kept.md", "kept\n")
            _git(other, "push", "-u", "origin", "HEAD:main")
            out = root / "pull.json"
            code = publisher.main(["pull", "--factory-root", str(root), "--config", str(config), "--out", str(out)])
            self.assertEqual(code, 0, out.read_text(encoding="utf-8") if out.is_file() else "")
            self.assertEqual((clone / "Sprints" / "Sprint_1" / "kept.md").read_text(encoding="utf-8"), "kept\n")
            result = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(result["status"], "pulled")
            remote = subprocess.run(
                ["git", "rev-parse", "main"],
                cwd=bare,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result["commit"], remote.stdout.strip())
            self.assertFalse((root / "Sprints").exists())

    def test_pull_stops_when_the_clone_is_dirty(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            clone = tmp / "content"
            root.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, clone, bare)
            publisher.main(["pull", "--factory-root", str(root), "--config", str(config)])
            note = clone / "Sprints" / "local.md"
            note.parent.mkdir(parents=True, exist_ok=True)
            note.write_text("local only\n", encoding="utf-8")
            code = publisher.main(["pull", "--factory-root", str(root), "--config", str(config)])
            self.assertEqual(code, 2)
            self.assertEqual(note.read_text(encoding="utf-8"), "local only\n")

    def test_push_is_separate_from_pull(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            clone = tmp / "content"
            root.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, clone, bare)
            self.assertEqual(
                publisher.main(["pull", "--factory-root", str(root), "--config", str(config)]),
                0,
            )
            created = clone / "Sprints" / "Sprint_1" / "Lead_Scoring" / "case.md"
            created.parent.mkdir(parents=True)
            created.write_text("new case\n", encoding="utf-8")
            before = subprocess.run(
                ["git", "rev-parse", "--verify", "main"],
                cwd=bare,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(before.returncode, 0)
            code = publisher.main(
                ["push", "--command", "generate-test-cases-from-user-stories", "--factory-root", str(root), "--config", str(config)]
            )
            self.assertEqual(code, 0)
            listed = subprocess.run(
                ["git", "ls-tree", "-r", "--name-only", "main"],
                cwd=bare,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Sprints/Sprint_1/Lead_Scoring/case.md", listed.stdout.replace("\\", "/"))
            self.assertFalse((root / "Sprints").exists())

    def test_clone_inside_the_factory_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            root.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, root / "nested", bare)
            config.write_text(
                config.read_text(encoding="utf-8").replace((root / "nested").as_posix(), "nested"),
                encoding="utf-8",
            )
            code = publisher.main(["pull", "--factory-root", str(root), "--config", str(config)])
            self.assertEqual(code, 2)

    def test_second_lock_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            clone = Path(raw) / "content"
            clone.mkdir()
            lock = publisher.PublishLock(clone.parent / f".{clone.name}.publish.lock")
            with lock:
                with self.assertRaises(publisher.PublishError):
                    with publisher.PublishLock(lock.path):
                        pass


if __name__ == "__main__":
    unittest.main()
