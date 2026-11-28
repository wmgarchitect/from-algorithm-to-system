"""The package stays typed, linted and formatted."""

import subprocess
import sys


def tool(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", *args], capture_output=True, text=True
    )


def test_mypy_strict():
    result = tool("mypy")
    assert result.returncode == 0, result.stdout


def test_ruff_check_and_format():
    assert (
        tool("ruff", "check", "--no-cache", "ifc_auditor").returncode
        == 0
    )
    assert (
        tool(
            "ruff", "format", "--no-cache", "--check", "ifc_auditor"
        ).returncode
        == 0
    )
