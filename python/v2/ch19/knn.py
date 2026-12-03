"""k nearest neighbours: classify or estimate from similar examples."""

import math
from collections import Counter
from collections.abc import Sequence

Point = Sequence[float]


def distance(a: Point, b: Point) -> float:
    return math.sqrt(
        sum((x - y) ** 2 for x, y in zip(a, b, strict=True))
    )


def nearest(data: Sequence[Point], query: Point, k: int) -> list[int]:
    """Indices of the k points nearest to query; ties by position."""
    order = sorted(
        range(len(data)), key=lambda i: distance(data[i], query)
    )
    return order[:k]


def classify(
    data: Sequence[Point], labels: Sequence[str], query: Point, k: int
) -> str:
    votes = Counter(labels[i] for i in nearest(data, query, k))
    best = max(votes.values())
    for i in nearest(data, query, k):  # on a tie, the nearest wins
        if votes[labels[i]] == best:
            return labels[i]
    raise ValueError("no neighbours")


def min_max(data: Sequence[Point]) -> list[tuple[float, float]]:
    """Per feature: (low, span); a span of 0 becomes 1 to avoid 0/0."""
    cols = list(zip(*data, strict=True))
    return [(min(c), (max(c) - min(c)) or 1.0) for c in cols]


def scale(p: Point, ranges: list[tuple[float, float]]) -> list[float]:
    return [
        (x - lo) / span for x, (lo, span) in zip(p, ranges, strict=True)
    ]
