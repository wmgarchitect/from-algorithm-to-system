"""The parking check's calculations: every input is an argument."""

import math

RATIOS = {"studio": 0.5, "1-bed": 1.0, "2-bed": 1.0, "3-bed": 1.5}
VISITOR = 0.1


def parse_unit(line):
    kind, count = line.strip().split(",")
    return kind, int(count)


def resident_spaces(kind, count, ratios):
    return count * ratios[kind]


def required_spaces(units, ratios, visitor):
    residents = sum(resident_spaces(k, n, ratios) for k, n in units)
    return math.ceil(residents * (1 + visitor))


def report_lines(units, ratios, visitor):
    lines = [
        f"{kind:<7}{count:>4} units "
        f"{resident_spaces(kind, count, ratios):5.1f}"
        for kind, count in units
    ]
    total = required_spaces(units, ratios, visitor)
    return lines + [f"required: {total} spaces"]
