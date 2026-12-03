"""The calculations tested with data alone: no file, no screen."""

import copy

from door_rules import door_issues, parse_door, schedule_lines

fire = parse_door("D-003;880;EI30;Ground")
assert fire == {
    "id": "D-003",
    "width": 880,
    "rating": "EI30",
    "storey": "Ground",
}
assert door_issues(fire) == ["fire door too narrow (880 < 900)"]
assert door_issues({**fire, "rating": ""}) == []
assert schedule_lines([]) == ["0 issues"]

before = copy.deepcopy(fire)
assert schedule_lines([fire]) == schedule_lines([fire])
assert fire == before
print("all checks passed")
