"""Summarize a room schedule by level, from the command line."""

import argparse
import csv
import sys
from collections import Counter


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="level-report",
        description="Count rooms per level in a room schedule CSV.",
    )
    parser.add_argument("schedule", help="room schedule CSV file")
    parser.add_argument("--level", action="append",
                        help="only this level (can be repeated)")
    parser.add_argument("--min-area", type=float, default=0.0,
                        metavar="M2", help="ignore smaller rooms")
    parser.add_argument("--sort", choices=["level", "count"],
                        default="level", help="order of the output")
    parser.add_argument("-q", "--quiet", action="store_true",
                        help="print only the total")
    return parser


def main(argv: list[str]) -> int:
    args = build_parser().parse_args(argv)
    try:
        with open(args.schedule, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"error: {args.schedule}: not found", file=sys.stderr)
        return 3
    counts = Counter(
        r["Level"] for r in rows
        if float(r["Area"]) >= args.min_area
        and (args.level is None or r["Level"] in args.level)
    )
    if not args.quiet:
        items = sorted(counts.items())
        if args.sort == "count":
            items.sort(key=lambda item: item[1], reverse=True)
        for level, n in items:
            print(f"{level}: {n}")
    print(f"total: {sum(counts.values())}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
