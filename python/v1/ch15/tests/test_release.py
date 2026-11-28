"""Release housekeeping: the changelog and the release notes."""

import subprocess
import sys
from pathlib import Path

from ifc_auditor import __version__


def test_changelog_has_an_entry_for_this_version():
    text = Path("CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{__version__}]" in text


def test_release_notes_are_cut_from_the_changelog():
    result = subprocess.run(
        [sys.executable, "scripts/release_notes.py", "v0.13.0"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.startswith("### Breaking changes\n")
    assert "## [0.12.0]" not in result.stdout
