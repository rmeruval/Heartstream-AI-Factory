#!/usr/bin/env python3
"""Keep the Claude Code assets (.claude) and the Cursor assets (.cursor) identical in content.

The two trees carry the same rules, commands, agents, skills, and templates. They may differ
only in the tool wrapper:

- YAML frontmatter, and the `.mdc` extension on Cursor rules
- the "Claude execution mode" section and the "Do not invoke this file via the Agent tool" banner
- tool path prefixes (`.claude/` and `.cursor/`), `agents/` versus `subagents/`, `CLAUDE.md` versus `.cursorrules`
- a block fenced by `<!-- claude-only -->...<!-- /claude-only -->` or `<!-- cursor-only -->...<!-- /cursor-only -->`

Everything else must match. A model's performance may differ between tools. The assets do not.

Usage:
    python scripts/tool_asset_parity.py check [--explain]   # exit 1 on any drift
    python scripts/tool_asset_parity.py sync-oob            # copy the CRM OOB skill folder, newest file wins
    python scripts/tool_asset_parity.py sync-fno-oob        # copy the F&O OOB skill folder, newest file wins
    python scripts/tool_asset_parity.py sync-dualwrite-oob  # copy the Dual-write OOB skill folder, newest file wins
    python scripts/tool_asset_parity.py sync-scm-oob       # copy the SCM OOB skill folder, newest file wins
"""
from __future__ import annotations

import argparse
import difflib
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAUDE, CURSOR = ROOT / ".claude", ROOT / ".cursor"
OOB_SKILL = "skills/d365-crm-oob-recipes"
FNO_OOB_SKILL = "skills/d365-fno-oob-recipes"
DUALWRITE_OOB_SKILL = "skills/d365-dualwrite-oob-recipes"
SCM_OOB_SKILL = "skills/d365-scm-oob-recipes"
# `README.md` is each tree's own index of its own layout, so it is not compared.
TOP_LEVEL = ("AGENTS.md", "EXECUTION-OPTIONS.md", "PIPELINE.md", "config.yaml", "scope.yaml", "mcp.json.example")
SKIP_NAMES = {".gitkeep"}
# Each tool's always-on entry point has no twin inside the other tool's folder: Claude Code reads the
# root `CLAUDE.md`, Cursor reads `.cursorrules` and this rule. Their gates are kept in step by hand.
ENTRY_POINTS = {"cursor-factory-governance.mdc"}


def _primaries() -> set[str]:
    """Primary agents live in .cursor/agents. Specialists live in .cursor/subagents."""
    return {p.stem for p in (CURSOR / "agents").glob("*.md") if p.stem != "README"}


@dataclass
class Pair:
    kind: str
    claude: Path
    cursor: Path
    # Cursor splits its agent index in two (`agents/` and `subagents/`). Claude keeps one flat folder
    # and one README, so that README is compared with both Cursor READMEs joined in this order.
    cursor_extra: tuple[Path, ...] = ()


def pairs() -> list[Pair]:
    out: dict[tuple[str, str], Pair] = {}
    primaries = _primaries()

    def add(kind: str, c: Path, u: Path) -> None:
        out[(kind, str(c.relative_to(ROOT)).lower() if c else str(u))] = Pair(kind, c, u)

    for kind, cdir, udir, uext in (("rule", "rules", "rules", ".mdc"), ("command", "commands", "commands", ".md"), ("template", "templates", "templates", None)):
        for f in (CLAUDE / cdir).glob("*"):
            if f.is_file() and f.name not in SKIP_NAMES:
                add(kind, f, CURSOR / udir / (f.stem + uext if uext else f.name))
        for f in (CURSOR / udir).glob("*"):
            if f.is_file() and f.name not in SKIP_NAMES | ENTRY_POINTS:
                add(kind, CLAUDE / cdir / (f.stem + ".md" if uext == ".mdc" else f.name), f)
    for f in (CLAUDE / "agents").glob("*.md"):
        if f.name == "README.md":
            out[("agent", str(f))] = Pair("agent", f, CURSOR / "agents" / "README.md", (CURSOR / "subagents" / "README.md",))
            continue
        sub = "agents" if f.stem in primaries else "subagents"
        add("agent", f, CURSOR / sub / f.name)
    for sub in ("agents", "subagents"):
        for f in (CURSOR / sub).glob("*.md"):
            if f.name != "README.md":
                add("agent", CLAUDE / "agents" / f.name, f)
    for base, other, name in ((CLAUDE, CURSOR, "claude"), (CURSOR, CLAUDE, "cursor")):
        for f in (base / "skills").rglob("*"):
            if f.is_file() and f.name not in SKIP_NAMES:
                rel = f.relative_to(base / "skills")
                c, u = (f, other / "skills" / rel) if name == "claude" else (other / "skills" / rel, f)
                add("skill", c, u)
    for name in TOP_LEVEL:
        if (CLAUDE / name).exists() or (CURSOR / name).exists():
            add("top", CLAUDE / name, CURSOR / name)
    return sorted(out.values(), key=lambda p: (p.kind, str(p.claude)))


