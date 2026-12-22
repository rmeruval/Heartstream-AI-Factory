#!/usr/bin/env python3
"""Canonical MSD user-story test-case workbook layout: role lookup, write helpers, validation.

All `/generate-test-cases-from-user-stories` Excel output must be written through
`write_workbook()` and pass `validate_workbook()`. Column names, sheet names,
ID patterns, enums, and styling come from docs/intake/msd-test-case-rulebook.yaml.
Styling fallbacks in this module are intentional (static presentation only);
register/coverage cell values must come from case JSON, never from hardcoded data here.
"""
from __future__ import annotations

import csv
import html
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.table import Table, TableStyleInfo
    from openpyxl.worksheet.worksheet import Worksheet
except ImportError:  # pragma: no cover
    Workbook = None  # type: ignore
    load_workbook = None  # type: ignore
    Alignment = None  # type: ignore
    Font = None  # type: ignore
    PatternFill = None  # type: ignore
    get_column_letter = None  # type: ignore
    Worksheet = Any  # type: ignore


def load_rulebook(path: Path) -> dict[str, Any]:
    if yaml is None:
        raise SystemExit("FAIL: PyYAML required (pip install pyyaml)")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit("rulebook root must be a mapping")
    return data


def role(rulebook: dict[str, Any], sheet_key: str, role_name: str) -> str:
    roles = rulebook["columns"][sheet_key]["roles"]
    header = roles.get(role_name)
    if not header:
        raise KeyError(f"rulebook columns.{sheet_key}.roles.{role_name} missing")
    return str(header)


def headers(rulebook: dict[str, Any], sheet_key: str) -> list[str]:
    cols = rulebook["columns"][sheet_key].get("order")
    if not cols:
        raise ValueError(f"rulebook columns.{sheet_key}.order missing")
    return list(cols)


def sheet_cfg(rulebook: dict[str, Any], sheet_key: str) -> dict[str, Any]:
    return rulebook["workbook"]["sheets"][sheet_key]


def sheet_name(rulebook: dict[str, Any], sheet_key: str) -> str:
    return str(sheet_cfg(rulebook, sheet_key)["name"])


def project_label(rulebook: dict[str, Any], config_name: str | None = None) -> str:
    spec = rulebook.get("workbook", {}).get("project_label", {})
    placeholders = set(spec.get("placeholder_tokens") or ["<project-name>", ""])
    name = (config_name or "").strip()
    if name and name not in placeholders:
        return name
    return str(spec.get("fallback") or "User stories")


def format_test_case_id(rulebook: dict[str, Any], scenario_id: int, polarity: str, seq: int = 1) -> str:
    spec = rulebook["id_patterns"]["test_case_id"]
    polar = spec["polarity"][polarity]
    return str(spec["pattern"]).format(scenario=int(scenario_id), polarity=polar, seq=int(seq))


def test_case_id_re(rulebook: dict[str, Any]) -> re.Pattern[str]:
    raw = rulebook["id_patterns"]["test_case_id"].get("regex") or r"^TC(\d{2})-([PN])(\d{2})$"
    return re.compile(raw)


def blank_row(column_order: list[str]) -> dict[str, str]:
    return {h: "" for h in column_order}


def cell_str(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def html_unescape_cell(value: str, enabled: bool) -> str:
    if not enabled:
        return value
    return html.unescape(value)


def bind_aliases(rulebook: dict[str, Any], bind_key: str, canonical: str) -> list[str]:
    spec = ((rulebook.get("input") or {}).get("field_bind_aliases") or {}).get(bind_key)
    if isinstance(spec, list) and spec:
        out: list[str] = []
        for item in spec:
            token = cell_str(item)
            if token and token not in out:
                out.append(token)
        return out or [canonical]
    return [canonical]


def first_nonempty(row: dict[str, str], columns: list[str]) -> str:
    for col in columns:
        val = cell_str(row.get(col))
        if val:
            return val
    return ""


def resolve_bound_field(row: dict[str, str], rulebook: dict[str, Any], bind_key: str, canonical: str) -> str:
    return first_nonempty(row, bind_aliases(rulebook, bind_key, canonical))


def resolve_title(row: dict[str, str], work_item_type: str, rulebook: dict[str, Any], canonical: str) -> str:
    spec = (rulebook.get("input") or {}).get("title_resolution") or {}
    by_type = spec.get("by_work_item_type") or {}
    order = by_type.get(work_item_type) or spec.get("default") or bind_aliases(rulebook, "title", canonical)
    return first_nonempty(row, [str(c) for c in order]) or resolve_bound_field(row, rulebook, "title", canonical)


def strip_numbering_prefix(rulebook: dict[str, Any], text: str) -> str:
    original = cell_str(text)
    if not original:
        return original
    patterns = ((rulebook.get("input") or {}).get("grouping") or {}).get("numbering_prefix_patterns") or []
    t = original
    for pat in patterns:
        t = re.sub(str(pat), "", t, count=1).strip()
    return t or original


def area_path_leaf(path: str) -> str:
    parts = [p.strip() for p in re.split(r"[\\/]", cell_str(path)) if p.strip()]
    return parts[-1] if parts else ""


def join_unique(values: list[str], sep: str) -> str:
    seen: list[str] = []
    for raw in values:
        for part in (raw or "").split(sep):
            token = part.strip()
            if token and token not in seen:
                seen.append(token)
    return sep.join(seen)


def _require_openpyxl() -> None:
    if Workbook is None or load_workbook is None:
        raise SystemExit("FAIL: openpyxl required (pip install openpyxl)")


def _styling(rulebook: dict[str, Any]) -> dict[str, Any]:
    return dict(rulebook.get("workbook", {}).get("styling") or {})


def _style_colors(styling: dict[str, Any]) -> dict[str, str]:
    defaults = {
        "title_band": "16324F",
        "table_header": "2F75B5",
        "metrics_header": "2F75B5",
        "metrics_row": "EAF2F8",
        "design_basis_row": "F3F6F8",
        "on_dark": "FFFFFF",
        "clarification_row": "FFE5B4",
    }
    merged = {**defaults, **(styling.get("colors") or {})}
    return merged


def _argb_hex(color: str) -> str:
    token = str(color).lstrip("#").upper()
    if len(token) == 8:
        return token
    return f"FF{token}"


def _solid_fill(color: str) -> PatternFill:
    return PatternFill(patternType="solid", fgColor=_argb_hex(color))


def _make_font(
    styling: dict[str, Any],
    *,
    size: float | None = None,
    bold: bool = False,
    color: str | None = None,
) -> Font:
    family = str(styling.get("font_family") or "Aptos Narrow")
    body = float(styling.get("body_font_size") or 12)
    kwargs: dict[str, Any] = {"name": family, "bold": bold, "size": size if size is not None else body}
    if color:
        kwargs["color"] = _argb_hex(color)
    return Font(**kwargs)


def _sheet_style(styling: dict[str, Any], sheet_key: str) -> dict[str, Any]:
    sheets = styling.get("sheets") or {}
    return dict(sheets.get(sheet_key) or {})


def _column_widths_for_sheet(styling: dict[str, Any], sheet_key: str, cols: list[str]) -> list[float | None]:
    sheet = _sheet_style(styling, sheet_key)
    by_header = sheet.get("column_widths_by_header") or {}
    default_w = sheet.get("default_column_width")
    out: list[float | None] = []
    for h in cols:
        if h in by_header:
            out.append(float(by_header[h]))
        elif default_w is not None:
            out.append(float(default_w))
        else:
            out.append(None)
    return out


def _merge_title(
    ws: Worksheet,
    row: int,
    col_count: int,
    text: str,
    styling: dict[str, Any],
    *,
    font_size: float,
    bold: bool = True,
    subtitle: bool = False,
) -> None:
    colors = _style_colors(styling)
    band_align = dict(styling.get("title_band_alignment") or {})
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=col_count)
    cell = ws.cell(row, 1, text)
    cell.font = _make_font(styling, size=font_size, bold=bold, color=colors["on_dark"])
    cell.fill = _solid_fill(colors["title_band"])
    cell.alignment = Alignment(
        wrap_text=bool(band_align.get("wrap_text", False)),
        vertical=str(band_align.get("vertical") or "center"),
    )
    if not subtitle and styling.get("title_row_height"):
        ws.row_dimensions[row].height = float(styling["title_row_height"])


def _chars_per_line(col_width: float) -> int:
    return max(8, int(col_width * 1.1))


