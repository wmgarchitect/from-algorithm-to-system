"""A simple model of louvres on six facade zones (chapter 4.14).

Angles are in degrees: 0 is fully open, 80 nearly closed. Daylight
saturates as the louvres open; heat gain keeps rising and depends on
each zone's exposure to the sun.
"""

import math

EXPOSURE = [0.3, 0.5, 0.8, 1.0, 0.9, 0.6]  # zone by zone, west to east


def openness(angle: float) -> float:
    return math.cos(math.radians(angle))


def daylight(angles) -> float:
    """0 (dark) to about 0.95: the average useful daylight."""
    return sum(1 - math.exp(-3 * openness(a)) for a in angles) / len(
        angles
    )


def heat(angles) -> float:
    """0 to 1: the share of the largest possible solar gain."""
    gain = sum(e * openness(a) ** 1.5 for e, a in zip(EXPOSURE, angles))
    return gain / sum(EXPOSURE)
