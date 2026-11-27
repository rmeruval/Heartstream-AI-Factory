#!/usr/bin/env node
// PreToolUse(Bash): fail closed (exit 2) when staged canonical docs break artifact policy on git commit/push.
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { checkText } from "./lib/artifact-policy.mjs";
import { readInput } from "./lib/io.mjs";

const { data } = readInput();
const command = String(data.tool_input?.command || "");
const isCommit = /\bgit\s+commit\b/.test(command);
const isPush = /\bgit\s+push\b/.test(command);
if (data.tool_name !== "Bash" || !(isCommit || isPush)) process.exit(0);

const root = process.env.CLAUDE_PROJECT_DIR || data.cwd || process.cwd();
const policy = JSON.parse(
  fs.readFileSync(path.join(root, ".claude/hooks/artifact-policy.json"), "utf8"),
);

function git(args) {
  const r = spawnSync("git", args, { cwd: root, encoding: "utf8" });
  return r.status === 0 ? r.stdout.split("\n").filter(Boolean) : [];
}

const files = new Set(git(["diff", "--cached", "--name-only"]));
if (isPush) for (const f of git(["diff", "--name-only", "@{push}..HEAD"])) files.add(f);

const findings = [];
for (const f of files) {
  if (!f.endsWith(".md")) continue;
  if (!policy.canonicalDocPrefixes.some((p) => f.startsWith(p)) && !f.includes("docs/sprint")) continue;
  const full = path.join(root, f);
  if (!fs.existsSync(full)) continue;
  const fileFindings = checkText(fs.readFileSync(full, "utf8"), policy);
  if (fileFindings.length) findings.push(`${f}: ${fileFindings.join("; ")}`);
}

if (findings.length) {
  process.stderr.write(`Artifact policy blocked git operation: ${findings.join(" | ")}\n`);
  process.exit(2);
}
process.exit(0);
