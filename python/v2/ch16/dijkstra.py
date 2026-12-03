"""Dijkstra's algorithm on a dict of (neighbour, length) lists."""

import heapq
import math
from collections.abc import Hashable, Iterable, Mapping

Weighted = Mapping[Hashable, Iterable[tuple[Hashable, float]]]


def dijkstra(
    graph: Weighted, sources: Iterable[Hashable]
) -> tuple[dict[Hashable, float], dict[Hashable, Hashable | None]]:
    """Shortest distance from the nearest source, and each parent."""
    dist: dict[Hashable, float] = {n: math.inf for n in graph}
    parent: dict[Hashable, Hashable | None] = {n: None for n in graph}
    heap: list[tuple[float, int, Hashable]] = []
    for i, s in enumerate(sources):
        dist[s] = 0.0
        heap.append((0.0, i, s))
    heapq.heapify(heap)
    done: set[Hashable] = set()
    tie = len(heap)
    while heap:
        d, _, node = heapq.heappop(heap)
        if node in done:  # an old entry: a shorter one came first
            continue
        done.add(node)  # its distance is now final
        for nbr, length in graph[node]:
            if d + length < dist[nbr]:  # relax the edge
                dist[nbr] = d + length
                parent[nbr] = node
                tie += 1
                heapq.heappush(heap, (dist[nbr], tie, nbr))
    return dist, parent


def route(
    parent: Mapping[Hashable, Hashable | None], target: Hashable
) -> list[Hashable]:
    out: list[Hashable] = []
    node: Hashable | None = target
    while node is not None:
        out.append(node)
        node = parent[node]
    return out[::-1]


def undirected(
    edges: Iterable[tuple[Hashable, Hashable, float]],
) -> dict[Hashable, list[tuple[Hashable, float]]]:
    g: dict[Hashable, list[tuple[Hashable, float]]] = {}
    for a, b, length in edges:
        g.setdefault(a, []).append((b, length))
        g.setdefault(b, []).append((a, length))
    return g
