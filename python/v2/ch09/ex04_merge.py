"""Merge sort traced: split down to single items, merge back up."""

from sorts import merge


def merge_sort_traced(values: list[int], depth: int = 0) -> list[int]:
    pad = "  " * depth
    if len(values) < 2:
        return values
    mid = len(values) // 2
    print(f"{pad}split {values[:mid]} {values[mid:]}")
    left = merge_sort_traced(values[:mid], depth + 1)
    right = merge_sort_traced(values[mid:], depth + 1)
    merged = merge(left, right)
    print(f"{pad}merge -> {merged}")
    return merged


merge_sort_traced([1200, 600, 1500, 900, 450, 900])
