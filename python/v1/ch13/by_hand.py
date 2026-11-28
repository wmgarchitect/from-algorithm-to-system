"""By hand: predict every printed line before you run this."""

import argparse

parser = argparse.ArgumentParser(prog="tool")
parser.add_argument("model")
parser.add_argument("--min-width", type=int, default=900)
parser.add_argument("-v", "--verbose", action="count", default=0)
parser.add_argument("--tag", action="append", default=[])
parser.add_argument("--dry-run", action="store_true")

a = parser.parse_args(["m.json"])
print(a.model, a.min_width, a.verbose, a.tag, a.dry_run)
b = parser.parse_args(["-vv", "--min-width", "850", "m.json"])
print(b.min_width + 1, b.verbose)
c = parser.parse_args(["m.json", "--tag", "L01", "--tag", "L02",
                       "--dry-run"])
print(c.tag, c.dry_run)
print(vars(parser.parse_args(["x", "-v"])))