def _wrapped_line_count(text: str, col_width: float) -> int:
    if not text.strip():
        return 1
    lines = 0
    for para in text.split("\n"):
        para = para.strip()
        if not para:
            lines += 1
            continue
        cpl = _chars_per_line(col_width)
        lines += max(1, (len(para) + cpl - 1) // cpl)
    return max(1, lines)


def _set_auto_data_row_height(
    ws: Worksheet,
    row: int,
    wrap_col_indexes: list[int],
    styling: dict[str, Any],
    sheet_key: str,
) -> None:
    sheet = _sheet_style(styling, sheet_key)
    fixed = sheet.get("data_row_height")
    if isinstance(fixed, (int, float)):
        ws.row_dimensions[row].height = float(fixed)
        return
    spec = sheet.get("auto_row_height") or {}
    if not spec:
        return
    min_h = float(spec.get("min", 51))
    max_h = float(spec.get("max", 119))
    line_h = float(spec.get("line_height", 17))
    max_lines = 1
    for c in wrap_col_indexes:
        width = ws.column_dimensions[get_column_letter(c)].width
        if width is None:
            width = 12.0
        max_lines = max(max_lines, _wrapped_line_count(str(ws.cell(row, c).value or ""), float(width)))
    ws.row_dimensions[row].height = min(max_h, max(min_h, max_lines * line_h))


def _apply_body_font_to_row(
    ws: Worksheet,
    row: int,
    col_count: int,
    styling: dict[str, Any],
) -> None:
    body = float(styling.get("body_font_size") or 12)
    for c in range(1, col_count + 1):
        cell = ws.cell(row, c)
        if cell.font is None or cell.font.name in (None, "Calibri"):
            cell.font = _make_font(styling, size=body, bold=False)


def _attach_excel_table(
    ws: Worksheet,
    styling: dict[str, Any],
    sheet_key: str,
    header_row: int,
    col_count: int,
    last_data_row: int,
) -> None:
    if Table is None or TableStyleInfo is None:
        return
    if last_data_row < header_row:
        return
    sheet = _sheet_style(styling, sheet_key)
    spec = dict(sheet.get("excel_table") or {})
    if spec.get("enabled") is False:
        return
    ref = f"A{header_row}:{get_column_letter(col_count)}{last_data_row}"
    display = str(spec.get("display_name") or spec.get("name") or f"Msd{sheet_key.title()}")
    tab = Table(displayName=display, ref=ref)
    tab.name = str(spec.get("name") or display)
    tab.tableStyleInfo = TableStyleInfo(
        name=str(spec.get("style") or "TableStyleMedium2"),
        showFirstColumn=bool(spec.get("show_first_column", False)),
        showLastColumn=bool(spec.get("show_last_column", False)),
        showRowStripes=bool(spec.get("show_row_stripes", True)),
        showColumnStripes=bool(spec.get("show_column_stripes", False)),
    )
    ws.add_table(tab)


def _write_table_header_row(
    ws: Worksheet,
    row: int,
    cols: list[str],
    styling: dict[str, Any],
    sheet_key: str,
) -> None:
    colors = _style_colors(styling)
    sheet = _sheet_style(styling, sheet_key)
    header_spec = dict(sheet.get("table_header") or {})
    mode = str(header_spec.get("mode") or "branded")
    body = float(styling.get("body_font_size") or 12)
    for i, name in enumerate(cols, start=1):
        cell = ws.cell(row, i, name)
        if mode == "plain":
            cell.font = _make_font(styling, size=body, bold=bool(header_spec.get("bold", False)))
            cell.alignment = Alignment(
                wrap_text=bool(header_spec.get("wrap_text", False)),
                vertical=str(header_spec.get("vertical") or "top"),
            )
        else:
            cell.font = _make_font(
                styling,
                size=float(header_spec.get("font_size") or body),
                bold=True,
                color=colors["on_dark"],
            )
            cell.fill = _solid_fill(colors["table_header"])
            cell.alignment = Alignment(
                wrap_text=bool(header_spec.get("wrap_text", False)),
                vertical=str(header_spec.get("vertical") or "center"),
            )


def _apply_data_row_style(
    ws: Worksheet,
    row: int,
    col_count: int,
    styling: dict[str, Any],
    wrap_col_indexes: list[int],
) -> None:
    body = float(styling.get("body_font_size") or 12)
    wrap_set = set(wrap_col_indexes)
    for c in range(1, col_count + 1):
        cell = ws.cell(row, c)
        cell.font = _make_font(styling, size=body, bold=False)
        cell.alignment = Alignment(
            wrap_text=c in wrap_set,
            vertical="top",
        )


def _paint_cells(ws: Worksheet, row: int, col_start: int, col_end: int, fill: PatternFill) -> None:
    for c in range(col_start, col_end + 1):
        ws.cell(row, c).fill = fill


def _style_metrics_block(
    ws: Worksheet,
    styling: dict[str, Any],
    header_row: int,
    data_start: int,
    row_count: int,
    col_start: int,
    header_cols: int,
    data_cols: int,
    *,
    design_basis_span: int = 0,
) -> None:
    colors = _style_colors(styling)
    header_fill = _solid_fill(colors["metrics_header"])
    data_fill = _solid_fill(colors["metrics_row"])
    basis_fill = _solid_fill(colors["design_basis_row"])
    body = float(styling.get("body_font_size") or 12)
    header_span = design_basis_span if design_basis_span else header_cols
    _paint_cells(ws, header_row, col_start, col_start + header_span - 1, header_fill)
    for c in range(col_start, col_start + header_span):
        cell = ws.cell(header_row, c)
        cell.font = _make_font(styling, size=body, bold=True, color=colors["on_dark"])
    metrics_header_h = styling.get("metrics_header_row_height")
    if metrics_header_h is not None:
        ws.row_dimensions[header_row].height = float(metrics_header_h)
    value_size = float(styling.get("metrics_value_font_size") or body)
    value_bold = bool(styling.get("metrics_value_bold", False))
    for r_i in range(row_count):
        r = data_start + r_i
        row_fill = basis_fill if design_basis_span else data_fill
        span_end = col_start + (design_basis_span or data_cols) - 1
        _paint_cells(ws, r, col_start, span_end, row_fill)
        for c in range(col_start, col_start + data_cols):
            cell = ws.cell(r, c)
            is_value = c == col_start + 1 and data_cols >= 2 and not design_basis_span
            if design_basis_span and c > col_start:
                cell.font = _make_font(styling, size=body, bold=False)
                cell.alignment = Alignment(wrap_text=True, vertical="top")
            elif is_value:
                cell.font = _make_font(styling, size=value_size, bold=value_bold)
                cell.alignment = Alignment(vertical="top")
            else:
                cell.font = _make_font(styling, size=body, bold=False)
                cell.alignment = Alignment(vertical="top")
        for c in range(col_start, span_end + 1):
            if ws.cell(r, c).font is None or ws.cell(r, c).font.name in (None, "Calibri"):
                ws.cell(r, c).font = _make_font(styling, size=body, bold=False)


def denormalize_register_rows(rulebook: dict[str, Any], cases: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Expand case objects (role keys) into one register row dict per step (header keys)."""
    cols = headers(rulebook, "register")
    roles = rulebook["columns"]["register"]["roles"]
    status_default = rulebook["status_field"]["generation_default"]
    exec_at_gen = rulebook.get("execution_columns", {}).get("at_generation", {})
    out: list[dict[str, str]] = []
    for case in cases:
        steps = case.get("steps") or []
        last_index = len(steps) - 1
        for index, step in enumerate(steps):
            row = blank_row(cols)
            for role_name, header in roles.items():
                if role_name in ("actual_result", "defect_id", "comments"):
                    continue
                if role_name in step:
                    row[header] = cell_str(step.get(role_name))
                elif role_name in case:
                    row[header] = cell_str(case.get(role_name))
            if exec_at_gen.get("actual_result") == "empty":
                row[roles["actual_result"]] = ""
            if exec_at_gen.get("defect_id") == "empty":
                row[roles["defect_id"]] = ""
            gap = cell_str(case.get("playwright_gap") or "")
            if gap and index == last_index:
                row[roles["comments"]] = gap
            elif exec_at_gen.get("comments") == "empty":
                row[roles["comments"]] = ""
            status_mode = exec_at_gen.get("status", "generation_default")
            if status_mode == "generation_default":
                row[roles["status"]] = status_default
            elif status_mode != "empty":
                row[roles["status"]] = cell_str(case.get("status") or status_default)
            out.append(row)
    return [{key: repair_mojibake(str(value)) if isinstance(value, str) else value for key, value in item.items()} for item in out]


_STEP_BAND = re.compile(r"^(TS)(\d{2})$")


def parse_step_band(value: str) -> tuple[str, int] | None:
    match = _STEP_BAND.match(cell_str(value))
    if not match:
        return None
    return match.group(1), int(match.group(2))


def is_test_step(value: str) -> bool:
    parsed = parse_step_band(value)
    return parsed is not None and parsed[0] == "TS"


def join_business_sentences(sentences: list[str]) -> str:
    """One paragraph. Drop a later sentence that repeats the previous one."""
    kept: list[str] = []
    for raw in sentences:
        text = re.sub(r"\s+", " ", (raw or "").strip())
        if not text:
            continue
        if kept and kept[-1].rstrip(".").lower() == text.rstrip(".").lower():
            continue
        kept.append(text if text.endswith(".") else text + ".")
    return " ".join(kept)


def coverage_rows_from_cases(rulebook: dict[str, Any], cases: list[dict[str, Any]]) -> list[dict[str, str]]:
    cols = headers(rulebook, "coverage")
    roles = rulebook["columns"]["coverage"]["roles"]
    reg_roles = rulebook["columns"]["register"]["roles"]
    sep = rulebook.get("application_isv", {}).get("composite_separator") or " / "
    critical_token = "Critical"
    register = denormalize_register_rows(rulebook, cases)

    by_scenario: dict[str, list[dict[str, str]]] = defaultdict(list)
    case_by_id = {cell_str(c.get("test_case_id")): c for c in cases}
    for row in register:
        by_scenario[cell_str(row[reg_roles["scenario_id"]])].append(row)

    polarity_re = test_case_id_re(rulebook)
    out: list[dict[str, str]] = []
    for scen in sorted(by_scenario, key=lambda x: int(x) if str(x).isdigit() else str(x)):
        rows = by_scenario[scen]
        first = rows[0]
        ids = []
        for r in rows:
            cid = cell_str(r[reg_roles["test_case_id"]])
            if cid not in ids:
                ids.append(cid)
        positives: list[str] = []
        exceptions: list[str] = []
        for cid in ids:
            m = polarity_re.match(cid)
            if not m:
                continue
            if m.group(2) == rulebook["id_patterns"]["test_case_id"]["polarity"]["positive"]:
                positives.append(cid)
            else:
                exceptions.append(cid)
        id_sep = (
            ((rulebook.get("generation") or {}).get("coverage_row") or {}).get("id_list_separator")
            or ", "
        )
        positive = id_sep.join(positives)
        exception = id_sep.join(exceptions)
        apps = join_unique([r[reg_roles["application_isv"]] for r in rows], sep)
        ts_rows = [r for r in rows if is_test_step(r.get(reg_roles["step_number"], ""))]
        crit = sum(1 for r in ts_rows if cell_str(r[reg_roles["priority"]]) == critical_token)
        sample = case_by_id.get(positives[0] if positives else "") or case_by_id.get(
            exceptions[0] if exceptions else ""
        ) or {}
        row = blank_row(cols)
        row[roles["scenario_id"]] = scen
        row[roles["business_process"]] = cell_str(first[reg_roles["business_process"]])
        row[roles["positive_case_id"]] = positive
        row[roles["exception_case_id"]] = exception
        row[roles["detailed_step_count"]] = str(len(ts_rows))
        row[roles["critical_step_count"]] = str(crit)
        row[roles["primary_systems"]] = apps
        row[roles["coverage_focus"]] = cell_str(sample.get("coverage_focus"))
        out.append(row)
    return out


def isv_rows_from_register(rulebook: dict[str, Any], register_rows: list[dict[str, str]]) -> list[dict[str, str]]:
    cols = headers(rulebook, "isv_lookup")
    roles = rulebook["columns"]["isv_lookup"]["roles"]
    reg = rulebook["columns"]["register"]["roles"]
    sep = rulebook.get("application_isv", {}).get("composite_separator") or " / "
    owners: dict[str, Counter[str]] = defaultdict(Counter)
    for row in register_rows:
        app = cell_str(row.get(reg["application_isv"]))
        owner = cell_str(row.get(reg["step_owner"]))
        for token in [p.strip() for p in app.split(sep) if p.strip()]:
            if owner:
                owners[token][owner] += 1
            else:
                owners[token]  # ensure key
    out: list[dict[str, str]] = []
    for token in sorted(owners):
        row = blank_row(cols)
        row[roles["application"]] = token
        majority = owners[token].most_common(1)
        row[roles["typical_owner"]] = majority[0][0] if majority else ""
        out.append(row)
    return out


def metric_value(formula: str, register_rows: list[dict[str, str]], rulebook: dict[str, Any], status_value: str = "") -> int:
    roles = rulebook["columns"]["register"]["roles"]
    if formula == "distinct_scenario_id":
        return len({cell_str(r[roles["scenario_id"]]) for r in register_rows if cell_str(r[roles["scenario_id"]])})
    if formula == "distinct_test_case_id":
        return len({cell_str(r[roles["test_case_id"]]) for r in register_rows if cell_str(r[roles["test_case_id"]])})
    if formula == "count_register_rows":
        return sum(1 for r in register_rows if is_test_step(r.get(roles["step_number"], "")))
    if formula == "count_status":
        return sum(1 for r in register_rows if cell_str(r[roles["status"]]) == status_value)
    raise ValueError(f"unknown metric formula: {formula}")


def _resolve_text_ref(rulebook: dict[str, Any], ref: str) -> str:
    cur: Any = rulebook
    for part in ref.split("."):
        cur = cur[part]
    return str(cur)


def ac_title_re(rulebook: dict[str, Any]) -> re.Pattern[str]:
    raw = ((rulebook.get("id_patterns") or {}).get("ac_case") or {}).get("regex") or r"^.+ AC(\d+)\.(\d+) — .+$"
    return re.compile(raw)


def format_ac_title(
    story_key: str,
    criterion_index: int,
    branch_index: int,
    outcome: str,
    *,
    prefix: str | None = None,
) -> str:
    """Public title: {story id}-AC{n} — Verify: {one outcome}."""
    _ = branch_index
    tag = (prefix or f"AC{int(criterion_index)}").strip()
    outcome_text = re.sub(r"\s+", " ", (outcome or "").strip())
    outcome_text = re.sub(r"(?i)^verify:?\s*", "", outcome_text).strip()
    if not outcome_text:
        outcome_text = "the stated outcome"
    return f"{story_key}-{tag} — Verify: {outcome_text}"


def format_trace_token(story_key: str, criterion_index: int, branch_index: int) -> str:
    return f"{story_key} AC{int(criterion_index)}.{int(branch_index)}"


def story_key_for(case: dict[str, Any]) -> str:
    story_id = cell_str(case.get("user_story_id"))
    if story_id:
        return story_id
    try:
        scenario = int(case.get("scenario_id") or 0)
    except (TypeError, ValueError):
        scenario = 0
    return f"S{scenario:02d}" if scenario else "S00"


def _step_text(step: dict[str, Any], *keys: str) -> str:
    for key in keys:
        text = cell_str(step.get(key))
        if text:
            return text
    return ""


def trace_token_for(case: dict[str, Any]) -> str:
    explicit = cell_str(case.get("trace_token"))
    if explicit:
        return explicit
    case_id = cell_str(case.get("test_case_id"))
    if re.search(r"\bAC\d+\.\d+\b", case_id):
        return case_id
    return ""


def priority_word(category: str) -> str:
    text = cell_str(category)
    if text.startswith("P1"):
        return "High"
    if text.startswith("P3"):
        return "Low"
    return "Medium"


def default_test_category(case: dict[str, Any]) -> str:
    explicit = cell_str(case.get("test_category"))
    if explicit:
        return explicit
    tag = cell_str(case.get("source_tag")).upper()
    path = cell_str(case.get("path_type")).lower()
    if tag in {"DD", "N/A"} or path in {"edge", "negative"}:
        return "Edge Case / Recommendation"
    return "Core (AC-Mandated)"


def default_priority_category(case: dict[str, Any]) -> str:
    explicit = cell_str(case.get("priority_category"))
    if explicit:
        return explicit
    tag = cell_str(case.get("source_tag")).upper()
    path = cell_str(case.get("path_type")).lower()
    title = cell_str(case.get("test_case_title") or case.get("title")).lower()
    if "owner" in title:
        return "P3 (Low)"
    if tag in {"DD", "N/A"} or path in {"edge", "negative"}:
        return "P2 (Medium)"
    return "P1 (High)"


BLOCKED_EXECUTION_STATUS = "Blocked - Pending Clarification"


def execution_status_for(case: dict[str, Any]) -> str:
    explicit = cell_str(case.get("execution_status"))
    if explicit:
        return explicit
    if case.get("blocked") is True:
        return BLOCKED_EXECUTION_STATUS
    return "Not Executed"


_PENDING_STATUS = re.compile(
    r"Execution Status:\s*(?:Blocked|Pending)\b[^|]*",
    re.I,
)
_MOJIBAKE_HINT = re.compile("[\u00c2\u00c3\u00e2][\u0080-\u00bf\u0152\u0153\u0160\u0161\u0178\u017d\u017e\u0192\u02c6\u02dc\u2013-\u203a\u20ac\u2122]")


def repair_mojibake(text: str) -> str:
    """Undo UTF-8 text that was decoded as Windows-1252 (for example an em dash shown as a-circumflex plus euro sign)."""
    if not text or not _MOJIBAKE_HINT.search(text):
        return text
    for _ in range(2):
        try:
            fixed = text.encode("cp1252").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            break
        if fixed == text:
            break
        text = fixed
        if not _MOJIBAKE_HINT.search(text):
            break
    return text


def case_is_pending(case: dict[str, Any]) -> bool:
    """A case the operator must still settle: blocked shell or any Pending execution status."""
    if case.get("blocked") is True:
        return True
    status = cell_str(case.get("execution_status"))
    if re.match(r"(?i)\s*(blocked|pending)", status):
        return True
    return _PENDING_STATUS.search(cell_str(case.get("description"))) is not None


def description_is_pending(description: str) -> bool:
    return _PENDING_STATUS.search(description or "") is not None


def public_case_id(case: dict[str, Any], sequence: int) -> str:
    explicit = cell_str(case.get("public_case_id"))
    if explicit:
        return explicit
    return f"TC-{story_key_for(case)}-{sequence:03d}"


def requirement_label(case: dict[str, Any]) -> str:
    explicit = cell_str(case.get("requirement"))
    if explicit:
        return explicit
    ac_ids = case.get("ac_ids") or []
    if isinstance(ac_ids, str):
        ac_ids = [ac_ids]
    labels = [cell_str(item) for item in ac_ids if cell_str(item)]
    if labels:
        return ", ".join(labels)
    tag = cell_str(case.get("source_tag")).upper()
    if tag == "N/A":
        return "Not referenced in this story's acceptance criteria"
    if tag == "DD":
        return "Business Data Dictionary"
    return "Not referenced"


def compose_case_description(case: dict[str, Any], sequence: int = 1) -> str:
    explicit = cell_str(case.get("description"))
    if explicit and "Test Case ID:" in explicit and "Execution Status:" in explicit:
        return explicit
    story_id = story_key_for(case)
    story_title = cell_str(case.get("source_story_title") or case.get("business_process"))
    overall = cell_str(case.get("overall_expected") or case.get("test_case_description")) or "Not stated in the source."
    comments = cell_str(case.get("comments"))
    query = cell_str(case.get("query_id"))
    if query and query not in comments:
        comments = f"{comments} See {query}.".strip()
    parts = [
        f"User Story: {story_id} — {story_title}".strip(),
        f"Test Case ID: {public_case_id(case, sequence)}",
        f"Requirement: {requirement_label(case)}",
        f"Priority: {priority_word(default_priority_category(case))}",
        f"Overall Expected Result: {overall}",
        f"Execution Status: {execution_status_for(case)}",
    ]
    if comments:
        parts.append(f"Comments: {comments}")
    return " | ".join(parts)


def pretest_headings(rulebook: dict[str, Any]) -> list[str]:
    raw = (
        ((rulebook.get("generation") or {}).get("precondition_step_coherence") or {}).get("headings")
        or []
    )
    return [str(item) for item in raw if str(item).strip()]


_TESTER_DATA_LINE = re.compile(
    r"(?i)^(.+?)\s*=\s*.+?\(tester data, not a story fact\)\s*$"
)


def as_test_data_approach(section: str) -> str:
    """List a field the tester must supply. Keep a stated value, a synthetic record, and a confirmed length."""
    kept: list[str] = []
    fields: list[str] = []
    for raw in (section or "").splitlines():
        line = raw.strip()
        if not line:
            continue
        match = _TESTER_DATA_LINE.match(line)
        if match:
            label = match.group(1).strip()
            if label and label not in fields:
                fields.append(label)
            continue
        kept.append(line)
    if fields:
        kept.append("Unique " + "; ".join(fields) + ".")
    return "\n".join(kept).strip()


def _approach_in_pretest(text: str) -> str:
    match = re.search(
        r"(?is)((?:2\)\s*)?test data:\s*)(.*?)(?=\n\s*(?:3\)\s*)?security roles?:|$)",
        text,
    )
    if not match:
        return text
    body = as_test_data_approach(match.group(2).strip()) or "Not stated in the source."
    return text[: match.start(2)] + body + text[match.end(2) :]


def ensure_pretest_headings(case: dict[str, Any], rulebook: dict[str, Any]) -> str:
    """Three numbered parts. Part 2 is the test-data approach, not a dummy value."""
    headings = pretest_headings(rulebook)
    raw = cell_str(case.get("pretest_setup") or case.get("preconditions"))
    if headings and all(heading.lower() in raw.lower() for heading in headings):
        return _approach_in_pretest(raw)
    absent = cell_str(
        ((rulebook.get("generation") or {}).get("precondition_step_coherence") or {}).get("absent_sentence")
    ) or "Not stated in the source."
    setup = raw
    test_data = as_test_data_approach(cell_str(case.get("test_data")))
    roles = cell_str(case.get("security_roles"))
    feature = cell_str(case.get("feature_enablement"))
    environment = re.search(r"(?is)environment:\s*(.*?)(?:\n\s*feature enablement|\n\s*test data:|$)", raw)
    if environment:
        setup = environment.group(1).strip()
    data_match = re.search(r"(?is)test data:\s*(.*?)(?:\n\s*security roles?:|$)", raw)
    if data_match and not test_data:
        test_data = as_test_data_approach(data_match.group(1).strip())
    role_match = re.search(r"(?is)security roles?:\s*(.*)$", raw)
    if role_match and not roles:
        roles = role_match.group(1).strip()
    if feature:
        setup = f"{setup} {feature}".strip()
    return _approach_in_pretest(
        f"1) Pretest Setup: {setup or absent}\n"
        f"2) Test Data: {test_data or absent}\n"
        f"3) Security Role: {roles or absent}"
    )


def denormalize_import_rows(rulebook: dict[str, Any], cases: list[dict[str, Any]]) -> list[dict[str, str]]:
    """One header row per case, then step rows. Case fields are not repeated."""
    cols = headers(rulebook, "ado_import")
    roles = rulebook["columns"]["ado_import"]["roles"]
    cfg = sheet_cfg(rulebook, "ado_import")
    work_item_type = str(cfg.get("work_item_type") or "Test Case")
    state_default = str(cfg.get("state_default") or "Design")
    out: list[dict[str, str]] = []
    sequence_by_story: dict[str, int] = {}
    for case in cases:
        story_key = story_key_for(case)
        sequence_by_story[story_key] = sequence_by_story.get(story_key, 0) + 1
        sequence = sequence_by_story[story_key]
        header = blank_row(cols)
        title = cell_str(case.get("test_case_title") or case.get("title"))
        header[roles["title"]] = title
        header[roles["work_item_type"]] = work_item_type
        header[roles["state"]] = state_default
        header[roles["area_path"]] = cell_str(case.get("area_path"))
        header[roles["test_category"]] = default_test_category(case)
        header[roles["priority_category"]] = default_priority_category(case)
        header[roles["pretest_setup"]] = ensure_pretest_headings(case, rulebook)
        header[roles["description"]] = compose_case_description(case, sequence)
        if case_is_pending(case) and not description_is_pending(header[roles["description"]]):
            header[roles["description"]] = (
                f"{header[roles['description']]} | Execution Status: {BLOCKED_EXECUTION_STATUS}"
            )
        out.append(header)
        steps = case.get("steps") or []
        for index, step in enumerate(steps, start=1):
            row = blank_row(cols)
            row[roles["test_step"]] = str(index)
            row[roles["step_action"]] = _step_text(step, "step_action", "detailed_test_step")
            row[roles["step_expected"]] = _step_text(step, "step_expected", "expected_result")
            out.append(row)
    return out


def session_phrases(rulebook: dict[str, Any]) -> list[str]:
    raw = (
        ((rulebook.get("generation") or {}).get("precondition_step_coherence") or {}).get("session_phrases")
        or []
    )
    return [str(item).strip().lower() for item in raw if str(item).strip()]


_ROLE_SIGN_IN = re.compile(
    r"\b(?:sign|log)\s+in\s+as\s+([A-Za-z][A-Za-z ]*?)(?=\s+and\b|[.,;\n]|$)",
    re.I,
)


def _sign_in_roles(text: str) -> list[str]:
    return [match.group(1).strip().lower() for match in _ROLE_SIGN_IN.finditer(text or "")]


def repeated_session_phrase(pretest: str, action: str, rulebook: dict[str, Any]) -> str:
    """Return a session phrase repeated in a step, unless the step signs in as a new role."""
    setup = cell_str(pretest).lower()
    step = cell_str(action).lower()
    if not setup or not step:
        return ""
    step_roles = _sign_in_roles(action)
    setup_roles = _sign_in_roles(pretest)
    for phrase in session_phrases(rulebook):
        if phrase in setup and phrase in step:
            if step_roles and any(role not in setup_roles for role in step_roles):
                continue
            return phrase
    return ""


def _package_groups(
    cases: list[dict[str, Any]],
    gaps: list[dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    groups: dict[str, dict[str, Any]] = {}
    for case in cases:
        key = story_key_for(case)
        bucket = groups.setdefault(
            key,
            {
                "title": "",
                "story_class": "",
                "cases": [],
                "gaps": [],
            },
        )
        bucket["cases"].append(case)
        title = cell_str(case.get("source_story_title") or case.get("business_process"))
        if title:
            bucket["title"] = title
        story_class = cell_str(case.get("story_class"))
        if story_class:
            bucket["story_class"] = story_class
    for gap in gaps:
        key = cell_str(gap.get("user_story_id")) or "unassigned"
        bucket = groups.setdefault(
            key,
            {"title": "", "story_class": "", "cases": [], "gaps": []},
        )
        bucket["gaps"].append(gap)
    return groups


def _coverage_summary(cases: list[dict[str, Any]], gaps: list[dict[str, Any]]) -> str:
    parts: list[str] = []
    for slot in ("Happy", "Conditional", "Negative", "Edge", "Integration"):
        case_ids = [
            cell_str(case.get("test_case_id") or case.get("test_case_title"))
            for case in cases
            if cell_str(case.get("path_type")) == slot
        ]
        gap_ids = [
            cell_str(gap.get("gap_id"))
            for gap in gaps
            if cell_str(gap.get("path_type")) == slot and cell_str(gap.get("gap_id"))
        ]
        shown = ", ".join(item for item in case_ids + gap_ids if item)
        parts.append(f"{slot}: {shown or 'none'}")
    return "; ".join(parts)


def _success_criteria(cases: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    for case in cases:
        if cell_str(case.get("path_type")).lower() not in {"", "happy"}:
            continue
        for step in case.get("steps") or []:
            if not isinstance(step, dict):
                continue
            text = _step_text(step, "step_expected", "expected_result")
            if text and text not in lines:
                lines.append(text)
    return " ".join(lines) if lines else "Not stated in the source."


def _matrix_cell(cases: list[dict[str, Any]], gaps: list[dict[str, Any]], slot: str) -> str:
    ids = [
        cell_str(case.get("test_case_id") or case.get("test_case_title"))
        for case in cases
        if cell_str(case.get("path_type")) == slot
    ]
    if any(ids):
        return ", ".join(item for item in ids if item)
    gap_ids = [
        cell_str(gap.get("gap_id"))
        for gap in gaps
        if cell_str(gap.get("path_type")) == slot
    ]
    return ", ".join(item for item in gap_ids if item)


def classification_rows(
    rulebook: dict[str, Any],
    cases: list[dict[str, Any]],
    gaps: list[dict[str, Any]],
) -> list[dict[str, str]]:
    cols = headers(rulebook, "story_classification")
    roles = rulebook["columns"]["story_classification"]["roles"]
    rows: list[dict[str, str]] = []
    for key, bucket in _package_groups(cases, gaps).items():
        row = blank_row(cols)
        row[roles["user_story_id"]] = key
        row[roles["story_title"]] = bucket["title"]
        row[roles["story_type"]] = bucket["story_class"]
        row[roles["coverage_summary"]] = _coverage_summary(bucket["cases"], bucket["gaps"])
        row[roles["success_criteria"]] = _success_criteria(bucket["cases"])
        rows.append(row)
    return rows


def gap_rows(rulebook: dict[str, Any], gaps: list[dict[str, Any]]) -> list[dict[str, str]]:
    cols = headers(rulebook, "requirement_gaps")
    roles = rulebook["columns"]["requirement_gaps"]["roles"]
    rows: list[dict[str, str]] = []
    for gap in gaps:
        row = blank_row(cols)
        for role_name, header in roles.items():
            row[header] = cell_str(gap.get(role_name if role_name != "path_type" else "path_type"))
        rows.append(row)
    return rows


def clarification_rows(rulebook: dict[str, Any], gaps: list[dict[str, Any]]) -> list[dict[str, str]]:
    cols = headers(rulebook, "scope_clarifications")
    roles = rulebook["columns"]["scope_clarifications"]["roles"]
    rows: list[dict[str, str]] = []
    for gap in gaps:
        row = blank_row(cols)
        row[roles["gap_id"]] = cell_str(gap.get("gap_id"))
        row[roles["user_story_id"]] = cell_str(gap.get("user_story_id"))
        row[roles["question"]] = cell_str(gap.get("question") or gap.get("information_required"))
        rows.append(row)
    return rows


def matrix_rows(
    rulebook: dict[str, Any],
    cases: list[dict[str, Any]],
    gaps: list[dict[str, Any]],
) -> list[dict[str, str]]:
    cols = headers(rulebook, "coverage_matrix")
    roles = rulebook["columns"]["coverage_matrix"]["roles"]
    rows: list[dict[str, str]] = []
    slot_roles = {
        "Happy": "happy",
        "Conditional": "conditional",
        "Negative": "negative",
        "Edge": "edge",
        "Integration": "integration",
    }
    for key, bucket in _package_groups(cases, gaps).items():
        row = blank_row(cols)
        row[roles["user_story_id"]] = key
        row[roles["story_title"]] = bucket["title"]
        row[roles["story_type"]] = bucket["story_class"]
        for slot, role_name in slot_roles.items():
            row[roles[role_name]] = _matrix_cell(bucket["cases"], bucket["gaps"], slot)
        rows.append(row)
    return rows


def write_workbook(
    path: Path,
    rulebook: dict[str, Any],
    cases: list[dict[str, Any]],
    *,
    project: str | None = None,
    also_csv: Path | None = None,
    package: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Write the public Test Cases sheet. Gap rows stay in the JSON registers."""
    _require_openpyxl()
    styling = _styling(rulebook)
    import_rows = denormalize_import_rows(rulebook, cases)
    gaps = []
    if isinstance(package, dict) and isinstance(package.get("gaps"), list):
        gaps = [gap for gap in package["gaps"] if isinstance(gap, dict)]
    _ = project

    wb = Workbook()
    _write_import_sheet(wb, rulebook, styling, import_rows)
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)

    if also_csv is not None:
        write_register_csv(also_csv, headers(rulebook, "ado_import"), import_rows)

    story_keys = {story_key_for(case) for case in cases}
    return {
        "xlsx": str(path),
        "import_rows": len(import_rows),
        "cases": len(cases),
        "scenarios": len(story_keys),
        "gaps": len(gaps),
    }


def _write_plain_sheet(
    wb: Workbook,
    rulebook: dict[str, Any],
    styling: dict[str, Any],
    sheet_key: str,
    rows: list[dict[str, str]],
) -> None:
    cfg = sheet_cfg(rulebook, sheet_key)
    cols = headers(rulebook, sheet_key)
    ws = wb.create_sheet(str(cfg["name"]))
    header_row = int(cfg.get("header_row") or 1)
    _write_table_header_row(ws, header_row, cols, styling, sheet_key)
    wrap_idx = list(range(1, len(cols) + 1))
    for index, name in enumerate(cols, start=1):
        ws.column_dimensions[get_column_letter(index)].width = 28 if index > 1 else 22
    start = int(cfg.get("data_start_row") or 2)
    for offset, row in enumerate(rows):
        excel_row = start + offset
        for column, name in enumerate(cols, start=1):
            ws.cell(excel_row, column, row.get(name, ""))
        _apply_data_row_style(ws, excel_row, len(cols), styling, wrap_idx)
    if cfg.get("freeze_panes"):
        ws.freeze_panes = cfg["freeze_panes"]


def _write_import_sheet(
    wb: Workbook,
    rulebook: dict[str, Any],
    styling: dict[str, Any],
    import_rows: list[dict[str, str]],
) -> None:
    cfg = sheet_cfg(rulebook, "ado_import")
    cols = headers(rulebook, "ado_import")
    ws = wb.active
    ws.title = str(cfg["name"])
    n = len(cols)
    header_row = int(cfg.get("header_row") or 1)
    _write_table_header_row(ws, header_row, cols, styling, "ado_import")
    wrap_headers = {
        "Step Action",
        "Step Expected",
        "PreTest Setup / Test Data / Security Role",
        "Description",
        "Title",
        "Test Category",
        "Priority Category (P1/P2/P3)",
    }
    wrap_idx = [i for i, name in enumerate(cols, start=1) if name in wrap_headers]
    widths = {
        "ID": 12,
        "Work Item Type": 16,
        "Title": 55,
        "Test Step": 12,
        "Step Action": 48,
        "Step Expected": 42,
        "Area Path": 28,
        "Assigned To": 18,
        "State": 12,
        "Test Category": 28,
        "Priority Category (P1/P2/P3)": 24,
        "PreTest Setup / Test Data / Security Role": 42,
        "Description": 55,
    }
    for index, name in enumerate(cols, start=1):
        ws.column_dimensions[get_column_letter(index)].width = widths.get(name, 18)
    start = int(cfg.get("data_start_row") or 2)
    roles = rulebook["columns"]["ado_import"]["roles"]
    title_key = str(roles["title"])
    description_key = str(roles["description"])
    clarification_fill = _solid_fill(_style_colors(styling)["clarification_row"])
    highlight = False
    for offset, row in enumerate(import_rows):
        excel_row = start + offset
        title = str(row.get(title_key) or "")
        description = str(row.get(description_key) or "")
        if title or description:
            highlight = description_is_pending(description)
        for column, name in enumerate(cols, start=1):
            ws.cell(excel_row, column, row.get(name, ""))
        _apply_data_row_style(ws, excel_row, n, styling, wrap_idx)
        if highlight:
            _paint_cells(ws, excel_row, 1, n, clarification_fill)
        _set_auto_data_row_height(ws, excel_row, wrap_idx, styling, "ado_import")
    if cfg.get("freeze_panes"):
        ws.freeze_panes = cfg["freeze_panes"]


def _write_coverage_sheet(
    wb: Workbook,
    rulebook: dict[str, Any],
    styling: dict[str, Any],
    cov_rows: list[dict[str, str]],
    register_rows: list[dict[str, str]],
    label: str,
    scenario_count: int,
) -> None:
    cfg = sheet_cfg(rulebook, "coverage")
    cols = headers(rulebook, "coverage")
    ws = wb.active
    ws.title = str(cfg["name"])
    n = len(cols)
    cov_sheet = _sheet_style(styling, "coverage")
    title_size = float(cov_sheet.get("title_font_size") or styling.get("title_font_size") or 18)
    subtitle_size = float(cov_sheet.get("subtitle_font_size") or 12)
    _merge_title(
        ws,
        int(cfg["title_row"]),
        n,
        str(cfg["title_template"]).format(project_label=label, scenario_count=scenario_count),
        styling,
        font_size=title_size,
        bold=True,
    )
    _merge_title(
        ws,
        int(cfg["subtitle_row"]),
        n,
        str(cfg["subtitle_template"]).format(project_label=label, scenario_count=scenario_count),
        styling,
        font_size=subtitle_size,
        bold=False,
        subtitle=True,
    )
    _write_metrics(ws, rulebook, styling, register_rows, sheet_width=n)
    header_row = int(cfg["table_header_row"])
    _write_table_header_row(ws, header_row, cols, styling, "coverage")
    cov_hdr_h = cov_sheet.get("table_header_row_height")
    if cov_hdr_h is not None:
        ws.row_dimensions[header_row].height = float(cov_hdr_h)
    wrap_headers = {role(rulebook, "coverage", r) for r in cov_sheet.get("wrap_roles", [])}
    wrap_idx = [i for i, h in enumerate(cols, start=1) if h in wrap_headers]
    for i, w in enumerate(_column_widths_for_sheet(styling, "coverage", cols), start=1):
        if w is not None:
            ws.column_dimensions[get_column_letter(i)].width = w
    start = int(cfg["data_start_row"])
    for i, row in enumerate(cov_rows):
        r = start + i
        for c, h in enumerate(cols, start=1):
            ws.cell(r, c, row.get(h, ""))
        _apply_data_row_style(ws, r, n, styling, wrap_idx)
        _set_auto_data_row_height(ws, r, wrap_idx or list(range(1, n + 1)), styling, "coverage")
    if cov_rows:
        _attach_excel_table(ws, styling, "coverage", header_row, n, start + len(cov_rows) - 1)
    if cfg.get("freeze_panes"):
        ws.freeze_panes = cfg["freeze_panes"]


def _write_metrics(
    ws: Worksheet,
    rulebook: dict[str, Any],
    styling: dict[str, Any],
    register_rows: list[dict[str, str]],
    *,
    sheet_width: int = 0,
) -> None:
    metrics = rulebook["metrics"]
    cfg = sheet_cfg(rulebook, "coverage")
    header_row = int(cfg["metrics_header_row"])
    data_start = int(cfg["metrics_data_start_row"])
    last_metric_row = header_row
    blocks: list[tuple[str, int, int, int]] = [
        ("coverage_block", 1, 2, 0),
        ("execution_block", 4, 2, 0),
        ("design_basis_block", 7, 2, 3),
    ]
    for block_key, col, data_cols, basis_span in blocks:
        block = metrics[block_key]
        headers_b = list(block["headers"])
        for i, h in enumerate(headers_b):
            ws.cell(header_row, col + i, h)
        row_count = len(block["rows"])
        for r_i, item in enumerate(block["rows"]):
            ws.cell(data_start + r_i, col, item["label"])
            formula = item.get("formula")
            if formula:
                ws.cell(
                    data_start + r_i,
                    col + 1,
                    metric_value(formula, register_rows, rulebook, item.get("status_value") or ""),
                )
            elif item.get("text_ref"):
                ws.cell(data_start + r_i, col + 1, _resolve_text_ref(rulebook, item["text_ref"]))
            elif item.get("text"):
                ws.cell(data_start + r_i, col + 1, item["text"])
        _style_metrics_block(
            ws,
            styling,
            header_row,
            data_start,
            row_count,
            col,
            len(headers_b),
            data_cols,
            design_basis_span=basis_span,
        )
        last_metric_row = max(last_metric_row, data_start + row_count - 1)
    if sheet_width > 0:
        for r in range(header_row, last_metric_row + 1):
            _apply_body_font_to_row(ws, r, sheet_width, styling)


def _write_register_sheet(
    wb: Workbook,
    rulebook: dict[str, Any],
    styling: dict[str, Any],
    register_rows: list[dict[str, str]],
    label: str,
    scenario_count: int,
) -> None:
    cfg = sheet_cfg(rulebook, "register")
    cols = headers(rulebook, "register")
    ws = wb.create_sheet(str(cfg["name"]))
    n = len(cols)
    reg_sheet = _sheet_style(styling, "register")
    title_size = float(reg_sheet.get("title_font_size") or styling.get("title_font_size") or 18)
    subtitle_size = float(reg_sheet.get("subtitle_font_size") or 10)
    _merge_title(
        ws,
        int(cfg["title_row"]),
        n,
        str(cfg["title_template"]).format(project_label=label, scenario_count=scenario_count),
        styling,
        font_size=title_size,
        bold=True,
    )
    _merge_title(
        ws,
        int(cfg["subtitle_row"]),
        n,
        str(cfg["subtitle_template"]).format(project_label=label, scenario_count=scenario_count),
        styling,
        font_size=subtitle_size,
        bold=False,
        subtitle=True,
    )
    subtitle_row = int(cfg["subtitle_row"])
    table_header_row = int(cfg["table_header_row"])
    for gap_row in range(subtitle_row + 1, table_header_row):
        _apply_body_font_to_row(ws, gap_row, n, styling)
    _write_table_header_row(ws, table_header_row, cols, styling, "register")
    wrap_headers = {role(rulebook, "register", r) for r in rulebook["columns"]["register"].get("wrap_roles", [])}
    wrap_idx = [i for i, h in enumerate(cols, start=1) if h in wrap_headers]
    for i, w in enumerate(_column_widths_for_sheet(styling, "register", cols), start=1):
        if w is not None:
            ws.column_dimensions[get_column_letter(i)].width = w
    start = int(cfg["data_start_row"])
    for i, row in enumerate(register_rows):
        r = start + i
        for c, h in enumerate(cols, start=1):
            ws.cell(r, c, row.get(h, ""))
        _apply_data_row_style(ws, r, n, styling, wrap_idx)
        _set_auto_data_row_height(ws, r, wrap_idx, styling, "register")
    if register_rows:
        _attach_excel_table(ws, styling, "register", table_header_row, n, start + len(register_rows) - 1)
    if cfg.get("freeze_panes"):
        ws.freeze_panes = cfg["freeze_panes"]


def _write_isv_sheet(
    wb: Workbook,
    rulebook: dict[str, Any],
    styling: dict[str, Any],
    isv_rows: list[dict[str, str]],
) -> None:
    cfg = sheet_cfg(rulebook, "isv_lookup")
    cols = headers(rulebook, "isv_lookup")
    ws = wb.create_sheet(str(cfg["name"]))
    header_row = int(cfg["table_header_row"])
    for i, name in enumerate(cols, start=1):
        cell = ws.cell(header_row, i, name)
        cell.font = Font(bold=True)
    start = int(cfg["data_start_row"])
    body = float(styling.get("body_font_size") or 12)
    for i, row in enumerate(isv_rows):
        r = start + i
        for c, h in enumerate(cols, start=1):
            ws.cell(r, c, row.get(h, ""))
        for c in range(1, len(cols) + 1):
            ws.cell(r, c).font = _make_font(styling, size=body, bold=False)
    if cfg.get("visible") is False:
        ws.sheet_state = "hidden"


def write_register_csv(path: Path, cols: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig: Excel reads a BOM-less UTF-8 file as Windows-1252 and shows an em dash as a-circumflex plus euro sign.
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols, lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_sheet_table(
    ws: Worksheet,
    header_row: int,
    data_start_row: int,
    expected_headers: list[str],
) -> tuple[list[str], list[dict[str, str]]]:
    got = [cell_str(ws.cell(header_row, c).value) for c in range(1, len(expected_headers) + 1)]
    rows: list[dict[str, str]] = []
    r = data_start_row
    while r <= ws.max_row:
        values = [ws.cell(r, c).value for c in range(1, len(expected_headers) + 1)]
        if all(v is None or str(v).strip() == "" for v in values):
            # stop at first fully empty row after data start
            if rows:
                break
            r += 1
            continue
        rows.append({expected_headers[i]: cell_str(values[i]) for i in range(len(expected_headers))})
        r += 1
    return got, rows


def _coverage_tokens(text: str, min_len: int) -> set[str]:
    found: set[str] = set()
    for raw in re.split(r"[^a-z0-9]+", re.sub(r"\s+", " ", (text or "").strip().lower())):
        if len(raw) >= min_len:
            found.add(raw)
    return found


def criterion_covered(criterion: str, blob: str, rulebook: dict[str, Any] | None = None) -> bool:
    """True when a happy-path criterion's content tokens appear in Test Case Description."""
    cfg = ((rulebook or {}).get("validation") or {}).get("acceptance_coverage") or {}
    try:
        min_len = int(cfg.get("min_token_length") or 4)
    except (TypeError, ValueError):
        min_len = 4
    try:
        share = float(cfg.get("min_token_share") or 0.6)
    except (TypeError, ValueError):
        share = 0.6
    tokens = _coverage_tokens(criterion, min_len)
    if not tokens:
        needle = re.sub(r"\s+", " ", (criterion or "").strip().lower())
        return bool(needle) and needle in re.sub(r"\s+", " ", (blob or "").strip().lower())
    blob_tokens = _coverage_tokens(blob, min_len)
    hit = sum(1 for token in tokens if token in blob_tokens)
    return hit / len(tokens) >= share


def check_acceptance_coverage(
    cases: list[dict[str, Any]],
    rulebook: dict[str, Any] | None = None,
) -> tuple[list[str], int]:
    """Fail a positive case whose cited criterion is missing from Test Case Description.

    An empty happy_path_criteria list is not a failure. TS rows do not cover a criterion.
    """
    cfg = ((rulebook or {}).get("validation") or {}).get("acceptance_coverage") or {}
    if cfg.get("enabled", True) is False:
        return [], 0
    severity = str(cfg.get("severity") or "critical")
    findings: list[str] = []
    critical = 0
    for case in cases:
        path = str(case.get("path_type") or "")
        test_type = str(case.get("test_type") or "")
        if path:
            if path.lower() != "happy":
                continue
        elif "positive" not in test_type.lower():
            continue
        criteria = case.get("happy_path_criteria") or []
        if not isinstance(criteria, list) or not criteria:
            continue
        blob = str(case.get("test_case_description") or case.get("description") or "")
        cid = str(case.get("test_case_id") or "?")
        for criterion in criteria:
            text = str(criterion or "").strip()
            if not text or criterion_covered(text, blob, rulebook):
                continue
            findings.append(f"case {cid}: happy-path criterion has no step: {text}")
            if severity == "critical":
                critical += 1
    return findings, critical


def _token_share(left: str, right: str, min_len: int = 4) -> float:
    left_tokens = _coverage_tokens(left, min_len)
    right_tokens = _coverage_tokens(right, min_len)
    if not left_tokens or not right_tokens:
        return 0.0
    return sum(1 for token in left_tokens if token in right_tokens) / len(left_tokens)


def _copies_text(left: str, right: str, share: float) -> bool:
    return _token_share(left, right) >= share and _token_share(right, left) >= share


def _criterion_texts(case: dict[str, Any]) -> list[str]:
    raw = case.get("ac_text") or case.get("happy_path_criteria") or []
    if isinstance(raw, str):
        raw = [raw]
    if not isinstance(raw, list):
        return []
    return [cell_str(item) for item in raw if cell_str(item)]


_TEMPLATE_PHRASES = (
    "meets its stated outcome",
    "stops the stated failure",
    "clarified outcome",
    "for story",
)
_CRITERION_ONLY_STEP = re.compile(r"(?i)\bcriterion\s+\d+\b")
_FIELD_VALUE = re.compile(r"^([^=\n]+?)\s*=\s*(.+?)\s*$")
_TEST_DATA_SECTION = re.compile(
    r"(?is)(?:2\)\s*)?test data:\s*(.*?)(?:\n\s*(?:3\)\s*)?security roles?:|$)"
)
_TESTER_NOTE = re.compile(r"(?i)\s*\(tester data, not a story fact\)\s*$")
_CATEGORY_VALUE = re.compile(
    r"(?i)^(?:workshop\b.*|value not stated|tester data|not stated(?:\s+in the source)?|tbd|placeholder\b.*|n/?a)$"
)


def tester_value_concrete(value: str) -> str:
    """Drop the tester-data note so the remaining words are the typed value."""
    return _TESTER_NOTE.sub("", value or "").strip()


def is_category_tester_value(value: str) -> bool:
    """True when the value names a kind of data instead of a typeable dummy."""
    concrete = tester_value_concrete(value)
    if not concrete:
        return True
    return _CATEGORY_VALUE.match(concrete) is not None


def _missing_reopen(title: str, steps: list[dict[str, Any]], path: str, test_type: str, description: str) -> bool:
    """A positive case that saves a record ends by reopening it."""
    if "Blocked - Pending Clarification" in (description or ""):
        return False
    if re.search(r"(?i)\breject|clarification|cannot\b", title or ""):
        return False
    path_text = (path or "").lower()
    if path_text and path_text not in {"happy", "positive"}:
        return False
    if not path_text and "positive" not in (test_type or "").lower() and test_type:
        return False
    actions = [
        _step_text(step, "step_action", "detailed_test_step")
        for step in steps
        if isinstance(step, dict)
    ]
    if not actions or not re.search(r"(?i)\bsave\b", " ".join(actions)):
        return False
    last = steps[-1] if isinstance(steps[-1], dict) else {}
    closing = _step_text(last, "step_action", "detailed_test_step") + " " + _step_text(
        last, "step_expected", "expected_result"
    )
    return re.search(r"(?i)re-?open", closing) is None


def step_sentence_count(text: str) -> int:
    """Count sentences in a Step Action. One trailing stop is still one sentence."""
    parts = re.split(r"[.!?]+", (text or "").strip())
    return sum(1 for part in parts if part.strip())


_ENTRY_ACTION = re.compile(r"(?i)\benter\b|\btype\s+(?:in|into)\b|^\s*type\b")
_NAV_OR_SAVE_ACTION = re.compile(r"(?i)\b(?:open|navigate|search|select|save|click|sign in)\b")


def step_mixes_navigation_with_entry(text: str) -> bool:
    """An Enter or Type step names one field.

    It still fails when that sentence also navigates, searches, clicks, or saves.
    """
    body = text or ""
    return _ENTRY_ACTION.search(body) is not None and _NAV_OR_SAVE_ACTION.search(body) is not None


_FIELD_LIST_SPLIT = re.compile(r"(?i)\s*(?:,|\band\b)\s*")


def step_enters_multiple_fields(text: str) -> bool:
    """An Enter or Type step names one field. A comma or 'and' list fails."""
    match = _ENTRY_ACTION.search(text or "")
    if match is None:
        return False
    tail = (text or "")[match.end() :]
    using = re.search(r"(?i)\busing\b", tail)
    if using:
        tail = tail[: using.start()]
    tail = tail.strip(" .")
    parts = [part.strip(" .") for part in _FIELD_LIST_SPLIT.split(tail) if part.strip(" .")]
    return len(parts) >= 2


def _template_phrase(text: str) -> str:
    lowered = cell_str(text).lower()
    for phrase in _TEMPLATE_PHRASES:
        if phrase in lowered:
            return phrase
    return ""


def _test_data_section(case: dict[str, Any], rulebook: dict[str, Any]) -> str:
    raw = ensure_pretest_headings(case, rulebook)
    match = _TEST_DATA_SECTION.search(raw)
    if match:
        return match.group(1).strip()
    return cell_str(case.get("test_data"))


def _field_values(section: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for line in section.splitlines():
        match = _FIELD_VALUE.match(line.strip())
        if not match:
            continue
        label, value = match.group(1).strip(), match.group(2).strip()
        if label and len(value) >= 3:
            rows.append((label, value))
    return rows


def _value_in_text(value: str, text: str) -> bool:
    """Match a tester value without treating a short word as part of a longer word."""
    if not value or not text:
        return False
    if any(char.isspace() or char in "-./" for char in value):
        return value.lower() in text.lower()
    return re.search(rf"(?i)(?<!\w){re.escape(value)}(?!\w)", text) is not None


def _case_recipe_library(case: dict[str, Any] | None, *, dual_write: bool = False) -> str | None:
    import oob_recipes

    if case is None:
        return "CRM"
    library = oob_recipes.library_for_case(case, dual_write=dual_write)
    if library:
        return library
    node2 = oob_recipes.area_path_node2_libraries(oob_recipes.case_area_path(case))
    if len(node2) > 1:
        return None
    if node2 and node2[0] in {"FNO", "SCM"}:
        return None
    found = oob_recipes.cited_libraries(oob_recipes.case_citation_text(case))
    if len(found) > 1:
        return None
    return "CRM"


def _recipes_for_case(
    case: dict[str, Any] | None,
    rulebook: dict[str, Any],
    *,
    dual_write: bool = False,
) -> tuple[list[dict[str, Any]], str]:
    import oob_recipes

    if dual_write:
        recipes = oob_recipes.load_all_recipes()
        return recipes, "CRM+FNO+SCM+DualWrite"
    library = _case_recipe_library(case, dual_write=dual_write)
    if library:
        folder = oob_recipes.library_recipe_dir(library)
        return oob_recipes.load_recipes(folder), str(folder)
    cfg = (((rulebook.get("generation") or {}).get("steps") or {}).get("oob_recipes") or {})
    where = cfg.get("dirs") or cfg.get("dir")
    return [], str(where)


def check_oob_expansion(
    case_id: str,
    steps: list[dict[str, Any]],
    rulebook: dict[str, Any],
    case: dict[str, Any] | None = None,
    *,
    dual_write: bool = False,
) -> list[str]:
    """Fail a Step Action that still holds the collapsed sentence an OOB recipe replaces.

    The library is the one selected for that case. Unflagged runs read Area Path
    Node2, then Application / ISV. CRM is used when no case is supplied, or when
    the case cites no application and Node2 is not Finance or SCM, so the
    existing CRM fixtures still run. Node2 Finance or SCM does not fall back to
    CRM. Both applications, or more than one Node2 library, do not pick a
    library. On a Dual-write run, expansion is enforced against the union of the
    CRM, FNO, SCM, and Dual-write libraries. The check is off when `oob_recipes`
    is absent or `enforce` is false. It never counts steps.
    """
    cfg = (((rulebook.get("generation") or {}).get("steps") or {}).get("oob_recipes") or {})
    if not cfg or cfg.get("enforce") is False:
        return []
    import oob_recipes

    if not dual_write:
        library = _case_recipe_library(case, dual_write=dual_write)
        if case is not None and library is None:
            return []
    recipes, where = _recipes_for_case(case, rulebook, dual_write=dual_write)
    if not recipes:
        # Fail closed. An empty or missing library would switch the check off without a word.
        return [f"case {case_id}: OOB recipe library not found at {where}; enforcement cannot run"]
    findings: list[str] = []
    for step in steps:
        action = _step_text(step, "step_action", "detailed_test_step")
        recipe = oob_recipes.match_composite(action, recipes)
        if recipe:
            findings.append(
                f"case {case_id}: Step Action {action!r} names the standard Dynamics 365 action "
                f"{recipe.get('id')} ({recipe.get('title')}) and must be written as that recipe's steps"
            )
    return findings


def check_authoring_contract(
    cases: list[dict[str, Any]],
    rulebook: dict[str, Any],
    meta: dict[str, Any] | None = None,
    *,
    dual_write: bool = False,
) -> tuple[list[str], int]:
    """Verify title, trace token, stated criteria, Test Data template, session repetition, and gap slots."""
    from msd_story_classification import coverage_slot_findings

    findings: list[str] = []
    critical = 0
    title_re = ac_title_re(rulebook)
    covered_ids: set[str] = set()
    cfg = ((rulebook.get("validation") or {}).get("acceptance_coverage") or {})
    try:
        verbatim_share = float(cfg.get("title_verbatim_share") or 0.85)
    except (TypeError, ValueError):
        verbatim_share = 0.85
    try:
        paraphrase_share = float(cfg.get("paraphrase_token_share") or 0.85)
    except (TypeError, ValueError):
        paraphrase_share = 0.85
    verbs = [
        item.lower()
        for item in (((rulebook.get("generation") or {}).get("steps") or {}).get("navigation_verbs") or [])
    ]
    for case in cases:
        title = cell_str(case.get("test_case_title") or case.get("title"))
        cid = cell_str(case.get("test_case_id") or title or "?")
        description = compose_case_description(case)
        if title and not title_re.match(title):
            findings.append(f"case {cid}: Title {title!r} does not match the AC title pattern")
            critical += 1
        if "Requirement:" not in description or "Test Case ID:" not in description:
            findings.append(f"case {cid}: Description is missing the requirement and test case id")
            critical += 1
        story_id = cell_str(case.get("user_story_id"))
        if story_id and not title.startswith(f"{story_id}-"):
            findings.append(f"case {cid}: Title does not start with the user story id")
            critical += 1
        title_phrase = _template_phrase(title)
        if title_phrase:
            findings.append(f"case {cid}: Title uses template phrase {title_phrase!r}")
            critical += 1
        title_body = re.sub(r"(?is)^.*?verify:\s*", "", title).strip() or re.sub(r"(?i)^verify\s+", "", title).strip()
        criteria = _criterion_texts(case)
        if title_body and any(_copies_text(title_body, text, verbatim_share) for text in criteria):
            findings.append(f"case {cid}: Title copies the acceptance criterion")
            critical += 1
        steps = [step for step in (case.get("steps") or []) if isinstance(step, dict)]
        for step in steps:
            action = _step_text(step, "step_action", "detailed_test_step")
            expected = _step_text(step, "step_expected", "expected_result")
            phrase = _template_phrase(action) or _template_phrase(expected)
            if phrase:
                findings.append(f"case {cid}: Step uses template phrase {phrase!r}")
                critical += 1
            if _CRITERION_ONLY_STEP.search(action):
                findings.append(f"case {cid}: Step Action only substitutes a criterion number")
                critical += 1
        if len(steps) == 1 and criteria:
            action = _step_text(steps[0], "step_action", "detailed_test_step")
            if any(_copies_text(action, text, paraphrase_share) for text in criteria):
                findings.append(f"case {cid}: Step Action restates the requirement")
                critical += 1
        if cell_str(case.get("sitemap_entity")) and verbs:
            actions = " ".join(_step_text(step, "step_action", "detailed_test_step") for step in steps).lower()
            if not any(verb in actions for verb in verbs):
                findings.append(f"case {cid}: sitemap navigation is missing from the steps")
                critical += 1
        story_class = cell_str(case.get("story_class"))
        path = cell_str(case.get("path_type"))
        test_type = cell_str(case.get("test_type"))
        cited_std = any(
            isinstance(row, dict) and row.get("source_type") == "STD"
            for row in (case.get("traceability") or [])
        )
        if (
            story_class == "OOB"
            and path in {"Negative", "Conditional", "Edge", "Validation", "Failure"}
            and case.get("branch_stated") is not True
            and not cited_std
        ):
            findings.append(f"case {cid}: OOB {path} case is not a stated branch")
            critical += 1
        pending = case_is_pending(case)
        if not cell_str(case.get("test_case_id") or case.get("title")):
            findings.append(f"case {cid}: missing Test Case ID")
            critical += 1
        if not title:
            findings.append(f"case {cid}: missing Title")
            critical += 1
        if not cell_str(case.get("preconditions") or case.get("pretest_setup")):
            findings.append(f"case {cid}: missing Preconditions")
            critical += 1
        if not steps:
            findings.append(f"case {cid}: missing numbered Test Steps")
            critical += 1
        forbidden = [
            str(item).lower()
            for item in (((rulebook.get("validation") or {}).get("functional_expected") or {}).get("executable_forbidden") or [])
        ]
        generic_actions = (
            "open the form",
            "enter the details",
            "validate the data",
            "perform the transaction",
            "check the workflow",
            "verify the output",
            "complete the process",
            "open the relevant form",
            "navigate to the transaction screen",
        )
        for step in steps:
            action = _step_text(step, "step_action", "detailed_test_step")
            expected = _step_text(step, "step_expected", "expected_result")
            if not expected:
                findings.append(f"case {cid}: missing Step Expected")
                critical += 1
            if pending:
                continue
            lowered_expected = expected.lower()
            for phrase in forbidden:
                if phrase and phrase.lower() in lowered_expected:
                    findings.append(f"case {cid}: executable Step Expected uses {phrase!r}")
                    critical += 1
                    break
            lowered_action = action.lower().rstrip(".")
            if lowered_action in generic_actions:
                findings.append(f"case {cid}: Step Action is generic {action!r}")
                critical += 1
        module = cell_str(case.get("d365_module") or case.get("module"))
        navigation = cell_str(case.get("navigation_path"))
        role = cell_str(case.get("user_role") or case.get("step_owner"))
        if module or navigation or role:
            mapped = " ".join(
                [
                    description,
                    cell_str(case.get("pretest_setup") or case.get("preconditions")),
                    _step_text(steps[0], "step_action", "detailed_test_step") if steps else "",
                    " ".join(_step_text(step, "step_expected", "expected_result") for step in steps),
                ]
            ).lower()
            if module and module.lower() not in mapped and module.lower() not in cell_str(case.get("area_path")).lower():
                findings.append(f"case {cid}: D365 Module is not evidenced in Description, PreTest Setup, Step 1, or Step Expected")
                critical += 1
            if navigation and navigation.lower() not in mapped:
                findings.append(f"case {cid}: Navigation Path is not evidenced in the mapped cells")
                critical += 1
        evidence = cell_str(case.get("evidence"))
        if case.get("secondary_only") is True or evidence == "secondary_only":
            findings.append(f"case {cid}: behavior is only in a secondary source")
            critical += 1
        for token in case.get("ac_ids") or []:
            text = cell_str(token)
            if text:
                covered_ids.add(text)
        for match in re.finditer(r"\b(AC\d+)\b", description):
            covered_ids.add(match.group(1))
        if _missing_reopen(title, steps, path, test_type, description):
            findings.append(f"case {cid}: a positive save case must reopen the record")
            critical += 1
        pretest = ensure_pretest_headings(case, rulebook)
        pairs = _field_values(_test_data_section(case, rulebook))
        if pairs:
            step_blob = " ".join(
                _step_text(step, "step_action", "detailed_test_step")
                + " "
                + _step_text(step, "step_expected", "expected_result")
                for step in steps
            )
            if "test data" not in step_blob.lower():
                findings.append(f"case {cid}: steps do not tell the tester to use Test Data")
                critical += 1
            cited = list(criteria)
            described = cell_str(case.get("test_case_description"))
            if described:
                cited.append(described)
            cited_blob = " ".join(cited)
            for label, value in pairs:
                concrete = tester_value_concrete(value)
                if is_category_tester_value(value):
                    findings.append(
                        f"case {cid}: Test Data field {label!r} uses a category label {concrete!r}"
                    )
                    critical += 1
                    continue
                if _value_in_text(concrete, cited_blob):
                    continue
                if _value_in_text(concrete, step_blob):
                    findings.append(
                        f"case {cid}: Step copies tester value {concrete!r} from Test Data field {label!r}"
                    )
                    critical += 1
        for finding in check_oob_expansion(cid, steps, rulebook, case, dual_write=dual_write):
            findings.append(finding)
            critical += 1
        import oob_recipes

        recipe_rows, _where = _recipes_for_case(case, rulebook, dual_write=dual_write)
        if not recipe_rows:
            recipe_rows = oob_recipes.load_all_recipes()
        step_actions = [_step_text(step, "step_action", "detailed_test_step") for step in steps]
        cited_oob = {
            str(row.get("source_reference") or "")
            for row in (case.get("traceability") or [])
            if isinstance(row, dict) and row.get("source_type") == "OOB"
        }
        used_recipes = [
            recipe
            for recipe in recipe_rows
            if str(recipe.get("id") or "") in cited_oob
        ] or oob_recipes.expanded_recipes(step_actions, recipe_rows)
        for step in steps:
            action = _step_text(step, "step_action", "detailed_test_step")
            if step_sentence_count(action) > 1:
                findings.append(f"case {cid}: Step Action has more than one sentence")
                critical += 1
            if step_enters_multiple_fields(action) and not oob_recipes.is_recipe_input_row(action, used_recipes):
                findings.append(f"case {cid}: Step Action enters more than one field")
                critical += 1
            if step_mixes_navigation_with_entry(action):
                findings.append(f"case {cid}: Step Action mixes navigation with entry")
                critical += 1
            phrase = repeated_session_phrase(pretest, action, rulebook)
            if phrase:
                findings.append(f"case {cid}: Step Action repeats session setup {phrase!r} already in PreTest Setup")
                critical += 1
    for item in (meta or {}).get("acceptance_criteria") or []:
        if not isinstance(item, dict):
            continue
        ac_id = cell_str(item.get("ac_id"))
        if ac_id and ac_id not in covered_ids:
            findings.append(f"stated criterion {ac_id} has no test case")
            critical += 1
    gap_rows_in = (meta or {}).get("gaps") or []
    if isinstance(gap_rows_in, list):
        for finding in coverage_slot_findings(cases, [row for row in gap_rows_in if isinstance(row, dict)]):
            findings.append(finding)
            critical += 1
    return findings, critical


def load_register_from_xlsx(path: Path, rulebook: dict[str, Any]) -> tuple[list[str], list[dict[str, str]]]:
    _require_openpyxl()
    wb = load_workbook(path, data_only=True)
    cfg = sheet_cfg(rulebook, "register")
    ws = wb[str(cfg["name"])]
    return read_sheet_table(ws, int(cfg["table_header_row"]), int(cfg["data_start_row"]), headers(rulebook, "register"))


def validate_workbook(rulebook: dict[str, Any], xlsx_path: Path) -> tuple[list[str], int]:
    """Validate the ADO import sheet. The legacy register is not required."""
    _require_openpyxl()
    findings: list[str] = []
    critical = 0
    wb = load_workbook(xlsx_path, data_only=True)
    expected_sheets = [
        str(cfg["name"])
        for cfg in (rulebook.get("workbook") or {}).get("sheets", {}).values()
        if isinstance(cfg, dict) and cfg.get("generation_output")
    ]
    missing = [name for name in expected_sheets if name not in wb.sheetnames]
    if missing:
        findings.append(f"missing sheet {missing!r}")
        critical += 1
    extra = [name for name in wb.sheetnames if name not in expected_sheets]
    if extra:
        findings.append(f"unexpected sheets: {extra}")
        critical += 1
    if sheet_name(rulebook, "ado_import") not in wb.sheetnames:
        return findings, critical or 1

    cfg = sheet_cfg(rulebook, "ado_import")
    roles = rulebook["columns"]["ado_import"]["roles"]
    cols = headers(rulebook, "ado_import")
    import_name = sheet_name(rulebook, "ado_import")
    ws = wb[import_name]
    header_row = int(cfg.get("header_row") or 1)
    data_start = int(cfg.get("data_start_row") or 2)
    got, rows = read_sheet_table(ws, header_row, data_start, cols)
    if got != cols:
        findings.append(f"import header mismatch: expected {cols!r}, got {got!r}")
        return findings, critical + 1
    if not rows:
        findings.append("import sheet has no data rows")
        return findings, critical + 1

    title_re = ac_title_re(rulebook)
    state_default = str(cfg.get("state_default") or "Design")
    work_item_type = str(cfg.get("work_item_type") or "Test Case")
    step_pattern = re.compile(str(((rulebook.get("generation") or {}).get("steps") or {}).get("pattern") or r"^[1-9][0-9]*$"))
    current_title = ""
    current_description = ""
    current_steps: list[dict[str, str]] = []
    step_numbers: list[int] = []
    case_count = 0

    def _close_case() -> None:
        nonlocal critical
        if not current_title:
            return
        if not step_numbers:
            findings.append(f"case {current_title!r}: fewer than 1 step(s)")
            critical += 1
            return
        if step_numbers != list(range(1, len(step_numbers) + 1)):
            findings.append(
                f"case {current_title!r}: Test Step must be 1..n with no gaps, got {step_numbers}"
            )
            critical += 1
        if _missing_reopen(current_title, current_steps, "", "", current_description):
            findings.append(f"case {current_title!r}: a positive save case must reopen the record")
            critical += 1

    for offset, row in enumerate(rows):
        line = data_start + offset
        wit = cell_str(row.get(roles["work_item_type"]))
        step_raw = cell_str(row.get(roles["test_step"]))
        if wit == work_item_type:
            _close_case()
            case_count += 1
            current_title = cell_str(row.get(roles["title"]))
            current_description = cell_str(row.get(roles["description"]))
            current_steps = []
            step_numbers = []
            if cell_str(row.get(roles["ado_id"])):
                findings.append(f"row {line}: ID must be blank")
                critical += 1
            if cell_str(row.get(roles["assigned_to"])):
                findings.append(f"row {line}: Assigned To must be blank")
                critical += 1
            if cell_str(row.get(roles["state"])) != state_default:
                findings.append(f"row {line}: State must be {state_default!r}")
                critical += 1
            if not current_title or not title_re.match(current_title):
                findings.append(f"row {line}: Title {current_title!r} does not match the AC title pattern")
                critical += 1
            description = cell_str(row.get(roles["description"]))
            if not description:
                findings.append(f"row {line}: Description is empty")
                critical += 1
            elif "Requirement:" not in description or "Test Case ID:" not in description:
                findings.append(f"row {line}: Description is missing the requirement and test case id")
                critical += 1
            pretest = cell_str(row.get(roles["pretest_setup"]))
            for heading in pretest_headings(rulebook):
                if heading.lower() not in pretest.lower():
                    findings.append(f"row {line}: PreTest Setup is missing {heading}")
                    critical += 1
            if step_raw or cell_str(row.get(roles["step_action"])) or cell_str(row.get(roles["step_expected"])):
                findings.append(f"row {line}: case header must leave Test Step, Step Action, and Step Expected blank")
                critical += 1
            continue
        if not current_title:
            findings.append(f"row {line}: step row has no case header")
            critical += 1
            continue
        if not step_pattern.match(step_raw):
            findings.append(f"row {line}: Test Step {step_raw!r} is not an integer step")
            critical += 1
        else:
            step_numbers.append(int(step_raw))
        current_steps.append(
            {
                "step_action": cell_str(row.get(roles["step_action"])),
                "step_expected": cell_str(row.get(roles["step_expected"])),
            }
        )
        if not cell_str(row.get(roles["step_action"])) or not cell_str(row.get(roles["step_expected"])):
            findings.append(f"row {line}: Step Action and Step Expected are required")
            critical += 1
        for role_name in (
            "work_item_type",
            "title",
            "area_path",
            "assigned_to",
            "state",
            "test_category",
            "priority_category",
            "pretest_setup",
            "description",
            "ado_id",
        ):
            if cell_str(row.get(roles[role_name])):
                findings.append(f"row {line}: step row must leave {roles[role_name]!r} blank")
                critical += 1
        phrase = repeated_session_phrase(
            _header_pretest(rows, roles, offset),
            cell_str(row.get(roles["step_action"])),
            rulebook,
        )
        if phrase:
            findings.append(f"row {line}: Step Action repeats session setup {phrase!r} already in PreTest Setup")
            critical += 1
    _close_case()
    if case_count == 0:
        findings.append("import sheet has no Test Case header row")
        critical += 1
    package_findings, package_critical = _validate_package_sheets(rulebook, wb)
    findings.extend(package_findings)
    critical += package_critical
    return findings, critical


def _validate_package_sheets(rulebook: dict[str, Any], wb: Any) -> tuple[list[str], int]:
    findings: list[str] = []
    critical = 0
    categories = set(
        (((rulebook.get("generation") or {}).get("requirement_gaps") or {}).get("categories") or [])
    )
    for sheet_key in ("story_classification", "requirement_gaps", "scope_clarifications", "coverage_matrix"):
        name = sheet_name(rulebook, sheet_key)
        if name not in wb.sheetnames:
            continue
        cfg = sheet_cfg(rulebook, sheet_key)
        cols = headers(rulebook, sheet_key)
        got, rows = read_sheet_table(
            wb[name],
            int(cfg.get("header_row") or 1),
            int(cfg.get("data_start_row") or 2),
            cols,
        )
        if got != cols:
            findings.append(f"{name} header mismatch: expected {cols!r}, got {got!r}")
            critical += 1
            continue
        if sheet_key != "requirement_gaps":
            continue
        roles = rulebook["columns"]["requirement_gaps"]["roles"]
        for offset, row in enumerate(rows, start=int(cfg.get("data_start_row") or 2)):
            for role_name in ("gap_id", "category", "description", "impact", "information_required", "status"):
                if not cell_str(row.get(roles[role_name])):
                    findings.append(f"{name} row {offset}: {roles[role_name]} is empty")
                    critical += 1
            category = cell_str(row.get(roles["category"]))
            if category and categories and category not in categories:
                findings.append(f"{name} row {offset}: category {category!r} is not allowed")
                critical += 1
            status = cell_str(row.get(roles["status"]))
            if status and status != "BLOCKED":
                findings.append(f"{name} row {offset}: Status must be BLOCKED")
                critical += 1
    return findings, critical


def _header_pretest(rows: list[dict[str, str]], roles: dict[str, str], step_offset: int) -> str:
    for earlier in range(step_offset, -1, -1):
        if cell_str(rows[earlier].get(roles["work_item_type"])):
            return cell_str(rows[earlier].get(roles["pretest_setup"]))
    return ""


def _cases_from_register(rulebook: dict[str, Any], rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    roles = rulebook["columns"]["register"]["roles"]
    case_roles = rulebook["columns"]["register"]["case_level_roles"]
    step_roles = rulebook["columns"]["register"]["step_level_roles"]
    grouped: dict[str, dict[str, Any]] = {}
    order: list[str] = []
    for row in rows:
        cid = cell_str(row[roles["test_case_id"]])
        if cid not in grouped:
            case = {k: cell_str(row[roles[k]]) for k in case_roles}
            case["steps"] = []
            grouped[cid] = case
            order.append(cid)
        step = {k: cell_str(row[roles[k]]) for k in step_roles}
        grouped[cid]["steps"].append(step)
    return [grouped[c] for c in order]


def validate_register_rows(rulebook: dict[str, Any], rows: list[dict[str, str]], row_offset: int | None = None) -> tuple[list[str], int]:
    findings: list[str] = []
    critical = 0
    roles = rulebook["columns"]["register"]["roles"]
    required = rulebook["required_fields"]["register_step"]["required_roles"]
    allowed_types = set(rulebook["test_types"]["allowed"])
    allowed_prio = set(rulebook["priority"]["allowed"])
    allowed_status = set(rulebook["status_field"]["allowed"])
    status_default = rulebook["status_field"]["generation_default"]
    id_re = test_case_id_re(rulebook)
    min_steps = int(rulebook["generation"]["steps"].get("min_per_case") or 1)
    case_roles = rulebook["columns"]["register"]["case_level_roles"]
    start = row_offset if row_offset is not None else int(sheet_cfg(rulebook, "register")["data_start_row"])

    if not rows:
        findings.append("register has no data rows")
        return findings, 1

    by_case: dict[str, list[tuple[int, dict[str, str]]]] = defaultdict(list)
    for i, row in enumerate(rows):
        line = start + i
        cid = cell_str(row.get(roles["test_case_id"]))
        by_case[cid].append((line, row))
        for role_name in required:
            if not cell_str(row.get(roles[role_name])):
                findings.append(f"row {line}: required {roles[role_name]!r} is empty")
                critical += 1
        ttype = cell_str(row.get(roles["test_type"]))
        if ttype and ttype not in allowed_types:
            findings.append(f"row {line}: Test Type {ttype!r} not in allowed list")
            critical += 1
        prio = cell_str(row.get(roles["priority"]))
        if prio and prio not in allowed_prio:
            findings.append(f"row {line}: Priority {prio!r} not in allowed list")
            critical += 1
        status = cell_str(row.get(roles["status"]))
        if status and status not in allowed_status:
            findings.append(f"row {line}: Status {status!r} not in allowed list")
            critical += 1
        if status != status_default:
            findings.append(f"row {line}: Status must be {status_default!r} at generation, got {status!r}")
            critical += 1
        if cell_str(row.get(roles["actual_result"])) or cell_str(row.get(roles["defect_id"])):
            findings.append(f"row {line}: Actual Result and Defect ID must be empty at generation")
            critical += 1
        if cid and not id_re.match(cid):
            findings.append(f"row {line}: Test Case ID {cid!r} does not match id pattern")
            critical += 1
        elif cid:
            m = id_re.match(cid)
            scen = cell_str(row.get(roles["scenario_id"]))
            if m and scen.isdigit() and int(m.group(1)) != int(scen):
                findings.append(f"row {line}: Test Case ID prefix {m.group(1)} != Scenario ID {scen}")
                critical += 1

    for cid, items in by_case.items():
        if not cid:
            continue
        if len(items) < min_steps:
            findings.append(f"case {cid}: fewer than {min_steps} step(s)")
            critical += 1
        parsed: list[tuple[int, str, int]] = []
        band_ok = True
        for line, row in items:
            raw = cell_str(row[roles["step_number"]])
            band = parse_step_band(raw)
            if band is None:
                findings.append(f"row {line}: Step # {raw!r} is not TS##")
                critical += 1
                band_ok = False
            else:
                parsed.append((line, band[0], band[1]))
        if band_ok and parsed:
            ts_nums = [num for _line, _band, num in parsed]
            if ts_nums != list(range(1, len(ts_nums) + 1)):
                findings.append(f"case {cid}: TS Step # must be TS01..TSn with no gaps, got {ts_nums}")
                critical += 1
        first = items[0][1]
        for line, row in items[1:]:
            for role_name in case_roles:
                a = cell_str(first[roles[role_name]])
                b = cell_str(row[roles[role_name]])
                if a != b:
                    findings.append(
                        f"row {line}: case-level {roles[role_name]!r} changed within {cid} ({a!r} vs {b!r})"
                    )
                    critical += 1

    return findings, critical
