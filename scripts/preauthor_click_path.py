#!/usr/bin/env python3
"""Pre-author click-path check for /generate-test-cases-from-user-stories.

Runs after the application profile and recipe library are selected, and before
case JSON. Matches each planned story action to the selected recipe library.
When no recipe matches and neither the story nor an answer names a sitemap
page, opens a blocking click-path question. Does not pick a sitemap label the
story and answers do not name. Does not write case JSON while those rows are
open.

Usage:
    python scripts/preauthor_click_path.py check --stories STORIES --library FNO --register REGISTER --out PATHS
    python scripts/preauthor_click_path.py author --paths PATHS --out STEPS
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS = ROOT / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import open_dq_register  # noqa: E402
import oob_recipes  # noqa: E402

COMMAND = "/generate-test-cases-from-user-stories"
SITEMAP_SKILLS = {
    "CRM": (
        ROOT / ".cursor" / "skills" / "crm-sitemap-map",
        ROOT / ".claude" / "skills" / "crm-sitemap-map",
    ),
    "FNO": (
        ROOT / ".cursor" / "skills" / "fno-sitemap-map",
        ROOT / ".claude" / "skills" / "fno-sitemap-map",
    ),
    "SCM": (
        ROOT / ".cursor" / "skills" / "fno-sitemap-map",
        ROOT / ".claude" / "skills" / "fno-sitemap-map",
    ),
}
_TABLE_CELL = re.compile(r"^\|\s*([^|]+?)\s*\|")
_BOLD = re.compile(r"\*\*([^*]{3,80})\*\*")
_SKIP_LABELS = frozenset(
    {
        "menu item",
        "page caption",
        "verified `mi`",
        "new",
        "save",
        "delete",
        "filter",
        "open",
        "close",
        "ok",
        "cancel",
        "search",
        "modules",
        "expand all",
        "collapse all",
        "show",
        "manage",
        "location",
        "locations",
        "name",
        "status",
        "type",
        "date",
        "amount",
    }
)
_TABLE_HEADER = re.compile(r"menu item|page caption|sitemap", re.I)
_CLICK_SPLIT = re.compile(r"\s*(?:→|->|;|\n| then )\s*", re.I)
_USER_PREFIX = re.compile(r"^(?:the\s+)?user\s+", re.I)


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit(f"{path} must be a JSON object")
    return payload


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _stories(payload: dict[str, Any]) -> list[dict[str, Any]]:
    rows = payload.get("stories")
    if not isinstance(rows, list):
        raise SystemExit("stories JSON must contain a stories array")
    return [dict(row) for row in rows if isinstance(row, dict)]


def sitemap_labels(library: str) -> list[str]:
    """Exact menu-item and page-caption labels from the sitemap skill for this library."""
    labels: list[str] = []
    seen: set[str] = set()
    for folder in SITEMAP_SKILLS.get(library, ()):
        if not folder.is_dir():
            continue
        files = [folder / "SKILL.md", *sorted(folder.glob("*-reference.md"))]
        for path in files:
            if not path.is_file():
                continue
            in_menu_table = False
            for line in path.read_text(encoding="utf-8").splitlines():
                if line.startswith("|") and _TABLE_HEADER.search(line):
                    in_menu_table = True
                    continue
                if in_menu_table and not line.startswith("|"):
                    in_menu_table = False
                candidates: list[str] = []
                cell = _TABLE_CELL.match(line)
                if in_menu_table and cell:
                    candidates.append(cell.group(1).strip().strip("*"))
                if line.lstrip().startswith("- ") or ":" in line:
                    candidates.extend(match.group(1).strip() for match in _BOLD.finditer(line))
                for raw in candidates:
                    label = re.sub(r"\s+", " ", raw).strip(" .")
                    key = label.lower()
                    if key in _SKIP_LABELS or key in seen:
                        continue
                    if " " not in label and len(label) < 8:
                        continue
                    if label.startswith("---") or set(label) <= {"-", " "}:
                        continue
                    seen.add(key)
                    labels.append(label)
        if labels:
            break
    labels.sort(key=len, reverse=True)
    return labels


def named_sitemap_page(text: str, labels: list[str]) -> str:
    """Return a sitemap label only when `text` names that exact label."""
    blob = str(text or "")
    for label in labels:
        if re.search(rf"(?<!\w){re.escape(label)}(?!\w)", blob, re.I):
            return label
    return ""


def planned_actions(story: dict[str, Any]) -> list[dict[str, str]]:
    locator = str(story.get("source_locator") or "")
    bullets = story.get("acceptance_criteria_bullets") or story.get("acceptance_items") or []
    actions: list[dict[str, str]] = []
    if isinstance(bullets, list) and bullets:
        for index, item in enumerate(bullets, start=1):
            if isinstance(item, dict):
                text = str(item.get("text") or "").strip()
                source_id = str(item.get("id") or f"AC-{index:02d}")
            else:
                text = str(item or "").strip()
                source_id = f"AC-{index:02d}"
            if text:
                actions.append({"action": text, "source_id": source_id, "story_locator": locator})
        return actions
    description = str(story.get("description") or "").strip()
    if description:
        actions.append({"action": description, "source_id": "US", "story_locator": locator})
    return actions


_TAGS = re.compile(r"<[^>]+>")
# Role scope, permission, region, hierarchy, status-mapping, and hand-off statements say who may act
# or what is exchanged. They are not a click path.
_NOT_A_CLICK = re.compile(
    r"\b(operate[sd]?|security (?:model|privileges?|roles?)|privileges?|permissions?|regional|regions?|"
    r"hierarch\w+|business unit|apply globally|applies globally|highlight any|statuses? map|map(?:s|ped)? to|"
    r"are sent to|EMEA|APAC)\b"
    r"|(?:\b(?:and|or|inside|the|to)|,)\s*$"
    r"|\b(managers?|representatives?|leaders?|users?|roles?|team)\b[^.]{0,80}\b(can|cannot|may|must not|are allowed)\b",
    re.I,
)


def is_tester_action(action: str) -> bool:
    """False for a fragment or a role, permission, region, mapping, or hand-off statement.

    Markup is ignored. Anything else is treated as an action, and a recipe, a named sitemap page,
    or an operator answer is required for it.
    """
    text = re.sub(r"\s+", " ", _TAGS.sub(" ", str(action or ""))).strip()
    if len(text.split()) < 5:
        return False
    return not _NOT_A_CLICK.search(text)


def match_recipe(action: str, recipes: list[dict[str, Any]]) -> dict[str, Any] | None:
    found = oob_recipes.match_composite(action, recipes)
    if found:
        return found
    stripped = _USER_PREFIX.sub("", action).strip()
    if stripped and stripped != action:
        return oob_recipes.match_composite(stripped, recipes)
    return None


def _register_answers(register: dict[str, Any] | None) -> dict[str, dict[str, str]]:
    answers: dict[str, dict[str, str]] = {}
    if not register:
        return answers
    for item in register.get("items") or []:
        if not isinstance(item, dict):
            continue
        scope = str(item.get("scope") or "")
        if not scope.startswith("click:"):
            continue
        answers[scope] = {
            "status": str(item.get("status") or "open"),
            "answer": str(item.get("answer") or "").strip(),
        }
    return answers


def click_steps(answer: str) -> list[str]:
    """One step per named click. Does not invent a click the answer does not name."""
    text = str(answer or "").strip()
    if not text:
        return []
    parts = [part.strip(" .") for part in _CLICK_SPLIT.split(text) if part.strip(" .")]
    if len(parts) == 1 and "," in parts[0] and "select" in parts[0].lower():
        parts = [part.strip(" .") for part in parts[0].split(",") if part.strip(" .")]
    steps = []
    for part in parts:
        sentence = part if part.endswith(".") else f"{part}."
        steps.append(sentence[0].upper() + sentence[1:] if sentence else sentence)
    return steps


def recipe_steps(recipe: dict[str, Any]) -> list[dict[str, str]]:
    rows = []
    for index, step in enumerate(recipe.get("steps") or [], start=1):
        if not isinstance(step, dict):
            continue
        action = str(step.get("action") or "").strip()
        expected = str(step.get("expected") or "").strip()
        if action:
            rows.append({"step": str(index), "step_action": action, "step_expected": expected})
    return rows


def sitemap_step(label: str, library: str) -> dict[str, str]:
    if library == "CRM":
        action = f"From the left navigation menu, select {label}."
    else:
        action = f"Select {label}."
    return {
        "step": "1",
        "step_action": action,
        "step_expected": f"The {label} should be displayed.",
    }


def blocked_shell_steps(action: str) -> list[dict[str, str]]:
    return [
        {
            "step": "1",
            "step_action": action if action.endswith(".") else f"{action}.",
            "step_expected": "To be confirmed.",
        }
    ]


def analyze_click_paths(
    stories: list[dict[str, Any]],
    *,
    library: str,
    clarifications: list[dict[str, Any]] | None = None,
    register: dict[str, Any] | None = None,
    dual_write: bool = False,
) -> dict[str, Any]:
    labels = sitemap_labels(library if library != "DualWrite" else "FNO")
    recipes = oob_recipes.load_library(library) if library in oob_recipes.LIBRARIES else []
    answers = _register_answers(register)
    rows: list[dict[str, Any]] = []
    number = 1
    for story in stories:
        story_library = library
        if not story_library:
            story_library = oob_recipes.library_for_case(story, dual_write=dual_write) or ""
        story_recipes = oob_recipes.load_library(story_library) if story_library in oob_recipes.LIBRARIES else recipes
        story_labels = sitemap_labels(story_library) if story_library else labels
        for planned in planned_actions(story):
            action_id = f"ACT-{number:03d}"
            number += 1
            action = planned["action"]
            scope = f"click:{action_id}"
            recorded = answers.get(scope) or {}
            status = recorded.get("status") or "open"
            answer = recorded.get("answer") or ""
            recipe = match_recipe(action, story_recipes)
            named = named_sitemap_page(action, story_labels)
            if recipe:
                rows.append(
                    {
                        "action_id": action_id,
                        "scope": scope,
                        "story_locator": planned["story_locator"],
                        "source_id": planned["source_id"],
                        "action": action,
                        "status": "matched_recipe",
                        "recipe_id": recipe.get("id"),
                        "sitemap_page": named,
                        "click_path": "",
                        "question": "",
                    }
                )
                continue
            if named and status not in ("answered", "waived"):
                rows.append(
                    {
                        "action_id": action_id,
                        "scope": scope,
                        "story_locator": planned["story_locator"],
                        "source_id": planned["source_id"],
                        "action": action,
                        "status": "named_sitemap",
                        "recipe_id": "",
                        "sitemap_page": named,
                        "click_path": "",
                        "question": "",
                    }
                )
                continue
            if status == "answered" and answer:
                named_clicks = click_steps(answer)
                page = "" if len(named_clicks) > 1 else named_sitemap_page(answer, story_labels)
                rows.append(
                    {
                        "action_id": action_id,
                        "scope": scope,
                        "story_locator": planned["story_locator"],
                        "source_id": planned["source_id"],
                        "action": action,
                        "status": "answered",
                        "recipe_id": "",
                        "sitemap_page": page,
                        "click_path": answer,
                        "question": "",
                    }
                )
                continue
            if status == "waived":
                rows.append(
                    {
                        "action_id": action_id,
                        "scope": scope,
                        "story_locator": planned["story_locator"],
                        "source_id": planned["source_id"],
                        "action": action,
                        "status": "waived",
                        "recipe_id": "",
                        "sitemap_page": "",
                        "click_path": "",
                        "question": "",
                    }
                )
                continue
            if not is_tester_action(action):
                rows.append(
                    {
                        "action_id": action_id,
                        "scope": scope,
                        "story_locator": planned["story_locator"],
                        "source_id": planned["source_id"],
                        "action": action,
                        "status": "not_a_click_action",
                        "recipe_id": "",
                        "sitemap_page": "",
                        "click_path": "",
                        "question": "",
                    }
                )
                continue
            question = (
                f'No {story_library or "selected"} recipe matches "{action}". '
                "Which confirmed click path or sitemap page should the tester use? "
                "Name only a page the sources or your answer already identify. "
                "Do not substitute a different sitemap label."
            )
            rows.append(
                {
                    "action_id": action_id,
                    "scope": scope,
                    "story_locator": planned["story_locator"],
                    "source_id": planned["source_id"],
                    "action": action,
                    "status": "open",
                    "recipe_id": "",
                    "sitemap_page": "",
                    "click_path": "",
                    "question": question,
                    "library": story_library,
                }
            )
    return {"schema_version": "1.0", "library": library, "actions": rows}


def dq_items_for_click_paths(payload: dict[str, Any], *, source_path: str) -> list[dict[str, Any]]:
    items = []
    for row in payload.get("actions") or []:
        if row.get("status") != "open":
            continue
        items.append(
            open_dq_register.blocking_item(
                item_id=f"DQ-TC-CLICK-{str(row.get('action_id') or '000').split('-')[-1]}",
                command=COMMAND,
                condition="oob_recipe_missing",
                question=str(row.get("question") or ""),
                scope=str(row.get("scope") or ""),
                source_path=source_path,
                source_locator=str(row.get("story_locator") or "click-path"),
                raised_by="preauthor-click-path",
            )
        )
    return items


def click_path_blocked(payload: dict[str, Any]) -> bool:
    return any(row.get("status") == "open" for row in payload.get("actions") or [])


def author_steps(payload: dict[str, Any], *, library: str) -> dict[str, Any]:
    """Write numbered steps from a recipe, a confirmed click path, or a named sitemap page."""
    recipes = oob_recipes.recipe_by_id(oob_recipes.load_library(library) if library in oob_recipes.LIBRARIES else [])
    cases = []
    for row in payload.get("actions") or []:
        status = str(row.get("status") or "")
        action = str(row.get("action") or "")
        if status == "matched_recipe":
            recipe = recipes.get(str(row.get("recipe_id") or ""), {})
            steps = recipe_steps(recipe) or blocked_shell_steps(action)
            blocked = not recipe_steps(recipe)
        elif status == "named_sitemap" and row.get("sitemap_page"):
            steps = [sitemap_step(str(row["sitemap_page"]), library)]
            blocked = False
        elif status == "answered":
            named = click_steps(str(row.get("click_path") or ""))
            if row.get("sitemap_page") and len(named) <= 1:
                steps = [sitemap_step(str(row["sitemap_page"]), library)]
            else:
                steps = [
                    {
                        "step": str(index),
                        "step_action": text,
                        "step_expected": "The named control or page should be displayed.",
                    }
                    for index, text in enumerate(named, start=1)
                ]
            blocked = not steps
            if blocked:
                steps = blocked_shell_steps(action)
        else:
            steps = blocked_shell_steps(action)
            blocked = True
        cases.append(
            {
                "action_id": row.get("action_id"),
                "action": action,
                "blocked": blocked,
                "execution_status": "Blocked - Pending Clarification" if blocked else "Not Executed",
                "security_role": "Not Confirmed" if blocked else "",
                "steps": steps,
                "traceability": (
                    [{"source_type": "OOB", "source_reference": row.get("recipe_id")}]
                    if status == "matched_recipe" and row.get("recipe_id")
                    else [{"source_type": "CQ", "source_reference": "CQ-CLICK"}]
                    if status == "answered"
                    else [{"source_type": "US", "source_reference": row.get("source_id")}]
                ),
            }
        )
    return {"schema_version": "1.0", "cases": cases}


def _clarifications(path: Path | None) -> list[dict[str, Any]]:
    if path is None or not path.is_file():
        return []
    payload = _load_json(path)
    rows = payload.get("clarifications")
    return [row for row in rows if isinstance(row, dict)] if isinstance(rows, list) else []


def _drop_obsolete_click_rows(register_path: Path, payload: dict[str, Any]) -> None:
    """Remove an unanswered click-path row whose action no longer needs a click path.

    An answered or waived row is never removed. This only drops a row this check raised and that
    the current rules no longer open.
    """
    if not register_path.is_file():
        return
    document = _load_json(register_path)
    still_open = {str(row.get("scope")) for row in payload.get("actions") or [] if row.get("status") == "open"}
    items = document.get("items")
    if not isinstance(items, list):
        return
    kept = [
        item
        for item in items
        if not (
            item.get("condition") == "oob_recipe_missing"
            and item.get("status") == "open"
            and str(item.get("scope") or "").startswith("click:")
            and str(item.get("scope")) not in still_open
        )
    ]
    if len(kept) != len(items):
        document["items"] = kept
        _write_json(register_path, document)


def check(args: argparse.Namespace) -> int:
    stories_path = Path(args.stories)
    stories = _stories(_load_json(stories_path))
    register = _load_json(Path(args.register)) if args.register and Path(args.register).is_file() else None
    library = str(args.library or "")
    if not library and stories:
        library = oob_recipes.library_for_case(stories[0], dual_write=bool(args.dual_write)) or ""
    payload = analyze_click_paths(
        stories,
        library=library,
        clarifications=_clarifications(Path(args.clarifications) if args.clarifications else None),
        register=register,
        dual_write=bool(args.dual_write),
    )
    _write_json(Path(args.out), payload)
    if args.register:
        _drop_obsolete_click_rows(Path(args.register), payload)
        open_dq_register.write_register(
            Path(args.register),
            COMMAND,
            dq_items_for_click_paths(payload, source_path=str(stories_path)),
        )
    if args.cases:
        cases_path = Path(args.cases)
        if cases_path.exists():
            raise SystemExit("pre-author click-path check refuses to edit an existing case JSON")
    blocked = click_path_blocked(payload)
    print(
        json.dumps(
            {
                "click_path_gate": "BLOCKED" if blocked else "CLEAR",
                "open_actions": [row["action_id"] for row in payload["actions"] if row.get("status") == "open"],
            }
        )
    )
    return 2 if blocked else 0


def author(args: argparse.Namespace) -> int:
    payload = _load_json(Path(args.paths))
    if click_path_blocked(payload):
        raise SystemExit("click-path questions are still open; case JSON is not written")
    library = str(args.library or payload.get("library") or "")
    authored = author_steps(payload, library=library)
    _write_json(Path(args.out), authored)
    print(str(args.out))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pre-author recipe and sitemap click-path check.")
    sub = parser.add_subparsers(dest="command", required=True)
    check_parser = sub.add_parser("check", help="Match recipes and open blocking click-path questions.")
    check_parser.add_argument("--stories", required=True)
    check_parser.add_argument("--library", default="")
    check_parser.add_argument("--dual-write", action="store_true")
    check_parser.add_argument("--clarifications")
    check_parser.add_argument("--register")
    check_parser.add_argument("--out", required=True)
    check_parser.add_argument("--cases", help="Case JSON path. The check does not write this file.")
    author_parser = sub.add_parser("author", help="Write numbered steps after click-path rows are answered or waived.")
    author_parser.add_argument("--paths", required=True)
    author_parser.add_argument("--library", default="")
    author_parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    if args.command == "check":
        return check(args)
    if args.command == "author":
        return author(args)
    raise SystemExit(f"unknown command {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
