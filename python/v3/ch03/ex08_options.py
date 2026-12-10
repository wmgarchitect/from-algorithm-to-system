"""Three options side by side, and the baseline still intact."""

import copy

from options import (
    BASELINE,
    changes,
    shared,
    total_area,
    with_field,
    without_room,
)

snapshot = copy.deepcopy(BASELINE)
option_a = with_field(BASELINE, "R-02", "area", 11.5)
option_a = with_field(option_a, "R-05", "use", "study")
option_b = with_field(
    without_room(BASELINE, "R-05"), "R-01", "area", 32.5
)
for name, rooms in [
    ("baseline", BASELINE),
    ("A", option_a),
    ("B", option_b),
]:
    print(
        f"{name:<9}{total_area(rooms):6.1f} m2  "
        f"changed {changes(BASELINE, rooms)}  "
        f"shared {shared(BASELINE, rooms)}"
    )
print("baseline untouched:", BASELINE == snapshot)
