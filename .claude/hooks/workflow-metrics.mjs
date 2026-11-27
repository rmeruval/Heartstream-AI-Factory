#!/usr/bin/env node
// Adapter from Claude hook payloads to scripts/workflow_metrics.py. Never blocks (always exit 0).
// Usage: node workflow-metrics.mjs <prompt|stop|response|shell-start|shell-finish>
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { readInput } from "./lib/io.mjs";

const event = process.argv[2] || "prompt";
const { data } = readInput();
const root = process.env.CLAUDE_PROJECT_DIR || data.cwd || process.cwd();

// Claude has no usage field in the payload; sum assistant usage from the transcript JSONL.
function usageFromTranscript(file) {
  if (!file || !fs.existsSync(file)) return {};
  const total = { input_tokens: 0, output_tokens: 0, cache_read_tokens: 0, cache_write_tokens: 0 };
  let model;
  let seen = false;
  for (const line of fs.readFileSync(file, "utf8").split("\n")) {
    if (!line.trim()) continue;
    let rec;
    try {
      rec = JSON.parse(line);
    } catch {
      continue;
    }
    const msg = rec.message;
    if (!msg || msg.role !== "assistant" || !msg.usage) continue;
    seen = true;
    total.input_tokens += msg.usage.input_tokens || 0;
    total.output_tokens += msg.usage.output_tokens || 0;
    total.cache_read_tokens += msg.usage.cache_read_input_tokens || 0;
    total.cache_write_tokens += msg.usage.cache_creation_input_tokens || 0;
    if (msg.model && !msg.model.startsWith("<")) model = msg.model;
  }
  return seen ? { model, usage: total, generation_id: `${data.session_id}:${total.output_tokens}` } : {};
}

// Confirmed by live hook capture on 2026-11-05 (see cursor-to-claude-hook-validation.md §7):
//   - PostToolUse fires only when the tool call did NOT fail. For Bash this means the command's
//     own exit code was 0, or the harness itself remapped a non-zero code to "not a failure"
//     (observed for `grep` with no matches: tool_response.returnCodeInterpretation = "No matches
//     found", no `error` field). Either way, PostToolUse is a genuine, not fabricated, success
//     signal for the tool call.
//   - PostToolUseFailure fires when the tool call failed: for Bash, a real non-zero exit with no
//     special-case remap (confirmed with `false` -> error "Exit code 1", and a compound command
//     ending `; exit 9` -> error "Exit code 9"); for other tools (Read, Grep, ...), a tool-level
//     error with no numeric code (e.g. "File does not exist...", "Path does not exist..."). The
//     payload carries `error` (string) and `is_interrupt` (bool), and no `tool_response`.
// So: PostToolUse -> exit_code 0 is real, not invented. PostToolUseFailure -> parse the real
// number out of `error` when present ("Exit code N"); otherwise there is no numeric code, and we
// say so rather than inventing one, while still recording that the tool failed.
const EXIT_CODE_IN_ERROR = /^Exit code (\d+)/;
const payload = { ...data };
if (event === "shell-start" || event === "shell-finish") {
  payload.command = data.tool_input?.command || "";
  if (event === "shell-finish") {
    if (data.hook_event_name === "PostToolUseFailure") {
      const match = EXIT_CODE_IN_ERROR.exec(String(data.error ?? ""));
      payload.exit_code = match ? Number(match[1]) : null;
      payload.tool_failed = true;
      payload.exit_code_source = match
        ? "parsed from PostToolUseFailure error text"
        : "PostToolUseFailure with no numeric exit code (non-Bash tool error, or none reported)";
    } else {
      payload.exit_code = 0;
      payload.tool_failed = false;
      payload.exit_code_source = "PostToolUse implies the tool call did not fail";
    }
  } else {
    // Start events have no outcome yet.
    payload.exit_code = null;
    payload.exit_code_source = "not applicable at start";
  }
}
if (event === "stop" || event === "response") Object.assign(payload, usageFromTranscript(data.transcript_path));

const CAPTURE = { prompt: "beforeSubmitPrompt", stop: "stop", response: "afterAgentResponse" };
const run = (args) =>
  spawnSync("python", ["scripts/workflow_metrics.py", ...args], {
    cwd: root,
    input: JSON.stringify(payload),
    encoding: "utf8",
  });

if (CAPTURE[event]) run(["capture-payload", "--event", CAPTURE[event]]);
const result = run(["hook", event]);
if (result.status !== 0 && result.stderr) process.stderr.write(result.stderr);
process.exit(0);
