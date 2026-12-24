#!/usr/bin/env python3
"""Dynamics 365 out-of-box UI recipes: loader, trigger matcher, expansion check.

CRM recipes live in `.claude/skills/d365-crm-oob-recipes/recipes/*.yaml`.
Finance recipes live in `d365-fno-oob-recipes`. Supply Chain Management
recipes live in `d365-scm-oob-recipes`. Dual-write recipes live in
`d365-dualwrite-oob-recipes`. They are navigation only. They never carry a
business rule. The validator uses this module to fail a case whose Step
Action still holds the collapsed sentence a recipe replaces, and the
traceability layer uses it to index `OOB-*` ids from every library.
On an unflagged run, Area Path Node2 selects CRM, FNO, or SCM. Dual-write
is identified by the `--DualWrite` flag, not by story text.

Usage:
    python scripts/oob_recipes.py validate [--dir PATH]
    python scripts/oob_recipes.py list [--dir PATH]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any, Iterable

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "d365-crm-oob-recipes"
FNO_SKILL_NAME = "d365-fno-oob-recipes"
SCM_SKILL_NAME = "d365-scm-oob-recipes"
DUALWRITE_SKILL_NAME = "d365-dualwrite-oob-recipes"
LIBRARIES = {
    "CRM": SKILL_NAME,
    "FNO": FNO_SKILL_NAME,
    "SCM": SCM_SKILL_NAME,
    "DualWrite": DUALWRITE_SKILL_NAME,
}
# Tokens already registered in config.yaml playwright_execution.applications.
# Dual-write is not listed here. Identification is the --DualWrite flag, not story text.
APPLICATION_TOKENS = {
    "CRM": ("CRM", "Sales", "Sales Hub", "Customer Service Hub"),
    "FNO": ("Finance and Operations",),
}
# Dual-write Application / ISV may say Finance for the F&O client. Unflagged
# fallback keeps APPLICATION_TOKENS and does not treat Finance as that token.
DUALWRITE_FNO_TOKENS = ("Finance and Operations", "Finance")
# Area Path Node2 values that select a recipe library. Match the whole segment.
NODE2_LIBRARIES = {"CRM": "CRM", "Finance": "FNO", "SCM": "SCM"}
LIBRARY_LOAD_ORDER = ("CRM", "FNO", "SCM", "DualWrite")
# The skill is kept identically in both tool trees. Either tree alone must work, so the
# loader takes the first one that exists. `scripts/tool_asset_parity.py check` keeps them equal.
TOOL_TREES = (".claude", ".cursor")
DEFAULT_DIR = REPO_ROOT / ".claude" / "skills" / SKILL_NAME / "recipes"


def skill_dirs(skill_name: str = SKILL_NAME) -> list[Path]:
    """Every tool tree's copy of one skill folder that exists, in TOOL_TREES order."""
    return [
        REPO_ROOT / tree / "skills" / skill_name
        for tree in TOOL_TREES
        if (REPO_ROOT / tree / "skills" / skill_name).is_dir()
    ]
ID_PATTERN = re.compile(r"^OOB-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3}$")
LEARN_HOST = "learn.microsoft.com"
# Steps the rulebook writes for every case. No recipe trigger may swallow them.
ORDINARY_STEPS = (
    "From the left navigation menu, select Opportunities.",
    "From the left navigation menu, select Cases.",
    "Search for the record using the Topic value in Test Data.",
    "In Opportunity Filter by keyword, search using the Topic value in Test Data.",
    "Select the All Opportunities view.",
    "Select and open the opportunity.",
    "Open the opportunity returned by that search.",
    "Select New.",
    "Click New.",
    "Select Save.",
    "Click Save.",
    "Save the record.",
    "Select and reopen the saved record.",
    "Reopen the saved record.",
    "Click OK.",
    "Select OK.",
    "Enter Topic, Currency, Company, and Owner using Test Data.",
    "Enter Topic using the Topic value in Test Data.",
    "Open Opportunities in Sales Hub.",
    "Expand Site Map and click Opportunities under Sales.",
)
_ENTRY_ACTION = re.compile(r"(?i)\benter\b|\btype\s+(?:in|into)\b|^\s*type\b")
_NAV_OR_SAVE_ACTION = re.compile(r"(?i)\b(?:open|navigate|search|select|save|click|sign in)\b")


