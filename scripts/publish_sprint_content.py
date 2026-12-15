#!/usr/bin/env python3
"""Pull and push the test-suite clone.

Sprints and Business_Sub_Process are written in the local clone, not in the
factory. pull fast-forwards that clone. push commits those folders and pushes
main. The command asks the operator before it runs push. This script does not
read ADO_Token and it does not change the factory git config.

  python scripts/publish_sprint_content.py pull
  python scripts/publish_sprint_content.py push --command generate-test-cases-from-user-stories
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from tool_paths import asset  # noqa: E402

GIT = ["git", "-c", "core.autocrlf=false", "-c", "core.safecrlf=false"]
ATTRIBUTES = "* -text\n*.png binary\n*.xlsx binary\n*.xlsm binary\n*.docx binary\n"


class PublishError(Exception):
    """The content repo was not updated. Factory files stay as they are."""


def redact(text: str) -> str:
    cleaned = text.replace("\r", " ")
    out = []
    for token in cleaned.split():
        if "@" in token and "://" in token:
            scheme, _, rest = token.partition("://")
            if "@" in rest:
                rest = rest.split("@", 1)[1]
            out.append(f"{scheme}://{rest}")
        else:
            out.append(token)
    return " ".join(out).strip()


def load_settings(factory: Path, config_path: Path | None) -> dict:
    path = config_path or asset("config.yaml", factory)
    if not path.is_file():
        raise PublishError(f"missing config: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    block = data.get("content_repo")
    if not isinstance(block, dict):
        raise PublishError("content_repo is missing from config")
    remote = str(block.get("remote") or "").strip()
    branch = str(block.get("branch") or "").strip()
    clone_raw = str(block.get("local_clone") or "").strip()
    author_name = str(block.get("author_name") or "").strip()
    author_email = str(block.get("author_email") or "").strip()
    paths = block.get("paths")
    if not remote or not branch or not clone_raw or not author_name or not author_email:
        raise PublishError("content_repo needs remote, branch, local_clone, author_name, and author_email")
    if not isinstance(paths, list) or not paths:
        raise PublishError("content_repo.paths must name the folders to publish")
    roots = []
    for item in paths:
        name = str(item).strip().replace("\\", "/")
        if not name or "/" in name or name in {".", ".."}:
            raise PublishError(f"content_repo path must be one folder name: {item}")
        roots.append(name)
    clone = Path(clone_raw)
    if not clone.is_absolute():
        clone = factory / clone
    clone = clone.resolve()
    factory_resolved = factory.resolve()
    if clone == factory_resolved or factory_resolved in clone.parents:
        raise PublishError("content_repo.local_clone must sit outside the factory")
    return {
        "remote": remote,
        "branch": branch,
        "clone": clone,
        "author_name": author_name,
        "author_email": author_email,
        "roots": roots,
    }


def author_env(name: str, email: str) -> dict[str, str]:
    env = os.environ.copy()
    env["GIT_AUTHOR_NAME"] = name
    env["GIT_AUTHOR_EMAIL"] = email
    env["GIT_COMMITTER_NAME"] = name
    env["GIT_COMMITTER_EMAIL"] = email
    return env


def git(cwd: Path, *args: str, env: dict[str, str] | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(
        [*GIT, *args],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
    )
    if check and proc.returncode != 0:
        detail = redact(proc.stderr or proc.stdout or "git failed")
        raise PublishError(detail or "git failed")
    return proc


CLONE_IGNORE = "~$*\n__pycache__/\n*.pyc\n"


def write_clone_ignore(clone: Path) -> None:
    path = clone / ".gitignore"
    if path.is_file() and path.read_text(encoding="utf-8") == CLONE_IGNORE:
        return
    path.write_text(CLONE_IGNORE, encoding="utf-8", newline="\n")


def write_attributes(clone: Path) -> None:
    path = clone / ".gitattributes"
    if path.is_file() and path.read_text(encoding="utf-8") == ATTRIBUTES:
        return
    path.write_text(ATTRIBUTES, encoding="utf-8", newline="\n")


def _pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


class PublishLock:
    def __init__(self, path: Path) -> None:
        self.path = path

    def __enter__(self) -> "PublishLock":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._create()
        return self

    def _create(self) -> None:
        try:
            fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            owner = self.path.read_text(encoding="utf-8").strip()
            pid = int(owner) if owner.isdigit() else 0
            if _pid_alive(pid):
                raise PublishError("a content repo publish is already running") from None
            self.path.unlink()
            fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(str(os.getpid()))

    def __exit__(self, *_) -> None:
        self.path.unlink(missing_ok=True)


def ensure_clone(clone: Path, remote: str, branch: str) -> None:
    if not (clone / ".git").is_dir():
        if clone.exists() and any(clone.iterdir()):
            raise PublishError(f"{clone} exists and is not a git checkout")
        clone.parent.mkdir(parents=True, exist_ok=True)
        proc = subprocess.run(
            [*GIT, "clone", remote, os.fspath(clone)],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0 or not (clone / ".git").is_dir():
            if clone.exists():
                shutil.rmtree(clone, ignore_errors=True)
            clone.mkdir(parents=True, exist_ok=True)
            git(clone, "init", "-b", branch)
            git(clone, "remote", "add", "origin", remote)
            return
    else:
        git(clone, "remote", "set-url", "origin", remote)
    fetch = git(clone, "fetch", "origin", check=False)
    if fetch.returncode != 0:
        detail = redact(fetch.stderr or fetch.stdout or "git fetch failed")
        if "did not match any file" not in detail.lower() and "couldn't find remote ref" not in detail.lower():
            raise PublishError(detail or "git fetch failed")
    remote_ref = git(clone, "rev-parse", "--verify", f"refs/remotes/origin/{branch}", check=False)
    local_ref = git(clone, "rev-parse", "--verify", f"refs/heads/{branch}", check=False)
    if remote_ref.returncode == 0:
        if local_ref.returncode != 0:
            git(clone, "checkout", "-B", branch, f"origin/{branch}")
        else:
            git(clone, "checkout", branch)
            git(clone, "pull", "--ff-only", "origin", branch)
    elif local_ref.returncode != 0:
        git(clone, "symbolic-ref", "HEAD", f"refs/heads/{branch}")


def commit_changes(clone: Path, roots: list[str], message: str, env: dict[str, str]) -> str | None:
    for name in [*roots, ".gitattributes", ".gitignore"]:
        tracked = git(clone, "ls-files", "--", name, check=False)
        if (clone / name).exists() or tracked.stdout.strip():
            git(clone, "add", "-A", "--", name)
    staged = git(clone, "diff", "--cached", "--quiet", check=False)
    if staged.returncode == 0:
        return None
    git(clone, "commit", "-m", message, env=env)
    return git(clone, "rev-parse", "HEAD").stdout.strip()


def remote_sha(clone: Path, branch: str) -> str | None:
    proc = git(clone, "rev-parse", "--verify", f"refs/remotes/origin/{branch}", check=False)
    if proc.returncode != 0:
        return None
    return proc.stdout.strip()


def write_result(path: Path | None, payload: dict) -> None:
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def is_dirty(clone: Path) -> bool:
    if not (clone / ".git").is_dir():
        return False
    proc = git(clone, "status", "--porcelain", check=False)
    if proc.returncode != 0:
        raise PublishError(redact(proc.stderr or proc.stdout or "git status failed"))
    return bool(proc.stdout.strip())


def _payload(settings: dict, command: str) -> dict:
    return {
        "status": "failed",
        "remote": settings["remote"],
        "branch": settings["branch"],
        "commit": None,
        "command": command,
        "error": "",
    }


def pull(factory: Path, config_path: Path | None, out: Path | None) -> int:
    """Fast-forward the test-suite clone. Do not commit and do not push."""
    settings = load_settings(factory, config_path)
    clone: Path = settings["clone"]
    branch = settings["branch"]
    payload = _payload(settings, "pull")
    try:
        if is_dirty(clone):
            raise PublishError("the test-suite clone has uncommitted changes")
        with PublishLock(clone.parent / f".{clone.name}.publish.lock"):
            ensure_clone(clone, settings["remote"], branch)
            if is_dirty(clone):
                raise PublishError("the test-suite clone has uncommitted changes")
            head = git(clone, "rev-parse", "HEAD", check=False)
            payload["commit"] = head.stdout.strip() if head.returncode == 0 else None
            payload["status"] = "pulled"
    except PublishError as exc:
        payload["error"] = str(exc)
        write_result(out, payload)
        print(f"content repo failed - {branch}: {exc}", file=sys.stderr)
        return 2
    write_result(out, payload)
    shown = payload["commit"] or "-"
    print(f"content repo pulled {shown} {branch}")
    return 0


def push(factory: Path, command: str, config_path: Path | None, out: Path | None) -> int:
    """Commit the clone's sprint and process folders, then push. Do not pull."""
    settings = load_settings(factory, config_path)
    clone: Path = settings["clone"]
    branch = settings["branch"]
    payload = _payload(settings, command)
    try:
        if not (clone / ".git").is_dir():
            raise PublishError("the test-suite clone is missing; run pull first")
        with PublishLock(clone.parent / f".{clone.name}.publish.lock"):
            git(clone, "remote", "set-url", "origin", settings["remote"])
            local_ref = git(clone, "rev-parse", "--verify", f"refs/heads/{branch}", check=False)
            if local_ref.returncode == 0:
                git(clone, "checkout", branch)
            else:
                current = git(clone, "symbolic-ref", "--short", "HEAD", check=False)
                if current.returncode != 0 or current.stdout.strip() != branch:
                    raise PublishError(f"the test-suite clone has no {branch} branch; run pull first")
            write_attributes(clone)
            write_clone_ignore(clone)
            env = author_env(settings["author_name"], settings["author_email"])
            message = f"Publish Sprints and Business_Sub_Process after {command}."
            sha = commit_changes(clone, settings["roots"], message, env)
            head = git(clone, "rev-parse", "HEAD", check=False)
            head_sha = head.stdout.strip() if head.returncode == 0 else None
            payload["commit"] = sha or head_sha
            if head_sha and head_sha != remote_sha(clone, branch):
                git(clone, "push", "-u", "origin", f"HEAD:{branch}", env=env)
                payload["status"] = "pushed"
                payload["commit"] = head_sha
            else:
                payload["status"] = "unchanged"
    except PublishError as exc:
        payload["error"] = str(exc)
        write_result(out, payload)
        print(f"content repo failed - {branch}: {exc}", file=sys.stderr)
        return 2
    write_result(out, payload)
    shown = payload["commit"] or "-"
    print(f"content repo {payload['status']} {shown} {branch}")
    return 0


def _add_common(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--factory-root", type=Path, default=ROOT)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--out", type=Path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pull or push the test-suite clone.")
    sub = parser.add_subparsers(dest="action", required=True)
    pull_parser = sub.add_parser("pull")
    _add_common(pull_parser)
    push_parser = sub.add_parser("push")
    push_parser.add_argument("--command", required=True)
    _add_common(push_parser)
    args = parser.parse_args(argv)
    factory = args.factory_root.resolve()
    try:
        if args.action == "pull":
            return pull(factory, args.config, args.out)
        command = " ".join(args.command.split())
        if not command:
            print("content repo failed: command name is empty", file=sys.stderr)
            return 2
        return push(factory, command, args.config, args.out)
    except PublishError as exc:
        print(f"content repo failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
