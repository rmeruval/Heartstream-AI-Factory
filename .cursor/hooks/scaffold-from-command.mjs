#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
const prompt = process.env.CURSOR_PROMPT || "";
const root = process.cwd();
function ensure(p) {
  fs.mkdirSync(p, { recursive: true });
  const gk = path.join(p, ".gitkeep");
  if (!fs.existsSync(gk)) fs.writeFileSync(gk, "");
}
if (/\/(generate-user-stories-from-transcript|generate-test-cases-from-user-stories|evaluate-user-stories|execute-test-steps-playwright|create-test-data)/.test(prompt)) {
  ensure(path.join(root, "artifacts/audit"));
  ensure(path.join(root, "artifacts/intake"));
  ensure(path.join(root, "docs/intake"));
  ensure(path.join(root, "docs/harness"));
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