def _norm(text: Any) -> str:
    value = re.sub(r"\s+", " ", str(text or "")).strip().lower()
    return value.rstrip(".").strip()


# Parsing 250+ recipes is slow in pure-Python YAML. Reparse only when a file changes.
_CACHE: dict[str, tuple[tuple[tuple[str, int], ...], list[dict[str, Any]]]] = {}


def recipe_dir(
    path: str | Path | list[str] | tuple[str, ...] | None = None,
    skill_name: str = SKILL_NAME,
) -> Path:
    """Resolve one recipes folder. `path` may be one path or a list of candidates (first existing wins)."""
    if not path:
        for folder in skill_dirs(skill_name):
            if (folder / "recipes").is_dir():
                return folder / "recipes"
        return REPO_ROOT / ".claude" / "skills" / skill_name / "recipes"
    candidates = [path] if isinstance(path, (str, Path)) else list(path)
    resolved = [Path(item) if Path(item).is_absolute() else REPO_ROOT / item for item in candidates]
    for item in resolved:
        if item.is_dir():
            return item
    return resolved[0]


def library_recipe_dir(library: str) -> Path:
    """First existing recipes folder for CRM, FNO, SCM, or DualWrite."""
    skill_name = LIBRARIES.get(library) or SKILL_NAME
    return recipe_dir(skill_name=skill_name)


def load_library(library: str) -> list[dict[str, Any]]:
    """Recipes for one application library. CRM is the default skill."""
    return load_recipes(library_recipe_dir(library))


def load_all_recipes() -> list[dict[str, Any]]:
    """CRM, then FNO, then SCM, then Dual-write recipes. Ids are unique across the libraries."""
    seen: set[str] = set()
    recipes: list[dict[str, Any]] = []
    for library in LIBRARY_LOAD_ORDER:
        for item in load_library(library):
            rid = str(item.get("id") or "")
            if rid and rid in seen:
                continue
            if rid:
                seen.add(rid)
            recipes.append(item)
    return recipes


def cited_libraries(text: str) -> list[str]:
    """Application keys whose config tokens appear in `text`, in CRM then FNO order."""
    blob = str(text or "")
    found: list[str] = []
    for key, tokens in APPLICATION_TOKENS.items():
        for token in sorted(tokens, key=len, reverse=True):
            if re.search(rf"(?<!\w){re.escape(token)}(?!\w)", blob, re.I):
                found.append(key)
                break
    return found


def _token_in(text: str, token: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(token)}(?!\w)", str(text or ""), re.I) is not None


def area_path_segments(path: Any) -> list[str]:
    """Split an Area Path on \\ or / and trim each segment. Day2 and Day 2 stay Node1."""
    return [part.strip() for part in re.split(r"[\\/]", str(path or "")) if part.strip()]


def area_path_node2_libraries(path: Any) -> list[str]:
    """Recipe libraries named by Area Path segments CRM, Finance, or SCM.

    Match the whole segment after trim. Leaf names such as Accounts Receivable
    do not select a library. More than one of those Node2 values stays a list
    so the caller can refuse to pick.
    """
    found: list[str] = []
    lookup = {key.lower(): library for key, library in NODE2_LIBRARIES.items()}
    for segment in area_path_segments(path):
        library = lookup.get(segment.lower())
        if library and library not in found:
            found.append(library)
    return found


def case_area_path(case: dict[str, Any] | None) -> str:
    if not case:
        return ""
    for key in ("area_path", "Area Path"):
        if case.get(key):
            return str(case.get(key))
    return ""


def case_application_text(case: dict[str, Any] | None) -> str:
    """Application / ISV on a case or its steps. Area Path is not included."""
    if not case:
        return ""
    explicit: list[str] = []
    for key in ("application_isv", "application", "Application / ISV"):
        if case.get(key):
            explicit.append(str(case.get(key)))
    for step in case.get("steps") or []:
        if isinstance(step, dict):
            for key in ("application_isv", "Application / ISV"):
                if step.get(key):
                    explicit.append(str(step.get(key)))
    return " ".join(explicit)


