"""Chapter 3.7 task: an orderings lab for any number of timelines.

A step is a function step(shared, local) that may change both
dicts. A timeline is a list of steps. An order is a tuple of
timeline indexes: (0, 1, 0) means the first step of timeline 0,
then the first step of timeline 1, then the second of timeline 0.
"""

from collections import Counter
from collections.abc import Callable
from typing import Any

Step = Callable[[dict, dict], None]


def count_orderings(lengths: list[int]) -> int:
    """How many orders there are for timelines of these lengths."""
    raise NotImplementedError("Chapter 3.7 task")


def interleavings(lengths: list[int]) -> list[tuple[int, ...]]:
    """Every order, each exactly once, sorted. One empty order if
    there are no steps at all."""
    raise NotImplementedError("Chapter 3.7 task")


def play(
    timelines: list[list[Step]], order: tuple[int, ...], shared: dict
) -> dict:
    """Run the steps in this order and return the final shared
    state. Work on a deep copy of shared (play never changes it),
    and give each timeline a fresh local dict of its own.
    ValueError if the order does not use every step exactly once."""
    raise NotImplementedError("Chapter 3.7 task")


def outcomes(
    timelines: list[list[Step]],
    shared: dict,
    result: Callable[[dict], Any],
) -> Counter:
    """How often each result(final shared state) occurs over all
    orders."""
    raise NotImplementedError("Chapter 3.7 task")


def failing_orders(
    timelines: list[list[Step]],
    shared: dict,
    ok: Callable[[dict], bool],
) -> list[tuple[int, ...]]:
    """The orders, sorted, whose final shared state is not ok."""
    raise NotImplementedError("Chapter 3.7 task")
