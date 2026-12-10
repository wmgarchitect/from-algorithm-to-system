"""A stair report in layers: store, stair geometry, rules, report."""

from math import ceil

from store import codes, elevation_of

MAX_RISER = 0.18  # m
STEP = 0.63  # target for 2 risers + 1 going, m
COMFORT = (0.60, 0.65)
MIN_GOING = 0.25  # m


# stair geometry: numbers in, numbers out
def riser_count(rise):
    return ceil(round(rise / MAX_RISER, 9))


def going_for(riser, treads, well):
    return min(STEP - 2 * riser, well / treads)


# rules: is a stair acceptable?
def comfortable(riser, going):
    low, high = COMFORT
    return low <= 2 * riser + going <= high and going >= MIN_GOING


# design: from a rise and a well to a stair
def design(rise, well):
    n = riser_count(rise)
    riser = rise / n
    going = going_for(riser, n - 1, well)
    return {
        "n": n,
        "riser": riser,
        "going": going,
        "ok": comfortable(riser, going),
    }


# building: which stairs the levels need
def flights(levels):
    names = codes(levels)
    return list(zip(names, names[1:]))


def rise_between(levels, lower, upper):
    return elevation_of(levels, upper) - elevation_of(levels, lower)


# report: words
def describe(lower, upper, stair):
    text = (
        f"{lower}-{upper}: {stair['n']} x "
        f"{stair['riser'] * 1000:.0f} mm risers, "
        f"going {stair['going'] * 1000:.0f} mm"
    )
    return text if stair["ok"] else text + ", NOT COMFORTABLE"


def stair_lines(levels, well):
    return [
        describe(a, b, design(rise_between(levels, a, b), well))
        for a, b in flights(levels)
    ]
