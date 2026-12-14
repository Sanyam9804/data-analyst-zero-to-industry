"""Update BUILD_PROGRESS.md: python progress_log.py <phase_no> "<STATUS>" "<notes>" """
import sys, re
from lessonlib import ROOT
p = ROOT / "BUILD_PROGRESS.md"; t = p.read_text()
n, status, note = sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""
lines = t.splitlines()
for i, l in enumerate(lines):
    if re.match(rf"\| {n} \|", l):
        parts = [x.strip() for x in l.strip("|").split("|")][:2]
        lines[i] = f"| {n} | {parts[1]} | {status} |"
text = "\n".join(lines)
if "## Phase notes" not in text: text += "\n\n## Phase notes\n"
text += f"\n- **Phase {n} ({status})**: {note}"
p.write_text(text + "\n")
