#!/usr/bin/env node
/**
 * Start or finish a workflow metrics run. Never blocks the command.
 * Metric files are written by scripts/workflow_metrics.py.
 */
import { spawnSync } from "node:child_process";
import fs from "node:fs";

const event = process.argv[2] || "prompt";
const raw = fs.readFileSync(0, "utf8");

const CAPTURE_EVENT = {
  prompt: "beforeSubmitPrompt",
  stop: "stop",
  response: "afterAgentResponse",
};
if (CAPTURE_EVENT[event]) {
  spawnSync(
    "python",
    ["scripts/workflow_metrics.py", "capture-payload", "--event", CAPTURE_EVENT[event]],
    { input: raw.trim() ? raw : "{}", encoding: "utf8" },
  );
}

let hookInput = raw.trim() ? raw : "{}";
try {
  const parsed = JSON.parse(hookInput);
  if (!parsed.prompt && process.env.CURSOR_PROMPT) {
    parsed.prompt = process.env.CURSOR_PROMPT;
    hookInput = JSON.stringify(parsed);
  }
} catch {
  if (process.env.CURSOR_PROMPT) {
    hookInput = JSON.stringify({ prompt: process.env.CURSOR_PROMPT, raw: raw });
  }
}
const result = spawnSync(
  "python",
  ["scripts/workflow_metrics.py", "hook", event],
  { input: hookInput, encoding: "utf8" },
);

if (event === "shell-start") {
  process.stdout.write(`${JSON.stringify({ permission: "allow" })}\n`);
} else if (event === "prompt" || event === "stop" || event === "response" || event === "shell-finish") {
  process.stdout.write("{}\n");
}

if (result.status !== 0 && result.stderr) {
  process.stderr.write(result.stderr);
}
process.exit(0);
