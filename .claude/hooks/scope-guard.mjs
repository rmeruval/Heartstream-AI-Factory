#!/usr/bin/env node
// PreToolUse(Write|Edit): enforce secrets denial, harness ownership and per-agent write scope (exit 2 blocks).
// MultiEdit was removed from the matcher 2026-11-05: confirmed absent from this session's tool list, absent
// from ToolSearch, and never emitted as a tool_name in live PreToolUse/PostToolUse capture on build 2.1.317
// (separate Edit calls each report tool_name "Edit"). See cursor-to-claude-hook-validation.md §8.
import fs from "node:fs";
import path from "node:path";
import { readInput, toPosix } from "./lib/io.mjs";

const { data } = readInput();
const target = data.tool_input?.file_path;
if (!target) process.exit(0);

const root = toPosix(process.env.CLAUDE_PROJECT_DIR || data.cwd || process.cwd());
let rel = toPosix(path.isAbsolute(target) ? path.relative(root, target) : target);
if (rel.startsWith("../")) process.exit(0);
rel = rel.replace(/^\.\//, "");

function globToRegex(glob) {
  let out = "";
  let depth = 0;
  for (let i = 0; i < glob.length; i++) {
    const c = glob[i];
    if (c === "*") {
      if (glob[i + 1] === "*") {
        i++;
        if (glob[i + 1] === "/") {
          i++;
          out += "(?:.*/)?";
        } else out += ".*";
      } else out += "[^/]*";
    } else if (c === "{") {
      depth++;
      out += "(?:";
    } else if (c === "}" && depth > 0) {
      depth--;
      out += ")";
    } else if (c === "," && depth > 0) out += "|";
    else if (c === "?") out += "[^/]";
    else out += c.replace(/[.+^$()|[\]\\]/g, "\\$&");
  }
  return new RegExp(`^${out}$`);
}
const matches = (globs) => (globs || []).some((g) => globToRegex(g).test(rel));

function block(msg) {
  process.stderr.write(`scope-guard: ${msg}\n`);
  process.exit(2);
}

const scope = JSON.parse(fs.readFileSync(path.join(root, ".claude/hooks/scope.json"), "utf8"));
const agent = data.agent_type;

if (scope.defaults?.deny_secrets && /(^|\/)\.env(\.|$)/.test(rel)) block(`secret file write denied: ${rel}`);
if (matches(["docs/harness/**"]) && agent !== "harness-updater") {
  block("docs/harness/** is written only by harness-updater");
}

const entry = agent && scope.agents?.[agent];
if (entry) {
  if (matches(entry.deny)) block(`${agent} may not write ${rel}`);
  if ((entry.write || []).length === 0 || !matches(entry.write)) block(`${agent} may not write ${rel} (outside allowlist)`);
}
process.exit(0);
