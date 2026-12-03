"""Build the plan as data, then carry it out."""

ROOMS = [
    ("Living", 24.0, 22.5),
    ("Bed 1", 12.0, 12.4),
    ("Bed 2", 10.0, 8.9),
    ("Kitchen", 9.0, 9.0),
]


def area_lines(rooms, tolerance):
    """Calculation: every line of the report, nothing printed."""
    lines = []
    for name, required, actual in rooms:
        diff = (actual - required) / required * 100
        mark = "ok" if abs(diff) <= tolerance else "CHECK"
        lines.append(f"{name:<8} {diff:+6.1f} %  {mark}")
    return lines


def print_lines(lines):
    """Action: the only line that touches the screen."""
    for line in lines:
        print(line)


plan = area_lines(ROOMS, 5.0)
assert plan[2] == "Bed 2     -11.0 %  CHECK"
assert area_lines([], 5.0) == []
print_lines(plan)
