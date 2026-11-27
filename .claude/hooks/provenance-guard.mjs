#!/usr/bin/env node
/**
 * Claude Code hook: PostToolUse (matcher: Write|Edit) — provenance / anti-invention gate.
 *
 * Adapted from `factory claude/hooks/provenance-guard.mjs` (claude-format-compliance-report.md
 * #18) to HeartStream's actual governance mechanism, not the reference's generic docs/ paths
 * (which do not exist in this repo): rule 22 (behavior-provenance-and-anti-invention) and rule 10
 * (the completion banner is legal only when workflow_status is COMPLETE and every blocking Open
 * DQ row is answered or waived).
 *
 * MODE: ADVISORY ONLY (always exits 0). HeartStream's seven public commands have not yet run
 * end-to-end inside Claude Code (see cursor-to-claude-p4-parity-report.md). A new PostToolUse
 * hook that could BLOCK an artifact write, before that end-to-end validation exists, risks
 * stopping a legitimate run on a false positive this hook cannot yet be proven not to produce.
 * Promote the check below to `process.exit(2)` only after an operator-approved live run confirms
 * no false positive, per cursor-to-claude-remediation-plan.md.
 *
 * Check: a written/edited artifact under artifacts/audit/ or artifacts/intake/ that contains the
 * completion banner text ("✅" + "complete") is cross-checked against any open-dq.json file in the
 * same artifacts/intake/ directory for the same date-slug. An open row with `blocking: true` and
 * `status: open` alongside a completion claim is exactly what rule 10 forbids.
 */
import { readFileSync, existsSync, readdirSync } from "fs";
import { dirname, basename, join } from "path";

function readStdinSync() {
  try {
    return readFileSync(0, "utf8");
  } catch {
    return "";
  }
}

let input = {};
try {
  input = JSON.parse(readStdinSync() || "{}");
} catch {
  process.exit(0);
}

const filePath = String(input?.tool_input?.file_path || input?.tool_input?.path || "");
const rel = filePath.replace(/\\/g, "/");

const inScope = /\/artifacts\/(audit|intake)\//.test(rel) || /^artifacts\/(audit|intake)\//.test(rel);
const isMarkdown = rel.toLowerCase().endsWith(".md");
if (!inScope || !isMarkdown || !existsSync(filePath)) process.exit(0);

let content = "";
try {
  content = readFileSync(filePath, "utf8");
} catch {
  process.exit(0);
}

const claimsComplete = /✅[^\n]*complete/i.test(content) || /\bworkflow_status\s*:\s*COMPLETE\b/.test(content);
if (!claimsComplete) process.exit(0);

// Find sibling *-open-dq*.json files in the same directory and check for an open blocking row.
let openBlocking = false;
let checkedAny = false;
try {
  const dir = dirname(filePath);
  for (const name of readdirSync(dir)) {
    if (!/open-dq.*\.json$/i.test(name)) continue;
    checkedAny = true;
    try {
      const reg = JSON.parse(readFileSync(join(dir, name), "utf8"));
      const rows = Array.isArray(reg) ? reg : Array.isArray(reg?.items) ? reg.items : [];
      if (rows.some((r) => r && r.blocking === true && r.status === "open")) {
        openBlocking = true;
      }
    } catch {
      // Unreadable register: advisory note below, not a block.
    }
  }
} catch {
  // Directory listing failed: fall through to the generic advisory note.
}

if (openBlocking) {
  process.stdout.write(
    `[provenance-guard] NOTE: ${basename(filePath)} claims completion but an Open DQ register in ` +
      "the same folder still has a row with blocking: true and status: open. Per rule 10, the " +
      "completion banner is legal only when every blocking row is answered or waived. This is " +
      "advisory only (see this hook's header) — verify before treating the run as COMPLETE.\n"
  );
} else if (!checkedAny) {
  process.stdout.write(
    `[provenance-guard] NOTE: ${basename(filePath)} claims completion but no Open DQ register ` +
      "(*-open-dq*.json) was found beside it to confirm the claim. Advisory only.\n"
  );
}

process.exit(0);
