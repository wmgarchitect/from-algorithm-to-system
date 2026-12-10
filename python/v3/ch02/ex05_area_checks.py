"""Every rule of the checker, tested with data alone."""

from area_rules import (
    is_rejected,
    make_room,
    percent_diff,
    report_lines,
    room_status,
)

big = make_room("A", 20.0, 22.0)
fine = make_room("B", 10.0, 10.2)
assert percent_diff(20.0, 22.0) == 10.0
assert room_status(big, 5.0) == "FAIL"
assert room_status(big, 15.0) == "ok"
assert is_rejected([big, fine], 5.0)
assert not is_rejected([fine, fine], 5.0)

# a question the first version could not answer: what if the
# living room were drawn 1.5 m2 larger?
plan = [make_room("Living", 32.0, 31.6), fine, fine, fine]
print(report_lines(plan, 5.0)[-1])
print("all checks passed")
