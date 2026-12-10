"""The same check after the refactoring, and a what-if."""

from parking import RATIOS, VISITOR, parse_unit, report_lines
from parking import required_spaces


def read_units(path):
    with open(path) as f:
        return [parse_unit(line) for line in f if line.strip()]


def check(path, ratios, visitor):
    for line in report_lines(read_units(path), ratios, visitor):
        print(line)


check("units.csv", RATIOS, VISITOR)
check("units.csv", RATIOS, VISITOR)

units = read_units("units.csv")
stricter = {**RATIOS, "3-bed": 2.0}
print(
    "if 3-beds needed 2.0:", required_spaces(units, stricter, VISITOR)
)
