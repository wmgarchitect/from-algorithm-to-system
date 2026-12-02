"""Every example prints exactly what the chapter shows."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
CASES = sorted((HERE / "expected").glob("*.txt"))
ENV = dict(os.environ, PYTHONHASHSEED="0", PYTHONDONTWRITEBYTECODE="1")
MARK = "Traceback (most recent call last):"


@pytest.mark.parametrize("expected", CASES, ids=lambda p: p.stem)
def test_example_output(expected):
    result = subprocess.run(
        [sys.executable, expected.stem],
        cwd=HERE,
        capture_output=True,
        text=True,
        env=ENV,
    )
    want = expected.read_text()
    if MARK in want:
        # caret lines in tracebacks differ between Python versions:
        # compare the normal output and the final error line only
        head = want.split(MARK)[0]
        assert result.stdout == head
        assert (
            result.stderr.strip().splitlines()[-1]
            == want.strip().splitlines()[-1]
        )
    else:
        assert result.stdout + result.stderr == want
