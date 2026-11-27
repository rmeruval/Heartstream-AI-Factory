#!/usr/bin/env python3
"""Automatic workflow metrics for a public command or an ADO push.

The hook starts a run when a command prompt or push script is seen and
closes it when the agent stops or the push script returns. This module
records clock times and copies clarification, review, and approval counts
from the Open DQ register. It does not change those gates.

Model and token fields come from Cursor hook payloads. A non-empty `model`
is stored as Model Used. `model_id` fills that field only when `model` is
missing. An empty or null model does not clear a value already saved.
`input_tokens` maps to `prompt_tokens`, `output_tokens` maps to
`completion_tokens`, and `total_tokens` is their sum. `stop` and
`afterAgentResponse` merge that usage into the open run, or into the same
metrics file after it has closed. A later BLOCKED → COMPLETE refresh updates
that file and does not clear model or tokens. When a hook does not send usage,
the summary shows `not reported`.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parent
ROOT = _SCRIPTS.parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from manual_effort_summary import build_summary  # noqa: E402

METRICS_DIR = ROOT / "artifacts" / "metrics"
OPEN_RUNS = METRICS_DIR / "open-runs.json"
HOOK_PAYLOAD_TRACE = METRICS_DIR / "hook-payload-trace.jsonl"
HOOK_PAYLOAD_SUMMARY = METRICS_DIR / "hook-payload-trace.md"

HOOK_CAPTURE_EVENTS = {
    "prompt": "beforeSubmitPrompt",
    "stop": "stop",
    "response": "afterAgentResponse",
}

RAW_TRACE_FIELDS = (
    "model",
    "model_id",
    "model_params",
    "input_tokens",
    "output_tokens",
    "prompt_tokens",
    "completion_tokens",
)

PUBLIC_COMMANDS = (
    "/generate-user-stories-from-transcript",
    "/generate-test-cases-from-user-stories",
    "/expand-test-coverage",
    "/process-work-items-csv",
    "/evaluate-user-stories",
    "/generate-html-for-user-stories",
)
ADO_PUSH = "ADO Push"
PUSH_SCRIPT = re.compile(r"push-(?:user-stories|test-cases)-to-ado\.py")
REGISTER_ARG = re.compile(r"--register(?:=|\s+)(\S+)")


def _now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def _iso(value: datetime) -> str:
    return value.isoformat()


def _parse_iso(value: str) -> datetime:
    return datetime.fromisoformat(value)


def _load(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload if isinstance(payload, dict) else {}


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text += "\n"
    path.write_text(text, encoding="utf-8")


def _write(path: Path, payload: dict[str, Any]) -> None:
    _write_json(path, payload)


def _open_runs() -> list[dict[str, str]]:
    payload = _load(OPEN_RUNS)
    raw = payload.get("runs")
    if not isinstance(raw, list):
        return []
    return [item for item in raw if isinstance(item, dict) and item.get("path")]


def _save_open_runs(runs: list[dict[str, str]]) -> None:
    _write(OPEN_RUNS, {"runs": runs})


def _usable_model(value: Any) -> str | None:
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def normalize_hook_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Flatten common Cursor hook shapes so usage fields are visible to extract_*."""
    merged: dict[str, Any] = dict(payload)
    for container_key in (
        "usage",
        "tokenUsage",
        "tokens",
        "modelUsage",
        "metrics",
        "model_usage",
        "token_usage",
    ):
        nested = payload.get(container_key)
        if not isinstance(nested, dict):
            continue
        for key, value in nested.items():
            if key not in merged or merged.get(key) in (None, ""):
                merged[key] = value
    return merged


def _payload_has_usage(payload: dict[str, Any]) -> bool:
    normalized = normalize_hook_payload(payload)
    if extract_model(normalized):
        return True
    tokens = extract_tokens(normalized)
    return any(value is not None for value in tokens.values())


def _metrics_path_for_hook(payload: dict[str, Any], hook_event: str) -> Path | None:
    open_path = _open_command_metrics_path()
    if open_path is not None:
        return open_path
    command = command_in_text(_prompt_text(payload))
    if command is None and hook_event in {"stop", "afterAgentResponse"}:
        return _latest_metrics_path(None)
    return _latest_metrics_path(command)


