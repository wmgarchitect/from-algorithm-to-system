"""Print one version's section of CHANGELOG.md, for release notes.

Usage: python scripts/release_notes.py v0.14.0
"""

import sys
from pathlib import Path


def section(changelog: str, version: str) -> str:
    """Return the text under '## [version]' up to the next '## '."""
    lines = changelog.splitlines()
    heading = f"## [{version.removeprefix('v')}]"
    starts = [
        i for i, line in enumerate(lines) if line.startswith(heading)
    ]
    if not starts:
        raise SystemExit(f"error: {heading} not found in CHANGELOG.md")
    body = []
    for line in lines[starts[0] + 1 :]:
        if line.startswith("## "):
            break
        body.append(line)
    return "\n".join(body).strip() + "\n"


if __name__ == "__main__":
    text = Path("CHANGELOG.md").read_text(encoding="utf-8")
    print(section(text, sys.argv[1]), end="")
