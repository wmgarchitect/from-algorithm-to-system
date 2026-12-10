"""The area checker after the refactoring: three small actions."""

from area_rules import parse_room, report_lines


def read_rooms(path):
    with open(path) as f:
        return [parse_room(line) for line in f if line.strip()]


def print_lines(lines):
    for line in lines:
        print(line)


def main(path, tolerance):
    print_lines(report_lines(read_rooms(path), tolerance))


main("rooms.csv", 5.0)