def apply_hook_usage_from_payload(payload: dict[str, Any], hook_event: str) -> dict[str, Any] | None:
    """Merge model/tokens into the open command run, or the latest metrics file."""
    normalized = normalize_hook_payload(payload)
    if not _payload_has_usage(normalized):
        return None
    path = _metrics_path_for_hook(normalized, hook_event)
    if path is None:
        return None
    record = _load_record(path)
    if not record:
        return None
    if not _merge_hook_usage(record, normalized):
        return record | {"path": str(path.relative_to(ROOT))}
    _persist(path, record)
    return record | {"path": str(path.relative_to(ROOT))}


def extract_model(payload: dict[str, Any]) -> str | None:
    """Use payload `model` when it is set. Otherwise use `model_id`."""
    payload = normalize_hook_payload(payload)
    for key in ("model", "model_id", "model_name", "modelName"):
        found = _usable_model(payload.get(key))
        if found:
            return found
    return None


def _int_value(value: Any) -> int | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    if isinstance(value, str) and value.strip():
        text = value.strip()
        if text.lstrip("-").isdigit():
            return int(text)
    return None


def _int_from_payload(payload: dict[str, Any], *keys: str) -> int | None:
    usage = payload.get("usage") or payload.get("tokenUsage") or payload.get("tokens") or {}
    if not isinstance(usage, dict):
        usage = {}
    for key in keys:
        for source in (payload, usage):
            parsed = _int_value(source.get(key))
            if parsed is not None:
                return parsed
    return None


def extract_tokens(payload: dict[str, Any]) -> dict[str, int | None]:
    """Map Cursor hook usage onto the summary token fields."""
    payload = normalize_hook_payload(payload)
    prompt = _int_from_payload(
        payload,
        "input_tokens",
        "inputTokens",
        "prompt_tokens",
        "promptTokens",
    )
    completion = _int_from_payload(
        payload,
        "output_tokens",
        "outputTokens",
        "completion_tokens",
        "completionTokens",
    )
    cache_read = _int_from_payload(payload, "cache_read_tokens", "cacheReadTokens")
    cache_write = _int_from_payload(payload, "cache_write_tokens", "cacheWriteTokens")
    total = _int_from_payload(payload, "total_tokens", "totalTokens")
    if total is None and prompt is not None and completion is not None:
        total = prompt + completion
    return {
        "prompt_tokens": prompt,
        "completion_tokens": completion,
        "total_tokens": total,
        "cache_read_tokens": cache_read,
        "cache_write_tokens": cache_write,
    }


def _merge_model(record: dict[str, Any], model: str | None, *, overwrite: bool = False) -> None:
    """Fill a missing model. A later empty value does not clear a saved model."""
    incoming = _usable_model(model)
    if not incoming:
        return
    if _usable_model(record.get("model")) and not overwrite:
        return
    record["model"] = incoming


def _count(value: Any) -> int | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return int(value)


def _recompute_total(record: dict[str, Any]) -> None:
    prompt = _count(record.get("prompt_tokens"))
    completion = _count(record.get("completion_tokens"))
    if prompt is None or completion is None:
        return
    record["total_tokens"] = prompt + completion


def _merge_tokens(
    record: dict[str, Any],
    tokens: dict[str, int | None],
    *,
    accumulate: bool = False,
) -> None:
    for key, value in tokens.items():
        if key == "total_tokens" or value is None:
            continue
        if accumulate and _count(record.get(key)) is not None:
            record[key] = _count(record[key]) + int(value)
        else:
            record[key] = int(value)
    _recompute_total(record)


def _merge_hook_usage(record: dict[str, Any], payload: dict[str, Any]) -> bool:
    """Merge one agent turn's model/tokens. Skip a duplicate generation or identical usage."""
    payload = normalize_hook_payload(payload)
    generation_id = payload.get("generation_id")
    seen = record.get("_usage_generation_ids")
    if not isinstance(seen, list):
        seen = []
    if generation_id and str(generation_id) in seen:
        return False
    explicit_model = _usable_model(payload.get("model"))
    model = explicit_model or extract_model(payload)
    tokens = extract_tokens(payload)
    if not model and not any(value is not None for value in tokens.values()):
        return False
    before_model = record.get("model")
    _merge_model(record, model, overwrite=explicit_model is not None)
    model_changed = record.get("model") != before_model
    signature = [tokens.get("prompt_tokens"), tokens.get("completion_tokens")]
    if not generation_id and record.get("_last_usage_signature") == signature:
        return model_changed
    _merge_tokens(record, tokens, accumulate=True)
    record["_last_usage_signature"] = signature
    if generation_id:
        seen.append(str(generation_id))
        record["_usage_generation_ids"] = seen
    return True


