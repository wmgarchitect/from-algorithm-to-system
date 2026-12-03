"""Chapter 2.4 task: bounds and ranges in a sorted sequence."""

from collections.abc import Sequence


def lower_bound(values: Sequence[float], x: float) -> int:
    """Return the first index i with values[i] >= x, or len(values)."""
    raise NotImplementedError("Chapter 2.4 task")


def upper_bound(values: Sequence[float], x: float) -> int:
    """Return the first index i with values[i] > x, or len(values)."""
    raise NotImplementedError("Chapter 2.4 task")


def count_between(values: Sequence[float], lo: float, hi: float) -> int:
    """Return how many values v satisfy lo <= v <= hi."""
    raise NotImplementedError("Chapter 2.4 task")
