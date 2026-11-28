"""Command line: ifc-auditor [-v | -vv] MODEL.json [REPORT.csv]

Also: ifc-auditor --version, or python -m ifc_auditor ...
"""

import logging
import sys

from . import __version__
from .audit import audit
from .errors import AuditError
from .model import load_model
from .report import format_report, write_report_csv

LEVELS = {0: logging.WARNING, 1: logging.INFO, 2: logging.DEBUG}


def setup_logging(verbosity: int) -> None:
    """Send log messages to stderr; more detail with -v and -vv."""
    logging.basicConfig(
        level=LEVELS[min(verbosity, 2)],
        format="%(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
        force=True,
    )


def main(argv: list[str]) -> int:
    if argv == ["--version"]:
        print(f"ifc-auditor {__version__}")
        return 0
    verbosity = argv.count("-v") + 2 * argv.count("-vv")
    args = [a for a in argv if a not in ("-v", "-vv")]
    if len(args) not in (1, 2):
        print("usage: ifc-auditor [-v | -vv] MODEL.json [REPORT.csv]")
        return 2
    setup_logging(verbosity)
    try:
        issues = audit(load_model(args[0]))
    except AuditError as err:
        print(f"error: {err}")
        return 1
    print(f"ifc-auditor {__version__}")
    print(format_report(issues))
    if len(args) == 2:
        print(f"written: {write_report_csv(issues, args[1])}")
    return 0


def run() -> None:
    """Entry point for the installed ifc-auditor command."""
    sys.exit(main(sys.argv[1:]))


if __name__ == "__main__":
    run()
