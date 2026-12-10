"""Command-line face: the grid as CSV for an engineer's spreadsheet."""

import argparse
import csv
import sys

from gridcore import axes, grid_lines, parse_spacing


def main(argv=None, out=sys.stdout):
    parser = argparse.ArgumentParser(description="Structural grid")
    parser.add_argument("x", help='bays along x, e.g. "3x7.5, 6"')
    parser.add_argument("y", help='bays along y, e.g. "2x8.1"')
    parser.add_argument("--overhang", type=float, default=1.0)
    args = parser.parse_args(argv)
    lines = grid_lines(
        axes(parse_spacing(args.x), "numbers"),
        axes(parse_spacing(args.y), "letters"),
        args.overhang,
    )
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["label", "x1", "y1", "x2", "y2"])
    for ln in lines:
        writer.writerow([ln["label"], *ln["start"], *ln["end"]])
    return lines
