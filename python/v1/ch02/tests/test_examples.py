"""Every example prints exactly what the chapter shows."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
CASES = sorted((HERE / "expected").glob("*.txt"))
ENV = dict(os.environ, PYTHONHASHSEED="0", PYTHONDONTWRITEBYTECODE="1")


@pytest.mark.parametrize("expected", CASES, ids=lambda p: p.stem)
def test_example_output(expected):
    result = subprocess.run([sys.executable, expected.stem], cwd=HERE,
                            capture_output=True, text=True, env=ENV)
    assert result.stdout + result.stderr == expected.read_text()
