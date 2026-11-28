"""Command line: ifc-auditor MODEL.json [REPORT.csv]

Also: ifc-auditor --version, or python -m ifc_auditor ...
"""

import sys

from . import __version__
from .audit import audit
from .errors import AuditError
from .model import load_model
from .report import format_report, write_report_csv


def main(argv: list[str]) -> int:
    if argv == ["--version"]:
        print(f"ifc-auditor {__version__}")
        return 0
    if len(argv) not in (1, 2):
        print("usage: ifc-auditor MODEL.json [REPORT.csv]")
        return 2
    try:
        issues = audit(load_model(argv[0]))
    except AuditError as err:
        print(f"error: {err}")
        return 1
    print(f"ifc-auditor {__version__}")
    print(format_report(issues))
    if len(argv) == 2:
        print(f"written: {write_report_csv(issues, argv[1])}")
    return 0


def run() -> None:
    """Entry point for the installed ifc-auditor command."""
    sys.exit(main(sys.argv[1:]))


if __name__ == "__main__":
    run()
