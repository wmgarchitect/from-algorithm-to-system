"""The ifc-auditor command line."""

import argparse
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

from . import __version__
from .audit import audit
from .errors import AuditError
from .model import load_model
from .report import format_json, format_report, write_report_csv
from .rules import DEFAULT_RULES, Rule
from .settings import load_settings, rules_from_settings

EXIT_OK, EXIT_ISSUES, EXIT_USAGE, EXIT_INPUT = 0, 1, 2, 3
LEVELS = {0: logging.WARNING, 1: logging.INFO, 2: logging.DEBUG}


def build_parser() -> argparse.ArgumentParser:
    """Return the parser for the whole command line."""
    common = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    common.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="show more log detail: -v for steps, -vv for details",
    )
    common.add_argument(
        "--rules",
        type=Path,
        metavar="TOML",
        help="rule settings file (default: the built-in rules)",
    )
    parser = argparse.ArgumentParser(
        prog="ifc-auditor",
        allow_abbrev=False,
        description="Check building models against simple rules.",
        epilog="Exit codes: 0 no issues, 1 issues found, "
        "2 wrong usage, 3 input could not be read.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser(
        "check",
        parents=[common],
        allow_abbrev=False,
        help="audit a model file",
    )
    check.add_argument("model", type=Path, help="model JSON file")
    check.add_argument(
        "--report",
        type=Path,
        metavar="CSV",
        help="also write the issues to a CSV file",
    )
    check.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="output format on stdout (default: text)",
    )
    commands.add_parser(
        "rules",
        parents=[common],
        allow_abbrev=False,
        help="list the rules that would run",
    )
    return parser


def setup_logging(verbosity: int) -> None:
    """Send log messages to stderr; more detail with -v and -vv."""
    logging.basicConfig(
        level=LEVELS[min(verbosity, 2)],
        format="%(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
        force=True,
    )


def active_rules(path: Path | None) -> Sequence[Rule]:
    """Return the rules from a settings file, or the defaults."""
    if path is None:
        return DEFAULT_RULES
    return rules_from_settings(load_settings(path))


def main(argv: list[str] | None = None) -> int:
    """Run the command line; return the exit code."""
    args = build_parser().parse_args(argv)
    setup_logging(args.verbose)
    try:
        rules = active_rules(args.rules)
        if args.command == "rules":
            for rule in rules:
                print(rule)
            return EXIT_OK
        issues = audit(load_model(args.model), rules)
    except AuditError as err:
        print(f"error: {err}", file=sys.stderr)
        return EXIT_INPUT
    if args.format == "json":
        print(format_json(issues))
    else:
        print(format_report(issues))
    if args.report is not None:
        written = write_report_csv(issues, args.report)
        # In JSON mode stdout holds only the document.
        out = sys.stderr if args.format == "json" else sys.stdout
        print(f"written: {written}", file=out)
    return EXIT_ISSUES if issues else EXIT_OK


def run() -> None:
    """Entry point for the installed ifc-auditor command."""
    sys.exit(main())


if __name__ == "__main__":
    run()
