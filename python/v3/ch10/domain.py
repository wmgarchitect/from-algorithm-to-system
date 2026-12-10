"""The centre: occupancy rules in the words of the domain. No I/O."""

from math import ceil

EXIT_STEPS = [(60, 1), (600, 2), (1000, 3)]  # example thresholds


def occupant_load(area, m2_per_person):
    if not m2_per_person:
        return 0  # circulation and the like hold no one
    return ceil(area / m2_per_person)


def exits_required(load):
    return next((n for limit, n in EXIT_STEPS if load <= limit), 4)


def finding(room, factors):
    """A problem with one room, in words, or None."""
    per_person = factors.get(room["use"])
    if per_person is None:
        return f"{room['name']}: unknown use {room['use']!r}"
    load = occupant_load(room["area"], per_person)
    need = exits_required(load)
    if room["exits"] < need:
        return f"{room['name']}: {load} people, needs {need} exits"
    return None


def findings(rooms, factors):
    return [f for room in rooms if (f := finding(room, factors))]
