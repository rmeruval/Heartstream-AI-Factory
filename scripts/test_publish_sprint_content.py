#!/usr/bin/env python3
"""Tests for the test-suite clone pull and push. They use local git repos."""
from __future__ import annotations

import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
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
        "GIT_AUTHOR_NAME": "Seed Author",
        "GIT_AUTHOR_EMAIL": "seed@example.com",
        "GIT_COMMITTER_NAME": "Seed Author",
        "GIT_COMMITTER_EMAIL": "seed@example.com",
    }
    subprocess.run(["git", "add", "--", relative], cwd=repo, check=True, env=env)
    subprocess.run(["git", "commit", "-m", "seed"], cwd=repo, check=True, env=env)


class PublishSprintContentTest(unittest.TestCase):
    def setUp(self) -> None:
        self._gitconfig = tempfile.NamedTemporaryFile(
            "w", delete=False, encoding="utf-8", suffix=".gitconfig"
        )
        self._gitconfig.write("[user]\n\tname = Ada Operator\n\temail = ada@example.com\n")
        self._gitconfig.close()
        self._saved_env = {
            key: os.environ.get(key)
            for key in (
                "GIT_CONFIG_GLOBAL",
                "GIT_CONFIG_NOSYSTEM",
                "GIT_AUTHOR_NAME",
                "GIT_AUTHOR_EMAIL",
                "GIT_COMMITTER_NAME",
                "GIT_COMMITTER_EMAIL",
            )
        }
        os.environ["GIT_CONFIG_GLOBAL"] = self._gitconfig.name
        os.environ["GIT_CONFIG_NOSYSTEM"] = "1"
        for key in ("GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_COMMITTER_NAME", "GIT_COMMITTER_EMAIL"):
            os.environ.pop(key, None)

    def tearDown(self) -> None:
        for key, value in self._saved_env.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        Path(self._gitconfig.name).unlink(missing_ok=True)

    def _config(self, root: Path, clone: Path, bare: Path) -> Path:
        config = root / ".cursor" / "config.yaml"
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text(
            "\n".join(
                [
                    "content_repo:",
                    f"  remote: {bare.as_posix()}",
                    f"  local_clone: {clone.as_posix()}",
                    "  author_name: Stored Person",
                    "  author_email: stored@example.com",
                    "  branches:",
                    "    CRM: crm",
                    "    FNO: fno",
                    "    DualWrite: dualwrite",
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
            _git(other, "push", "-u", "origin", "HEAD:crm")
            _git(bare, "symbolic-ref", "HEAD", "refs/heads/crm")
            out = root / "pull.json"
            code = publisher.main(
                ["pull", "--application", "CRM", "--factory-root", str(root), "--config", str(config), "--out", str(out)]
            )
            self.assertEqual(code, 0, out.read_text(encoding="utf-8") if out.is_file() else "")
            self.assertEqual((clone / "Sprints" / "Sprint_1" / "kept.md").read_text(encoding="utf-8"), "kept\n")
            result = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(result["status"], "pulled")
            remote = subprocess.run(
                ["git", "rev-parse", "crm"],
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
            publisher.main(["pull", "--application", "CRM", "--factory-root", str(root), "--config", str(config)])
            note = clone / "Sprints" / "local.md"
            note.parent.mkdir(parents=True, exist_ok=True)
            note.write_text("local only\n", encoding="utf-8")
            code = publisher.main(["pull", "--application", "CRM", "--factory-root", str(root), "--config", str(config)])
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
                publisher.main(["pull", "--application", "CRM", "--factory-root", str(root), "--config", str(config)]),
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
                [
                    "push",
                    "--application",
                    "CRM",
                    "--command",
                    "generate-test-cases-from-user-stories",
                    "--factory-root",
                    str(root),
                    "--config",
                    str(config),
                ]
            )
            self.assertEqual(code, 0)
            listed = subprocess.run(
                ["git", "ls-tree", "-r", "--name-only", "crm"],
                cwd=bare,
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Sprints/Sprint_1/Lead_Scoring/case.md", listed.stdout.replace("\\", "/"))
            still_main = subprocess.run(
                ["git", "rev-parse", "--verify", "main"],
                cwd=bare,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(still_main.returncode, 0)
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
            code = publisher.main(["pull", "--application", "CRM", "--factory-root", str(root), "--config", str(config)])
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

    def test_missing_author_exits_without_pull(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            clone = tmp / "content"
            root.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, clone, bare)
            Path(self._gitconfig.name).write_text("", encoding="utf-8")
            errors = io.StringIO()
            with redirect_stderr(errors):
                code = publisher.main(
                    ["pull", "--application", "CRM", "--factory-root", str(root), "--config", str(config)]
                )
            self.assertEqual(code, 2)
            self.assertIn(publisher.AUTHOR_QUESTION, errors.getvalue())
            self.assertFalse((clone / ".git").exists())

    def test_main_push_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            clone = tmp / "content"
            root.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, clone, bare)
            errors = io.StringIO()
            with redirect_stderr(errors):
                code = publisher.main(
                    [
                        "push",
                        "--application",
                        "main",
                        "--command",
                        "generate-test-cases-from-user-stories",
                        "--factory-root",
                        str(root),
                        "--config",
                        str(config),
                    ]
                )
            self.assertEqual(code, 2)
            self.assertIn("main is not a test-suite push branch", errors.getvalue())
            remote_main = subprocess.run(
                ["git", "rev-parse", "--verify", "main"],
                cwd=bare,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(remote_main.returncode, 0)

    def test_crm_push_leaves_main_unchanged(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            clone = tmp / "content"
            seed = tmp / "seed"
            root.mkdir()
            seed.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, clone, bare)
            _git(seed, "init", "-b", "main")
            _git(seed, "remote", "add", "origin", bare.as_posix())
            _commit_file(seed, "Sprints/Sprint_1/old.md", "old\n")
            _git(seed, "push", "-u", "origin", "HEAD:main")
            main_sha = subprocess.run(
                ["git", "rev-parse", "main"],
                cwd=bare,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            self.assertEqual(
                publisher.main(["pull", "--application", "CRM", "--factory-root", str(root), "--config", str(config)]),
                0,
            )
            created = clone / "Sprints" / "Sprint_1" / "Lead_Scoring" / "case.md"
            created.parent.mkdir(parents=True, exist_ok=True)
            created.write_text("crm case\n", encoding="utf-8")
            code = publisher.main(
                [
                    "push",
                    "--application",
                    "CRM",
                    "--command",
                    "generate-test-cases-from-user-stories",
                    "--factory-root",
                    str(root),
                    "--config",
                    str(config),
                ]
            )
            self.assertEqual(code, 0)
            after_main = subprocess.run(
                ["git", "rev-parse", "main"],
                cwd=bare,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            self.assertEqual(after_main, main_sha)
            crm_files = subprocess.run(
                ["git", "ls-tree", "-r", "--name-only", "crm"],
                cwd=bare,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.replace("\\", "/")
            main_files = subprocess.run(
                ["git", "ls-tree", "-r", "--name-only", "main"],
                cwd=bare,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.replace("\\", "/")
            self.assertIn("Sprints/Sprint_1/Lead_Scoring/case.md", crm_files)
            self.assertNotIn("Sprints/Sprint_1/Lead_Scoring/case.md", main_files)
            author = subprocess.run(
                ["git", "log", "-1", "--format=%an%n%ae"],
                cwd=clone,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.splitlines()
            self.assertEqual(author, ["Ada Operator", "ada@example.com"])
            stored = config.read_text(encoding="utf-8")
            self.assertIn("Stored Person", stored)
            self.assertIn("stored@example.com", stored)

    def test_dualwrite_maps_to_dualwrite_branch(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            root = tmp / "factory"
            clone = tmp / "content"
            root.mkdir()
            bare = self._bare(tmp)
            config = self._config(root, clone, bare)
            settings = publisher.load_settings(root, config)
            self.assertEqual(publisher.branch_for(settings, "DualWrite"), "dualwrite")
            self.assertEqual(publisher.branch_for(settings, "dualwrite"), "dualwrite")
            self.assertEqual(publisher.branch_for(settings, "CRM"), "crm")
            self.assertEqual(publisher.branch_for(settings, "FNO"), "fno")


if __name__ == "__main__":
    unittest.main()
