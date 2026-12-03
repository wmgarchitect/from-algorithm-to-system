"""Four sorting algorithms, written to be read, not to compete."""

import random
from typing import Any


def selection_sort(values: list[Any]) -> int:
    """Sort in place; return the number of comparisons."""
    comparisons = 0
    n = len(values)
    for start in range(n - 1):
        smallest = start
        for i in range(start + 1, n):
            comparisons += 1
            if values[i] < values[smallest]:
                smallest = i
        values[start], values[smallest] = (
            values[smallest],
            values[start],
        )
    return comparisons


def insertion_sort(values: list[Any]) -> int:
    """Sort in place; return the number of comparisons."""
    comparisons = 0
    for end in range(1, len(values)):
        item = values[end]
        i = end
        while i > 0:
            comparisons += 1
            if values[i - 1] <= item:
                break
            values[i] = values[i - 1]  # shift right, as in chapter 2.4
            i -= 1
        values[i] = item
    return comparisons


def merge(left: list[Any], right: list[Any]) -> list[Any]:
    """Merge two sorted lists into one sorted list."""
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= keeps equal items in order
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def merge_sort(values: list[Any]) -> list[Any]:
    """Return a new sorted list."""
    if len(values) < 2:
        return list(values)
    mid = len(values) // 2
    return merge(merge_sort(values[:mid]), merge_sort(values[mid:]))


def quicksort(values: list[Any]) -> list[Any]:
    """Return a new sorted list: random pivot, three-way partition."""
    if len(values) < 2:
        return list(values)
    pivot = random.choice(values)
    lower = [v for v in values if v < pivot]
    equal = [v for v in values if v == pivot]
    higher = [v for v in values if v > pivot]
    return quicksort(lower) + equal + quicksort(higher)
