#!/usr/bin/env node
/**
 * Move Cursor plans for this workspace out of ~/.cursor/plans into .cursor/plans.
 * Cursor still creates every plan in the home folder. This hook runs at session
 * start and at the end of a turn, claims plans that belong to this checkout,
 * sets isProject: true, and removes the home copy.
 * Never blocks the agent.
 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const TWO_HOURS_MS = 2 * 60 * 60 * 1000;
const JUST_WRITTEN_MS = 3 * 60 * 1000;

function readStdin() {
  try {
    return fs.readFileSync(0, "utf8");
  } catch {
    return "";
  }
}

function projectSlug(dir) {
  const resolved = path.resolve(dir);
  const drive = resolved.replace(/^([A-Za-z]):/, (_, letter) => letter.toLowerCase());
  return drive.replace(/[\\/]/g, "-");
}

function slugMatchesWorkspace(candidate, workspaceSlug) {
  if (candidate === workspaceSlug) return true;
  const escaped = workspaceSlug.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  return new RegExp(`^${escaped}-\\d+$`).test(candidate);
}

function markProject(text) {
  const newline = text.includes("\r\n") ? "\r\n" : "\n";
  const lines = text.split(/\r?\n/);
  if (lines[0] !== "---") {
    return `---${newline}isProject: true${newline}---${newline}${text}`;
  }
  let end = -1;
  for (let i = 1; i < lines.length; i += 1) {
    if (lines[i] === "---") {
      end = i;
      break;
    }
  }
  if (end === -1) {
    return `---${newline}isProject: true${newline}---${newline}${text}`;
  }
  let seen = false;
  for (let i = 1; i < end; i += 1) {
    if (/^isProject\s*:/.test(lines[i])) {
      lines[i] = "isProject: true";
      seen = true;
    }
  }
  if (!seen) lines.splice(end, 0, "isProject: true");
  return lines.join(newline);
}

function loadState(statePath, now) {
  try {
    const parsed = JSON.parse(fs.readFileSync(statePath, "utf8"));
    const since = Number(parsed.since);
    const claimed = Array.isArray(parsed.claimed) ? parsed.claimed.filter((name) => typeof name === "string") : [];
    if (Number.isFinite(since)) return { since, claimed };
  } catch {
    // First run records "now" so older home-folder plans stay where they are.
  }
  return { since: now, claimed: [] };
}

function saveState(statePath, state) {
  fs.mkdirSync(path.dirname(statePath), { recursive: true });
  fs.writeFileSync(statePath, `${JSON.stringify(state, null, 2)}\n`, "utf8");
}

function transcriptMtimes(slugName) {
  const base = path.join(os.homedir(), ".cursor", "projects", slugName, "agent-transcripts");
  if (!fs.existsSync(base)) return [];
  const times = [];
  for (const entry of fs.readdirSync(base, { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;
    try {
      times.push(fs.statSync(path.join(base, entry.name)).mtimeMs);
    } catch {
      // A transcript dir can disappear while we scan.
    }
  }
  return times;
}

function closestProject(planMtime) {
  const base = path.join(os.homedir(), ".cursor", "projects");
  if (!fs.existsSync(base)) return null;
  let best = null;
  for (const entry of fs.readdirSync(base, { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;
    for (const mtime of transcriptMtimes(entry.name)) {
      const dist = Math.abs(mtime - planMtime);
      if (!best || dist < best.dist) best = { slug: entry.name, dist };
    }
  }
  return best;
}

function mentionsForeignRoot(text, root) {
  const normRoot = path.resolve(root).toLowerCase();
  const found = text.match(/[A-Za-z]:\\[^\s`)'"]+|\/Users\/[^\s`)'"]+/g) || [];
  for (const raw of found) {
    const cleaned = raw.replace(/[),.;:]+$/, "");
    let resolved = cleaned;
    try {
      resolved = path.resolve(cleaned);
    } catch {
      continue;
    }
    if (!resolved.toLowerCase().startsWith(normRoot)) return true;
  }
  return false;
}

function mentionsThisRoot(text, root) {
  const norm = path.resolve(root).toLowerCase();
  const slash = norm.replaceAll("\\", "/");
  const back = norm.replaceAll("/", "\\");
  const lower = text.toLowerCase();
  return lower.includes(norm) || lower.includes(slash) || lower.includes(back);
}

function otherWorkspaceActiveSince(workspaceSlug, sinceMs) {
  const base = path.join(os.homedir(), ".cursor", "projects");
  if (!fs.existsSync(base)) return false;
  for (const entry of fs.readdirSync(base, { withFileTypes: true })) {
    if (!entry.isDirectory() || slugMatchesWorkspace(entry.name, workspaceSlug)) continue;
    for (const mtime of transcriptMtimes(entry.name)) {
      if (mtime >= sinceMs) return true;
    }
  }
  return false;
}

function belongsHere(text, planName, planMtime, state, workspaceSlug, root, now) {
  if (state.claimed.includes(planName)) return true;
  if (planMtime < state.since) return false;
  if (mentionsForeignRoot(text, root)) return false;
  if (mentionsThisRoot(text, root)) return true;
  const closest = closestProject(planMtime);
  if (closest && closest.dist <= TWO_HOURS_MS && slugMatchesWorkspace(closest.slug, workspaceSlug)) {
    return true;
  }
  const age = now - planMtime;
  return age <= JUST_WRITTEN_MS && !otherWorkspaceActiveSince(workspaceSlug, planMtime - 15000);
}

function relocate(root) {
  const now = Date.now();
  const workspaceSlug = projectSlug(root);
  const statePath = path.join(os.homedir(), ".cursor", "projects", workspaceSlug, "plan-relocate-state.json");
  const state = loadState(statePath, now);
  const homeDir = path.join(os.homedir(), ".cursor", "plans");
  const destDir = path.join(root, ".cursor", "plans");
  if (!fs.existsSync(homeDir)) {
    saveState(statePath, state);
    return;
  }
  fs.mkdirSync(destDir, { recursive: true });
  const moved = [];
  for (const entry of fs.readdirSync(homeDir, { withFileTypes: true })) {
    if (!entry.isFile() || !entry.name.endsWith(".plan.md")) continue;
    if (entry.name !== path.basename(entry.name)) continue;
    const source = path.join(homeDir, entry.name);
    let stat;
    let text;
    try {
      stat = fs.statSync(source);
      text = fs.readFileSync(source, "utf8").replace(/^\uFEFF/, "");
    } catch {
      continue;
    }
    if (!belongsHere(text, entry.name, stat.mtimeMs, state, workspaceSlug, root, now)) continue;
    const dest = path.join(destDir, entry.name);
    const next = markProject(text);
    try {
      if (fs.existsSync(dest)) {
        const current = fs.readFileSync(dest, "utf8");
        const destMtime = fs.statSync(dest).mtimeMs;
        if (markProject(current) !== next && stat.mtimeMs >= destMtime) {
          fs.writeFileSync(dest, next, "utf8");
        }
      } else {
        fs.writeFileSync(dest, next, "utf8");
      }
      fs.unlinkSync(source);
    } catch (error) {
      process.stderr.write(`relocate-plans: left ${entry.name} in the home folder (${error.message})\n`);
      continue;
    }
    if (!state.claimed.includes(entry.name)) state.claimed.push(entry.name);
    moved.push(entry.name);
  }
  saveState(statePath, state);
  if (moved.length) {
    process.stderr.write(`relocate-plans: stored ${moved.join(", ")} in .cursor/plans\n`);
  }
}

readStdin();
try {
  relocate(process.cwd());
} catch (error) {
  process.stderr.write(`relocate-plans: ${error.message}\n`);
}
process.stdout.write("{}\n");
process.exit(0);
