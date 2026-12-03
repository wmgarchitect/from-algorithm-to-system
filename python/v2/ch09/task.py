"""Chapter 2.9 task: a stable merge sort with a key."""

from collections.abc import Callable
from typing import Any


def merge_sort_by(
    items: list[Any],
    key: Callable[[Any], Any] = lambda x: x,
    reverse: bool = False,
) -> list[Any]:
    """Return a new list ordered as sorted(items, key, reverse) would.

    Stable in both directions: items with equal keys keep their
    original order. Do not use sorted() or list.sort().
    """
    raise NotImplementedError("Chapter 2.9 task")