def case_citation_text(case: dict[str, Any] | None) -> str:
    """Application citation on a case. Application / ISV wins over story prose."""
    if not case:
        return ""
    explicit = case_application_text(case)
    if explicit:
        return explicit
    parts = [
        case.get("pretest_setup"),
        case.get("preconditions"),
        case.get("description"),
        case.get("test_case_description"),
        case.get("area_path"),
        case.get("Area Path"),
        case.get("nearest_feature_title"),
    ]
    return " ".join(str(part) for part in parts if part)


def _dualwrite_app_libraries(text: str) -> list[str]:
    """CRM and/or FNO from Dual-write Application / ISV. Finance names the F&O client."""
    blob = str(text or "")
    found: list[str] = []
    for token in sorted(APPLICATION_TOKENS["CRM"], key=len, reverse=True):
        if _token_in(blob, token):
            found.append("CRM")
            break
    for token in sorted(DUALWRITE_FNO_TOKENS, key=len, reverse=True):
        if _token_in(blob, token):
            found.append("FNO")
            break
    return found


def library_for_case(case: dict[str, Any] | None, *, dual_write: bool = False) -> str | None:
    """Recipe library for one case.

    Unflagged: Area Path Node2 CRM, Finance, or SCM wins over Application / ISV.
    More than one of those Node2 values does not pick a library. When Area Path
    has none of them, Application / ISV tokens stay the fallback.
    Dual-write: Application / ISV chooses CRM vs F&O. Area Path Node2 SCM
    chooses SCM recipes for that F&O-side action. Dual-write actions stay on
    the Dual-write library at expansion time. Dual-write is not inferred from
    story text.
    """
    if dual_write:
        found = _dualwrite_app_libraries(case_application_text(case))
        if len(found) != 1:
            return None
        if found[0] == "CRM":
            return "CRM"
        node2 = area_path_node2_libraries(case_area_path(case))
        if node2 == ["SCM"]:
            return "SCM"
        if len(node2) > 1:
            return None
        return "FNO"
    node2 = area_path_node2_libraries(case_area_path(case))
    if len(node2) > 1:
        return None
    if len(node2) == 1:
        return node2[0]
    found = cited_libraries(case_citation_text(case))
    if len(found) == 1:
        return found[0]
    return None


def is_recipe_input_row(action: str, recipes: Iterable[dict[str, Any]]) -> bool:
    """True when this Step Action is a matched recipe's filled input row."""
    text = re.sub(r"\s+", " ", str(action or "")).strip()
    if not text:
        return False
    normal = _norm(text)
    for recipe in recipes:
        for step in recipe.get("steps") or []:
            if not isinstance(step, dict):
                continue
            template = str(step.get("action") or "")
            if "{fields}" not in template:
                if _norm(template) == normal and _ENTRY_ACTION.search(template):
                    return True
                continue
            prefix, suffix = template.split("{fields}", 1)
            head, tail = _norm(prefix), _norm(suffix)
            if head and not normal.startswith(head):
                continue
            if tail and not normal.endswith(tail):
                continue
            middle = normal[len(head) : len(normal) - len(tail) if tail else None].strip(" ,")
            if middle:
                return True
    return False


def load_recipes(path: str | Path | list[str] | tuple[str, ...] | None = None) -> list[dict[str, Any]]:
    """Return every recipe, each tagged with its `area`. A missing folder is empty."""
    if yaml is None:
        raise RuntimeError("PyYAML is required to read OOB recipes")
    folder = recipe_dir(path)
    if not folder.is_dir():
        return []
    files = sorted(folder.glob("*.yaml"))
    stamp = tuple((file.name, file.stat().st_mtime_ns) for file in files)
    cached = _CACHE.get(str(folder))
    if cached and cached[0] == stamp:
        return list(cached[1])
    recipes: list[dict[str, Any]] = []
    for file in files:
        data = yaml.safe_load(file.read_text(encoding="utf-8")) or {}
        area = str(data.get("area") or file.stem)
        for item in data.get("recipes") or []:
            if isinstance(item, dict):
                recipes.append({**item, "area": area, "_file": file.name})
    _CACHE[str(folder)] = (stamp, recipes)
    return list(recipes)


