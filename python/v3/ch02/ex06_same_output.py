"""Before and after a refactoring, compare what the program prints."""

import subprocess
import sys


def output_of(script):
    run = subprocess.run(
        [sys.executable, script],
        capture_output=True,
        text=True,
        check=True,
    )
    return run.stdout.splitlines()


before = output_of("ex01_area_v1.py")
after = output_of("ex04_area_v2.py")
print(f"{len(before)} lines before, {len(after)} after")
print("same output" if before == after else "DIFFERENT")
