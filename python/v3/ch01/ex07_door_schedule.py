"""Door schedule: the two actions around the calculations."""

from door_rules import parse_door, schedule_lines


def read_doors(path):
    """Action: read every door line, skipping comments."""
    with open(path) as f:
        return [
            parse_door(line)
            for line in f
            if line.strip() and not line.startswith("#")
        ]


def print_lines(lines):
    """Action: show the finished plan."""
    for line in lines:
        print(line)


def main():
    doors = read_doors("doors.txt")  # act: read
    lines = schedule_lines(doors)  # decide: no file, no screen
    print_lines(lines)  # act: show


main()
