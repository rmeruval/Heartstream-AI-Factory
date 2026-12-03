import difflib
import pathlib

root = pathlib.Path(r"c:\Users\314653\Documents\HEARTSTREAM-PHILIPS")
out = root / "artifacts" / ".pipeline" / "kit-command-diff.txt"
names = [
    "generate-user-stories-from-transcript.md",
    "generate-test-cases-from-user-stories.md",
    "evaluate-user-stories.md",
    "execute-test-steps-playwright.md",
]


def norm(text: str) -> list[str]:
    text = text.replace(".cursor/", "KIT/").replace(".claude/", "KIT/")
    text = text.replace("Cursor execution mode", "EXECUTION MODE")
    text = text.replace("Claude execution mode", "EXECUTION MODE")
    return text.splitlines()


chunks: list[str] = []
for name in names:
    a = (root / ".cursor" / "commands" / name).read_text(encoding="utf-8")
    b = (root / ".claude" / "commands" / name).read_text(encoding="utf-8")
    diff = list(
        difflib.unified_diff(
            norm(a),
            norm(b),
            fromfile="cursor/" + name,
            tofile="claude/" + name,
            lineterm="",
            n=0,
        )
    )
    adds = [line[1:] for line in diff if line.startswith("+") and not line.startswith("+++")]
    dels = [line[1:] for line in diff if line.startswith("-") and not line.startswith("---")]
    hunks = sum(1 for line in diff if line.startswith("@@"))
    chunks.append("=" * 80)
    chunks.append(
        f"{name} hunks={hunks} cursor_only={len(dels)} claude_only={len(adds)}"
    )
    chunks.append("--- CURSOR ONLY ---")
    chunks.extend(dels)
    chunks.append("--- CLAUDE ONLY ---")
    chunks.extend(adds)

out.write_text("\n".join(chunks), encoding="utf-8")
print(f"wrote {out} lines={len(chunks)}")
