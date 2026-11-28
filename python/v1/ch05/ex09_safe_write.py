"""Write to a temporary file, then replace: never half a report."""
import os
from pathlib import Path


def write_text_safely(path, text):
    """Write text so that path holds either the old or new content."""
    path = Path(path)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(text, encoding="utf-8")
    os.replace(temp, path)


report = Path("out", "report.txt")
report.parent.mkdir(exist_ok=True)
write_text_safely(report, "3 issue(s)\n")
write_text_safely(report, "2 issue(s)\n")
print(report.read_text(encoding="utf-8"), end="")
print(sorted(p.name for p in report.parent.glob("report*")))