def _slug(command: str) -> str:
    if command == ADO_PUSH:
        return "ado-push"
    return command.lstrip("/").strip() or "workflow"


def _close_record(
    path: Path,
    record: dict[str, Any],
    *,
    register: Path | None,
    csv_path: Path | None,
    workflow_status: str,
    model: str | None,
    tokens: dict[str, int | None] | None,
    refresh: bool,
    ended: datetime | None,
    audit: Path | None = None,
    hook_payload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    _merge_model(record, model, overwrite=bool(_usable_model(model)))
    if tokens:
        _merge_tokens(record, tokens, accumulate=False)
    if hook_payload:
        _merge_hook_usage(record, hook_payload)
    if ended is not None and not record.get("ended_at"):
        record["ended_at"] = _iso(ended)
        started = record.get("started_at")
        if isinstance(started, str) and started:
            record["duration_seconds"] = max(0, int((ended - _parse_iso(started)).total_seconds()))
    else:
        _stamp_end(record, refresh=refresh)
    _apply_effort(record, register=register, csv_path=csv_path, workflow_status=workflow_status)
    _persist(path, record)
    if register is not None:
        target = audit or latest_orchestrator_audit(str(record.get("command") or ""), register)
        if target is not None:
            upsert_audit_metrics(target, format_summary(record))
    return record


def _allocate_path(command: str, started: datetime) -> Path:
    stem = f"{started.date().isoformat()}-{_slug(command)}"
    path = METRICS_DIR / f"{stem}.json"
    index = 2
    while path.exists():
        path = METRICS_DIR / f"{stem}-{index}.json"
        index += 1
    return path


def _blank(command: str, started: datetime, *, model: str | None, tokens: dict[str, int | None]) -> dict[str, Any]:
    record: dict[str, Any] = {
        "command": command,
        "model": _usable_model(model),
        "started_at": _iso(started),
        "ended_at": None,
        "duration_seconds": None,
        "prompt_tokens": None,
        "completion_tokens": None,
        "total_tokens": None,
        "blocking_clarifications_raised": None,
        "blocking_clarifications_answered": None,
        "review_actions": None,
        "approval_actions": None,
        "total_human_interventions": None,
        "workflow_status": None,
    }
    _merge_tokens(record, tokens)
    return record


def start_run(
    command: str,
    *,
    model: str | None = None,
    tokens: dict[str, int | None] | None = None,
    kind: str = "command",
) -> dict[str, Any]:
    started = _now()
    path = _allocate_path(command, started)
    applied = tokens or {}
    record = _blank(command, started, model=model, tokens=applied)
    record["kind"] = kind
    if any(applied.get(key) is not None for key in ("prompt_tokens", "completion_tokens")):
        record["_last_usage_signature"] = [
            applied.get("prompt_tokens"),
            applied.get("completion_tokens"),
        ]
    _persist(path, record)
    runs = _open_runs()
    runs.append({"path": str(path.relative_to(ROOT)), "kind": kind})
    _save_open_runs(runs)
    return record | {"path": str(path.relative_to(ROOT))}


def _stamp_end(record: dict[str, Any], *, refresh: bool) -> None:
    """Set end and duration from the original start. A later refresh moves the end forward."""
    if record.get("ended_at") and not refresh:
        return
    finished = _now()
    record["ended_at"] = _iso(finished)
    started = record.get("started_at")
    if isinstance(started, str) and started:
        record["duration_seconds"] = max(0, int((finished - _parse_iso(started)).total_seconds()))


def _persist(path: Path, record: dict[str, Any]) -> None:
    public = {key: value for key, value in record.items() if not str(key).startswith("_")}
    _write_json(path, public)
    _write_text(path.with_suffix(".md"), format_summary(public))
    state = {
        key: record[key]
        for key in ("_usage_generation_ids", "_last_usage_signature")
        if key in record
    }
    state_path = path.with_suffix(".usage.json")
    if state:
        _write_json(state_path, state)
    elif state_path.is_file():
        state_path.unlink()


def _latest_metrics_path(command: str | None = None) -> Path | None:
    if not METRICS_DIR.is_dir():
        return None
    matches = [
        path
        for path in METRICS_DIR.glob("*.json")
        if path.name != "open-runs.json" and not path.name.endswith(".usage.json")
    ]
    if command:
        slug = _slug(command)
        scoped = [path for path in matches if slug in path.name]
        if scoped:
            matches = scoped
    if not matches:
        return None
    return max(matches, key=lambda path: path.stat().st_mtime)


def _load_record(path: Path) -> dict[str, Any]:
    record = _load(path)
    state = _load(path.with_suffix(".usage.json"))
    record.update(state)
    return record


def _open_command_metrics_path() -> Path | None:
    for entry in reversed(_open_runs()):
        if entry.get("kind") != "command":
            continue
        path = ROOT / entry["path"]
        if path.is_file():
            return path
    return None


def _merge_into_latest_metrics(payload: dict[str, Any]) -> dict[str, Any] | None:
    """Merge hook usage into the open command run, or the latest closed metrics file."""
    return apply_hook_usage_from_payload(payload, "afterAgentResponse")


def latest_orchestrator_audit(command: str, register: Path | None = None) -> Path | None:
    folder = ROOT / "artifacts" / "audit"
    if not folder.is_dir():
        return None
    slug = command.lstrip("/").strip()
    matches = list(folder.glob(f"*-orchestrator-agent-{slug}*.md"))
    if not matches:
        return None
    if register is not None:
        tagged = re.search(r"-(v\d+)-", register.name)
        if tagged:
            named = [path for path in matches if tagged.group(1) in path.name]
            if named:
                return max(named, key=lambda path: path.stat().st_mtime)
    return max(matches, key=lambda path: path.stat().st_mtime)


def upsert_audit_metrics(audit_path: Path, summary_text: str) -> None:
    heading = "## Workflow Metrics Summary"
    block = f"{heading}\n\n```\n{summary_text.strip()}\n```\n"
    text = audit_path.read_text(encoding="utf-8") if audit_path.is_file() else ""
    pattern = re.compile(rf"{re.escape(heading)}\n.*?(?=\n## |\Z)", re.S)
    if pattern.search(text):
        text = pattern.sub(block.rstrip() + "\n", text, count=1)
    else:
        text = text.rstrip() + "\n\n" + block
    audit_path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def _apply_effort(
    record: dict[str, Any],
    *,
    register: Path | None,
    csv_path: Path | None,
    workflow_status: str,
) -> None:
    if register is None or not register.is_file():
        if workflow_status in {"COMPLETE", "BLOCKED", "FAIL"}:
            record["workflow_status"] = workflow_status
        return
    payload = _load(register)
    prior_reviews = record.get("review_actions")
    summary = build_summary(
        payload,
        csv_path=csv_path,
        workflow_status=workflow_status,
        prior={"review_actions": prior_reviews or 0},
    )
    record["blocking_clarifications_raised"] = summary["clarification"]["raised"]
    record["blocking_clarifications_answered"] = summary["clarification"]["answered"]
    touch = summary["human_touchpoints"]
    record["review_actions"] = touch["review_actions"]
    record["approval_actions"] = touch["approval_actions"]
    record["total_human_interventions"] = touch["total"]
    record["workflow_status"] = summary["workflow_status"]


def finish_run(
    *,
    kind: str | None = None,
    register: Path | None = None,
    csv_path: Path | None = None,
    workflow_status: str = "",
    model: str | None = None,
    tokens: dict[str, int | None] | None = None,
    ended: datetime | None = None,
    hook_payload: dict[str, Any] | None = None,
) -> dict[str, Any] | None:
    runs = _open_runs()
    index = None
    for cursor in range(len(runs) - 1, -1, -1):
        if kind is None or runs[cursor].get("kind") == kind:
            index = cursor
            break
    if index is None:
        if register is None:
            return None
        return refresh_latest(
            register=register,
            csv_path=csv_path,
            workflow_status=workflow_status,
            model=model,
            tokens=tokens,
        )
    entry = runs.pop(index)
    _save_open_runs(runs)
    path = ROOT / entry["path"]
    record = _load_record(path)
    if not record:
        return None
    closed = _close_record(
        path,
        record,
        register=register,
        csv_path=csv_path,
        workflow_status=workflow_status,
        model=model,
        tokens=tokens,
        refresh=register is not None,
        ended=ended,
        hook_payload=hook_payload,
    )
    return closed | {"path": entry["path"]}


def refresh_latest(
    *,
    register: Path,
    csv_path: Path | None = None,
    workflow_status: str = "",
    model: str | None = None,
    tokens: dict[str, int | None] | None = None,
    audit: Path | None = None,
) -> dict[str, Any] | None:
    """Update the newest closed metrics file for this register's command."""
    payload = _load(register)
    command = str(payload.get("command") or "")
    path = _latest_metrics_path(command)
    if path is None:
        started = start_run(command or "/generate-user-stories-from-transcript", model=model, tokens=tokens)
        path = ROOT / started["path"]
        runs = [item for item in _open_runs() if item.get("path") != started["path"]]
        _save_open_runs(runs)
    record = _load_record(path)
    if not record:
        return None
    closed = _close_record(
        path,
        record,
        register=register,
        csv_path=csv_path,
        workflow_status=workflow_status,
        model=model,
        tokens=tokens,
        refresh=True,
        ended=None,
        audit=audit,
    )
    return closed | {"path": str(path.relative_to(ROOT))}


def _shown(value: Any, *, missing: str = "not reported") -> str:
    if value is None or value == "":
        return missing
    return str(value)


def format_duration(seconds: int | None) -> str:
    if seconds is None:
        return "not recorded"
    minutes, sec = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}h {minutes}m {sec}s"
    if minutes:
        return f"{minutes}m {sec}s"
    return f"{sec}s"