def load_skips(path: str | Path | list[str] | tuple[str, ...] | None = None) -> list[dict[str, Any]]:
    """Manifest pages a batch judged to have no UI action sequence: [{url, reason}]."""
    if yaml is None:
        raise RuntimeError("PyYAML is required to read OOB recipes")
    folder = recipe_dir(path)
    skips: list[dict[str, Any]] = []
    if folder.is_dir():
        for file in sorted(folder.glob("*.yaml")):
            data = yaml.safe_load(file.read_text(encoding="utf-8")) or {}
            for item in data.get("skipped") or []:
                if isinstance(item, dict) and item.get("url"):
                    skips.append({**item, "_file": file.name})
    return skips


def norm_url(url: Any) -> str:
    """Compare Learn URLs ignoring locale, query, fragment, case, and a trailing slash."""
    text = str(url or "").strip().split("#")[0].split("?")[0].lower().rstrip("/")
    return text.replace("learn.microsoft.com/en-us/", "learn.microsoft.com/")


def recipe_ids(recipes: Iterable[dict[str, Any]]) -> set[str]:
    return {str(item.get("id")) for item in recipes if item.get("id")}


def recipe_by_id(recipes: Iterable[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {str(item["id"]): item for item in recipes if item.get("id")}


def _compiled(recipe: dict[str, Any]) -> tuple[set[str], list[re.Pattern[str]]]:
    """Own normalized step actions and compiled triggers, memoized on the recipe dict."""
    cx = recipe.get("_cx")
    if cx is None:
        own = {_norm(step.get("action")) for step in recipe.get("steps") or [] if isinstance(step, dict)}
        patterns: list[re.Pattern[str]] = []
        for pattern in recipe.get("triggers") or []:
            try:
                patterns.append(re.compile(str(pattern)))
            except re.error:
                continue
        cx = (own, patterns)
        recipe["_cx"] = cx
    return cx


def match_composite(action: str, recipes: Iterable[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the recipe whose `triggers` match this collapsed Step Action, else None.

    A sentence that is one of a recipe's own expanded steps never matches.
    """
    text = re.sub(r"\s+", " ", str(action or "")).strip()
    if not text:
        return None
    normal = _norm(text)
    best: dict[str, Any] | None = None
    best_span = 0
    for recipe in recipes:
        own, patterns = _compiled(recipe)
        if normal in own:
            continue
        for pattern in patterns:
            found = pattern.search(text)
            # The longest match is the most specific recipe. "Create an opportunity call"
            # beats "Create an opportunity" when both triggers match. A tie keeps the first.
            if found and found.end() - found.start() > best_span:
                best, best_span = recipe, found.end() - found.start()
    return best


def fixed_actions(recipe: dict[str, Any]) -> list[str]:
    """Normalized actions of steps that carry no placeholder, in recipe order."""
    return [
        _norm(step.get("action"))
        for step in recipe.get("steps") or []
        if isinstance(step, dict) and step.get("fixed") is True and "{" not in str(step.get("action") or "")
    ]


def expanded_recipes(step_actions: Iterable[str], recipes: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Recipes whose fixed steps appear, in order, in this case's Step Actions.

    A recipe with one fixed step needs that step. A recipe with more needs at
    least two, so a shared step such as "Select Save." does not claim a recipe.
    A recipe whose only fixed step is an ordinary step such as Select Save,
    Select New, or Click OK does not claim that ordinary step.
    """
    actions = [_norm(item) for item in step_actions]
    ordinary = {_norm(item) for item in ORDINARY_STEPS}
    found: list[dict[str, Any]] = []
    for recipe in recipes:
        fixed = fixed_actions(recipe)
        if not fixed:
            continue
        if len(fixed) == 1 and fixed[0] in ordinary:
            continue
        need = 1 if len(fixed) == 1 else 2
        cursor = 0
        hits = 0
        for wanted in fixed:
            try:
                cursor = actions.index(wanted, cursor) + 1
            except ValueError:
                continue
            # An ordinary step (Select New, Select Save, Click OK) is in many recipes and in many
            # hand-written cases. It does not by itself show that a case expands this recipe.
            if wanted in ordinary:
                continue
            hits += 1
        if hits >= need:
            found.append(recipe)
    return found


def validate_recipes(recipes: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for item in recipes:
        rid = str(item.get("id") or "")
        where = rid or f"{item.get('_file')}: (no id)"
        if not ID_PATTERN.match(rid):
            errors.append(f"{where}: id must match {ID_PATTERN.pattern}")
        if rid in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(rid)
        for key in ("title", "entity", "app"):
            if not str(item.get(key) or "").strip():
                errors.append(f"{where}: {key} is required")
        if item.get("confidence") not in {"explicit", "derived"}:
            errors.append(f"{where}: confidence must be explicit or derived")
        if not isinstance(item.get("tenant_verified"), bool):
            errors.append(f"{where}: tenant_verified must be true or false")
        sources = item.get("sources") or []
        if not sources:
            errors.append(f"{where}: at least one Learn source is required")
        for source in sources:
            url = str((source or {}).get("url") or "")
            if LEARN_HOST not in url:
                errors.append(f"{where}: source {url or '(blank)'} is not on {LEARN_HOST}")
            if not (source or {}).get("retrieved"):
                errors.append(f"{where}: source {url} has no retrieved date")
        steps = item.get("steps") or []
        if not steps:
            errors.append(f"{where}: steps are required")
        for index, step in enumerate(steps, start=1):
            if not isinstance(step, dict):
                errors.append(f"{where}: step {index} is not an object")
                continue
            action = str(step.get("action") or "").strip()
            expected = str(step.get("expected") or "").strip()
            if not action or not expected:
                errors.append(f"{where}: step {index} needs action and expected")
            # Same rules as scripts/msd_test_case_xlsx_layout.py check_authoring_contract.
            if sum(1 for part in re.split(r"[.!?]+", action) if part.strip()) > 1:
                errors.append(f"{where}: step {index} action has more than one sentence")
            if _ENTRY_ACTION.search(action) and _NAV_OR_SAVE_ACTION.search(action):
                errors.append(f"{where}: step {index} action mixes entry with navigation or save")
            if not isinstance(step.get("fixed"), bool):
                errors.append(f"{where}: step {index} needs fixed: true or false")
        triggers = item.get("triggers") or []
        if not triggers:
            errors.append(f"{where}: triggers are required")
        compiled: list[re.Pattern[str]] = []
        for pattern in triggers:
            try:
                compiled.append(re.compile(str(pattern)))
            except re.error as exc:
                errors.append(f"{where}: trigger {pattern!r} does not compile: {exc}")
                continue
            if not re.sub(r"^\(\?[a-z]+\)", "", str(pattern)).startswith("^"):
                errors.append(f"{where}: trigger {pattern!r} must start with ^ so it only matches a whole step sentence")
            for ordinary in ORDINARY_STEPS:
                if re.search(str(pattern), ordinary):
                    errors.append(f"{where}: trigger {pattern!r} matches the ordinary step {ordinary!r}")
        for index, step in enumerate(steps, start=1):
            action = str((step or {}).get("action") or "")
            if any(rx.search(action) for rx in compiled):
                errors.append(f"{where}: trigger matches its own step {index}; expansion would loop")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dynamics 365 OOB recipe tools.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "list"):
        item = sub.add_parser(name)
        item.add_argument("--dir", default=None)
    args = parser.parse_args(argv)
    recipes = load_recipes(args.dir)
    if args.command == "list":
        for item in recipes:
            flag = "tenant-verified" if item.get("tenant_verified") else "learn-only"
            print(f"{item.get('id')}\t{flag}\t{len(item.get('steps') or [])} steps\t{item.get('title')}")
        return 0
    errors = validate_recipes(recipes)
    for error in errors:
        print(f"FAIL: {error}", file=sys.stderr)
    print(f"{'FAIL' if errors else 'PASS'}: {len(recipes)} recipes, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
