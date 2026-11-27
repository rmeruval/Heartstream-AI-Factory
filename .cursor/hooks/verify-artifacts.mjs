#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { checkText } from "./lib/artifact-policy.mjs";

function respond(payload) {
  process.stdout.write(`${JSON.stringify(payload)}\n`);
}

const policy = JSON.parse(fs.readFileSync(path.join(process.cwd(), ".cursor/hooks/artifact-policy.json"), "utf8"));
const staged = process.env.STAGED_FILES;
if (!staged) {
  respond({ permission: "allow" });
  process.exit(0);
}
const findings = [];
for (const f of staged.split("\n").filter(Boolean)) {
  if (!f.endsWith(".md")) continue;
  if (!policy.canonicalDocPrefixes.some((p) => f.startsWith(p)) && !f.includes("docs/sprint")) continue;
  const text = fs.readFileSync(f, "utf8");
  const fileFindings = checkText(text, policy);
  if (fileFindings.length) findings.push(`${f}: ${fileFindings.join("; ")}`);
}
if (findings.length) {
  const message = findings.join(" | ");
  process.stderr.write(`${message}\n`);
  respond({
    permission: "deny",
    user_message: message,
    agent_message: message,
  });
  process.exit(0);
}
respond({ permission: "allow" });
process.exit(0);
