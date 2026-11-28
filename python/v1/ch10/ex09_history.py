"""Read a repository's history from Python with git log."""

import subprocess
import sys
from collections import Counter


def subjects(repo: str) -> list[str]:
    """Return commit subjects, newest first."""
    result = subprocess.run(
        ["git", "log", "--format=%s"], cwd=repo,
        capture_output=True, text=True, check=True,
    )
    return result.stdout.splitlines()


lines = subjects(sys.argv[1])
print(len(lines), "commits")
words = Counter(line.split()[0] for line in lines)
print(words.most_common(3))
