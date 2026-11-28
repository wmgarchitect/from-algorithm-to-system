"""By hand: predict what each print shows, then run.

The script runs git in a new, empty temporary folder.
"""

import subprocess
import tempfile
from pathlib import Path


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", *args], cwd=repo, check=True,
                            capture_output=True, text=True)
    return result.stdout.rstrip()


with tempfile.TemporaryDirectory() as tmp:
    repo = Path(tmp)
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.name", "Reader")
    git(repo, "config", "user.email", "reader@example.com")
    levels = repo / "levels.txt"
    levels.write_text("L00\n", encoding="utf-8")
    print(git(repo, "status", "--short"))
    git(repo, "add", "levels.txt")
    print(git(repo, "status", "--short"))
    git(repo, "commit", "-q", "-m", "Add ground floor")
    levels.write_text("L00\nL01\n", encoding="utf-8")
    print(git(repo, "status", "--short"))
    git(repo, "switch", "-q", "-c", "upper-floors")
    git(repo, "commit", "-q", "-am", "Add L01")
    git(repo, "switch", "-q", "main")
    print(levels.read_text(encoding="utf-8").splitlines())
    print(len(git(repo, "log", "--oneline", "--all").splitlines()))