def format_summary(record: dict[str, Any]) -> str:
    lines = [
        "Workflow Metrics Summary",
        "------------------------",
        "",
        f"Command: {_shown(record.get('command'), missing='not recorded')}",
        f"Model Used: {_shown(record.get('model'))}",
        f"Start: {_shown(record.get('started_at'), missing='not recorded')}",
        f"End: {_shown(record.get('ended_at'), missing='not recorded')}",
        f"Duration: {format_duration(record.get('duration_seconds'))}",
        "",
        "Tokens",
        f"- Prompt Tokens: {_shown(record.get('prompt_tokens'))}",
        f"- Completion Tokens: {_shown(record.get('completion_tokens'))}",
        f"- Total Tokens: {_shown(record.get('total_tokens'))}",
    ]
    if record.get("cache_read_tokens") is not None or record.get("cache_write_tokens") is not None:
        lines.extend(
            [
                f"- Cache read: {_shown(record.get('cache_read_tokens'))}",
                f"- Cache write: {_shown(record.get('cache_write_tokens'))}",
            ]
        )
    lines.extend(
        [
            "",
            "Clarification",
            f"- Blocking questions raised: {_shown(record.get('blocking_clarifications_raised'), missing='not recorded')}",
            f"- Blocking questions answered: {_shown(record.get('blocking_clarifications_answered'), missing='not recorded')}",
            "",
            "Human actions",
            f"- Review actions: {_shown(record.get('review_actions'), missing='not recorded')}",
            f"- Approval actions: {_shown(record.get('approval_actions'), missing='not recorded')}",
            f"- Total human interventions: {_shown(record.get('total_human_interventions'), missing='not recorded')}",
            "",
            f"Workflow Status: {_shown(record.get('workflow_status'), missing='not reported')}",
            "",
        ]
    )
    return "\n".join(lines)


