import difflib
import pathlib

root = pathlib.Path(r"c:\Users\314653\Documents\HEARTSTREAM-PHILIPS")
rels = [
    "user-story-from-transcript/SKILL.md",
    "msd-test-cases-from-user-stories/SKILL.md",
    "heartstream-gxp-impact/SKILL.md",
    "heartstream-fit-gap/SKILL.md",
    "heartstream-user-story-type/SKILL.md",
    "work-item-mapping/SKILL.md",
    "playwright-steps-from-msd-cases/SKILL.md",
    "user-story-evaluation/SKILL.md",
]


def norm(text: str) -> list[str]:
    return (
        text.replace(".cursor/", "KIT/")
        .replace(".claude/", "KIT/")
        .replace(".mdc", ".md")
        .splitlines()
    )


out = []
for rel in rels:
    a = (root / ".cursor" / "skills" / rel).read_text(encoding="utf-8")
    b = (root / ".claude" / "skills" / rel).read_text(encoding="utf-8")
    diff = list(difflib.unified_diff(norm(a), norm(b), lineterm="", n=0))
    dels = [line[1:].strip() for line in diff if line.startswith("-") and not line.startswith("---")]
    adds = [line[1:].strip() for line in diff if line.startswith("+") and not line.startswith("+++")]
    out.append("=" * 70)
    out.append(f"{rel} cursor_only={len(dels)} claude_only={len(adds)}")
    out.append("-- cursor --")
    out.extend(dels[:25])
    out.append("-- claude --")
    out.extend(adds[:25])

path = root / "artifacts" / ".pipeline" / "skill-diff.txt"
path.write_text("\n".join(out), encoding="utf-8")
print(path)