_FRONT = re.compile(r"\A---\n.*?\n---\n", re.S)
_EXEC_MODE = re.compile(r"## Claude execution mode.*?(?=\n## )", re.S)
_BANNER = re.compile(r"(?m)^> \*\*Do not invoke this file via the Agent tool\.\*\*.*?(?=\n\n)", re.S)
_ONLY = re.compile(r"<!--\s*(?:claude|cursor)-only\s*-->.*?<!--\s*/(?:claude|cursor)-only\s*-->", re.S)


def normalize(text: str) -> list[str]:
    """Reduce a file to the content both tools must share."""
    text = text.replace("\r\n", "\n")
    text = _FRONT.sub("", text, count=1)
    text = _EXEC_MODE.sub("", text)
    text = _BANNER.sub("", text)
    text = _ONLY.sub("", text)
    text = text.replace(".claude/", "{T}/").replace(".cursor/", "{T}/")
    text = text.replace(".mdc", ".md").replace("/subagents/", "/agents/").replace(".cursorrules", "CLAUDE.md")
    text = re.sub(r"(?m)^Arguments: \$ARGUMENTS\s*$", "", text)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in text.split("\n")]
    return [ln for ln in lines if ln]


def read(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (FileNotFoundError, UnicodeDecodeError):
        return None


def compare() -> list[tuple[str, Pair, list[str]]]:
    """Return (status, pair, detail) for every pair that is not identical."""
    problems: list[tuple[str, Pair, list[str]]] = []
    for pair in pairs():
        c, u = read(pair.claude), read(pair.cursor)
        if u is not None and pair.cursor_extra:
            u += "\n" + "\n".join(read(extra) or "" for extra in pair.cursor_extra)
        if c is None and u is None:
            if pair.claude.exists() and pair.cursor.exists():
                # Binary or unreadable text: byte equality is the only fair test.
                if pair.claude.read_bytes() != pair.cursor.read_bytes():
                    problems.append(("DIFF", pair, ["binary files differ"]))
            continue
        if c is None or u is None:
            problems.append(("ONLY-CURSOR" if c is None else "ONLY-CLAUDE", pair, []))
            continue
        a, b = normalize(c), normalize(u)
        if a != b:
            detail: list[str] = []
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                if tag != "equal":
                    detail += [f"  claude: {x[:160]}" for x in a[i1:i2]] + [f"  cursor: {x[:160]}" for x in b[j1:j2]]
            problems.append(("DIFF", pair, detail))
    # The OOB skill folder (everything but SKILL.md) must be byte-identical.
    for f in sorted((CLAUDE / OOB_SKILL).rglob("*")) + sorted((CURSOR / OOB_SKILL).rglob("*")):
        if not f.is_file() or f.name in ("SKILL.md", *SKIP_NAMES):
            continue
        base = CLAUDE if CLAUDE in f.parents else CURSOR
        other = (CURSOR if base == CLAUDE else CLAUDE) / f.relative_to(base)
        if other.exists() and other.read_bytes() != f.read_bytes() and base == CLAUDE:
            problems.append(("DATA-DIFF", Pair("oob-data", f, other), ["bytes differ"]))
    return problems


def check(explain: bool) -> int:
    problems = compare()
    for status, pair, detail in problems:
        print(f"{status:12} {pair.kind:9} {pair.claude.relative_to(ROOT)}  <->  {pair.cursor.relative_to(ROOT)}")
        if explain:
            for line in detail[:12]:
                print(line)
    total = len(pairs())
    print(f"{'FAIL' if problems else 'PASS'}: {total} asset pairs, {len(problems)} with drift")
    return 1 if problems else 0


def sync_skill(relative: str) -> int:
    """Copy one skill folder between trees. For each file, the newer copy wins. SKILL.md is skipped."""
    copied = 0
    files: dict[str, list[Path]] = {}
    for base in (CLAUDE, CURSOR):
        folder = base / relative
        if not folder.is_dir():
            continue
        for f in folder.rglob("*"):
            if f.is_file() and f.name not in ("SKILL.md", *SKIP_NAMES):
                files.setdefault(str(f.relative_to(base)), []).append(f)
    for rel, found in files.items():
        newest = max(found, key=lambda p: p.stat().st_mtime_ns)
        for base in (CLAUDE, CURSOR):
            target = base / rel
            if target != newest and (not target.exists() or target.read_bytes() != newest.read_bytes()):
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(newest, target)
                copied += 1
    print(f"copied {copied} file(s)")
    return 0


def sync_oob() -> int:
    """Copy the CRM OOB skill folder between trees."""
    return sync_skill(OOB_SKILL)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Claude and Cursor asset parity.")
    sub = parser.add_subparsers(dest="command", required=True)
    chk = sub.add_parser("check")
    chk.add_argument("--explain", action="store_true", help="Print the differing lines.")
    sub.add_parser("sync-oob")
    sub.add_parser("sync-fno-oob")
    sub.add_parser("sync-dualwrite-oob")
    sub.add_parser("sync-scm-oob")
    args = parser.parse_args(argv)
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    if args.command == "check":
        return check(args.explain)
    if args.command == "sync-fno-oob":
        return sync_skill(FNO_OOB_SKILL)
    if args.command == "sync-dualwrite-oob":
        return sync_skill(DUALWRITE_OOB_SKILL)
    if args.command == "sync-scm-oob":
        return sync_skill(SCM_OOB_SKILL)
    return sync_oob()


if __name__ == "__main__":
    raise SystemExit(main())