def command_in_text(text: str) -> str | None:
    for command in PUBLIC_COMMANDS:
        if command in text:
            return command
    return None


def capture_raw_hook_payload(hook_event: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Append one raw hook observation (no field renaming or token mapping)."""
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    normalized = normalize_hook_payload(payload)
    entry = {
        "hook_event": hook_event,
        "received_at": _iso(_now()),
        "present": {key: payload[key] for key in RAW_TRACE_FIELDS if key in payload},
        "absent": [key for key in RAW_TRACE_FIELDS if key not in payload],
    }
    with HOOK_PAYLOAD_TRACE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    _rewrite_payload_trace_summary()
    apply_hook_usage_from_payload(normalized, hook_event)
    return entry


def load_payload_trace() -> list[dict[str, Any]]:
    if not HOOK_PAYLOAD_TRACE.is_file():
        return []
    rows: list[dict[str, Any]] = []
    for line in HOOK_PAYLOAD_TRACE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if isinstance(row, dict):
            rows.append(row)
    return rows


def format_payload_trace_entry(entry: dict[str, Any]) -> str:
    lines = [
        f"### {entry.get('hook_event')} @ {entry.get('received_at')}",
        "",
        "Present (raw values as received):",
    ]
    present = entry.get("present")
    if isinstance(present, dict) and present:
        lines.append("```json")
        lines.append(json.dumps(present, indent=2, ensure_ascii=False))
        lines.append("```")
    else:
        lines.append("- (none of the traced fields were in the payload)")
    absent = entry.get("absent")
    if isinstance(absent, list) and absent:
        lines.append("")
        lines.append("Absent keys:")
        for key in absent:
            lines.append(f"- {key}")
    lines.append("")
    return "\n".join(lines)


def format_payload_trace_report(entries: list[dict[str, Any]]) -> str:
    if not entries:
        return (
            "# Hook payload trace\n\n"
            "No hook payloads captured yet. Run a public command in Cursor with project hooks enabled.\n"
        )
    parts = ["# Hook payload trace", "", f"Entries: {len(entries)}", ""]
    parts.extend(format_payload_trace_entry(entry) for entry in entries)
    return "\n".join(parts)


def _rewrite_payload_trace_summary() -> None:
    HOOK_PAYLOAD_SUMMARY.write_text(
        format_payload_trace_report(load_payload_trace()),
        encoding="utf-8",
    )


def show_payload_trace() -> int:
    report = format_payload_trace_report(load_payload_trace())
    sys.stdout.write(report if report.endswith("\n") else report + "\n")
    return 0


def _payload(raw: str) -> dict[str, Any]:
    if not raw.strip():
        payload: dict[str, Any] = {}
    else:
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            return {"prompt": raw}
        payload = parsed if isinstance(parsed, dict) else {}
    prompt_env = os.environ.get("CURSOR_PROMPT", "").strip()
    if prompt_env and not _prompt_text(payload):
        payload = dict(payload)
        payload["prompt"] = prompt_env
    return payload


def _prompt_text(payload: dict[str, Any]) -> str:
    for key in ("prompt", "text", "user_prompt", "userPrompt"):
        value = payload.get(key)
        if isinstance(value, str) and value.strip():
            return value
    return ""


def observe_prompt(payload: dict[str, Any]) -> dict[str, Any] | None:
    payload = normalize_hook_payload(payload)
    command = command_in_text(_prompt_text(payload))
    if command is None:
        return None
    finish_run(kind="command")
    started = start_run(
        command,
        model=extract_model(payload),
        tokens=extract_tokens(payload),
        kind="command",
    )
    path = ROOT / started["path"]
    record = _load_record(path)
    if record and _merge_hook_usage(record, payload):
        _persist(path, record)
        started = record | {"path": started["path"]}
    return started


def observe_stop(payload: dict[str, Any]) -> dict[str, Any] | None:
    closed = finish_run(kind="command", hook_payload=payload)
    if closed is not None:
        return closed
    return _merge_into_latest_metrics(payload)


def observe_agent_response(payload: dict[str, Any]) -> dict[str, Any] | None:
    """Same usage fields as stop; deduped by generation_id."""
    return _merge_into_latest_metrics(payload)


def _shell_command(payload: dict[str, Any]) -> str:
    for key in ("command", "shell_command", "shellCommand"):
        value = payload.get(key)
        if isinstance(value, str):
            return value
    return ""


def observe_shell(payload: dict[str, Any], *, phase: str) -> dict[str, Any] | None:
    command_text = _shell_command(payload)
    matches_push = bool(PUSH_SCRIPT.search(command_text))
    ado_open = any(entry.get("kind") == "ado" for entry in _open_runs())
    if phase == "start" and not matches_push:
        return None
    if phase == "finish" and not matches_push and not ado_open:
        return None
    if phase == "start":
        match = REGISTER_ARG.search(command_text)
        record = start_run(ADO_PUSH, model=extract_model(payload), tokens=extract_tokens(payload), kind="ado")
        if match:
            record_path = ROOT / record["path"]
            stored = _load(record_path)
            stored["register"] = match.group(1).strip('"')
            _write(record_path, stored)
        return record
    register = None
    runs = _open_runs()
    for entry in reversed(runs):
        if entry.get("kind") == "ado":
            stored = _load(ROOT / entry["path"])
            raw = stored.get("register")
            if isinstance(raw, str) and raw.strip():
                register = Path(raw)
            break
    status = ""
    exit_code = payload.get("exit_code", payload.get("exitCode"))
    if exit_code in (0, "0"):
        status = "COMPLETE"
    elif exit_code is not None:
        status = "FAIL"
    return finish_run(
        kind="ado",
        register=register,
        workflow_status=status,
        model=extract_model(payload),
        tokens=extract_tokens(payload),
    )


def run_lifecycle_validation() -> dict[str, Any]:
    """Simulate early finish → capture merge → refresh and return evidence dict."""
    raw_payload = {
        "model": "cursor-test-model",
        "model_id": "test-model-id",
        "input_tokens": 5000,
        "output_tokens": 1200,
    }
    register = ROOT / "artifacts" / "intake" / ".pipeline" / "_lifecycle-validation-open-dq.json"
    register.parent.mkdir(parents=True, exist_ok=True)
    register.write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "command": "/generate-user-stories-from-transcript",
                "run_date": "2026-10-30",
                "register_path": str(register),
                "items": [],
            }
        ),
        encoding="utf-8",
    )
    started = observe_prompt({"prompt": "/generate-user-stories-from-transcript"})
    blocked = finish_run(kind="command", register=register, workflow_status="BLOCKED")
    trace_entry = capture_raw_hook_payload("stop", raw_payload)
    merged = apply_hook_usage_from_payload(raw_payload, "stop")
    refreshed = refresh_latest(register=register, workflow_status="COMPLETE")
    target = refreshed or blocked or started or {}
    final_path = ROOT / str(target.get("path", ""))
    final_record = _load(final_path) if final_path.is_file() else {}
    report = {
        "raw_hook_payload": raw_payload,
        "raw_trace_present": trace_entry.get("present"),
        "merged_metrics_record": {
            "model": (merged or {}).get("model"),
            "prompt_tokens": (merged or {}).get("prompt_tokens"),
            "completion_tokens": (merged or {}).get("completion_tokens"),
            "total_tokens": (merged or {}).get("total_tokens"),
            "path": (merged or {}).get("path"),
        },
        "final_metrics_json_path": str(final_path.relative_to(ROOT)) if final_path.is_file() else "",
        "final_metrics_record": final_record,
    }
    out = METRICS_DIR / "lifecycle-validation.json"
    _write_json(out, report)
    _write_text(
        METRICS_DIR / "lifecycle-validation.md",
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
    )
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)

    start = sub.add_parser("start")
    start.add_argument("--command", required=True)
    start.add_argument("--model", default="")
    start.add_argument("--kind", default="command")

    finish = sub.add_parser("finish")
    finish.add_argument("--kind", default="command")
    finish.add_argument("--register", type=Path, default=None)
    finish.add_argument("--csv", type=Path, default=None)
    finish.add_argument("--workflow-status", default="")
    finish.add_argument("--model", default="")

    hook = sub.add_parser("hook")
    hook.add_argument("event", choices=("prompt", "stop", "response", "shell-start", "shell-finish"))

    capture = sub.add_parser("capture-payload")
    capture.add_argument(
        "--event",
        required=True,
        choices=("beforeSubmitPrompt", "stop", "afterAgentResponse"),
    )

    show_trace = sub.add_parser("show-payload-trace")
    validate = sub.add_parser("validate-lifecycle")

    args = parser.parse_args(argv)
    if args.action == "start":
        record = start_run(args.command, model=args.model or None, kind=args.kind)
        print(record["path"])
        return 0
    if args.action == "finish":
        record = finish_run(
            kind=args.kind or None,
            register=args.register,
            csv_path=args.csv,
            workflow_status=args.workflow_status,
            model=args.model or None,
        )
        if record is None:
            print("no open workflow metrics run")
            return 0
        sys.stdout.write(format_summary(record))
        return 0
    if args.action == "capture-payload":
        raw = sys.stdin.read()
        try:
            payload = json.loads(raw) if raw.strip() else {}
        except json.JSONDecodeError:
            payload = {}
        if not isinstance(payload, dict):
            payload = {}
        capture_raw_hook_payload(args.event, payload)
        return 0
    if args.action == "show-payload-trace":
        return show_payload_trace()
    if args.action == "validate-lifecycle":
        report = run_lifecycle_validation()
        sys.stdout.write(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
        return 0
    payload = _payload(sys.stdin.read())
    if args.event == "prompt":
        observe_prompt(payload)
    elif args.event == "stop":
        observe_stop(payload)
    elif args.event == "response":
        observe_agent_response(payload)
    elif args.event == "shell-start":
        observe_shell(payload, phase="start")
    else:
        observe_shell(payload, phase="finish")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
