"""A decision log in the repository: one Markdown file per decision."""

from pathlib import Path


def headline(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0].removeprefix("# ")
    status = next(ln for ln in lines if ln.startswith("Status:"))
    return title, status.removeprefix("Status: ")


for path in sorted(Path("decisions").glob("*.md")):
    title, status = headline(path)
    print(f"{status:<24} {title}")
