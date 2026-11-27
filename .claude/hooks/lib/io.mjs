import fs from "node:fs";

export function readInput() {
  const raw = fs.readFileSync(0, "utf8");
  try {
    return { raw, data: raw.trim() ? JSON.parse(raw) : {} };
  } catch {
    return { raw, data: {} };
  }
}

export function toPosix(p) {
  return String(p || "").replace(/\\/g, "/");
}
