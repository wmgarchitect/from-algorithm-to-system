"""New features go above the barrier, built from what it offers."""

from stair import design, rise_between, stair_lines
from store import make_levels, with_level

LEVELS = make_levels(
    [("L00", 0.0), ("L01", 3.15), ("L02", 6.3), ("L03", 9.6)]
)


def what_if_raised(levels, code, elevation, well):
    """Calculation: the report if one level moved; nothing changes."""
    return stair_lines(with_level(levels, code, elevation), well)


def smallest_well(levels, lower, upper):
    """Calculation: the shortest well, in 50 mm steps, that works."""
    rise = rise_between(levels, lower, upper)
    well = 3.0
    while not design(rise, well)["ok"]:
        well = round(well + 0.05, 2)
    return well


def move_level(levels, code, elevation, log):
    """Action: the real change, recorded where the user can see it."""
    log.append(f"{code} moved to {elevation:.2f} m")
    return with_level(levels, code, elevation)


for line in what_if_raised(LEVELS, "L01", 3.3, well=4.5):
    print(line)
print(smallest_well(LEVELS, "L02", "L03"), "m well needed for L02-L03")
log = []
moved = move_level(LEVELS, "L03", 9.45, log)
print(log, stair_lines(moved, 4.5)[-1])
