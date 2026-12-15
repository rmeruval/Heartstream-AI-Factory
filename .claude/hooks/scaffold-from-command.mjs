#!/usr/bin/env node
// UserPromptSubmit: create factory directories when a public command is named.
import fs from "node:fs";
import path from "node:path";
import { readInput } from "./lib/io.mjs";

const { data } = readInput();
const prompt = String(data.prompt || "");
const root = process.env.CLAUDE_PROJECT_DIR || data.cwd || process.cwd();

function ensure(p) {
  fs.mkdirSync(p, { recursive: true });
  const gk = path.join(p, ".gitkeep");
  if (!fs.existsSync(gk)) fs.writeFileSync(gk, "");
}

if (/\/(generate-user-stories-from-transcript|generate-test-cases-from-user-stories|evaluate-user-stories|execute-test-steps-playwright|create-test-data)/.test(prompt)) {
  for (const d of ["artifacts/audit", "artifacts/intake", "docs/intake", "docs/harness"]) {
    ensure(path.join(root, d));
  }
}

if (/\/generate-user-stories-from-transcript/.test(prompt)) {
  ensure(path.join(root, "artifacts/intake/user_stories"));
}
if (/\/generate-test-cases-from-user-stories/.test(prompt)) {
  ensure(path.join(root, "artifacts/intake/test_cases"));
}
if (/\/execute-test-steps-playwright/.test(prompt)) {
  ensure(path.join(root, "artifacts/intake/execution_results"));
}
if (/\/create-test-data/.test(prompt)) {
  ensure(path.join(root, "artifacts/intake/test_data"));
}
process.exit(0);

