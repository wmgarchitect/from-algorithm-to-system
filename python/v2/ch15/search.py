"""Breadth-first and depth-first search on a dict of neighbour lists."""

from collections import deque
from collections.abc import Hashable, Iterable, Mapping

Graph = Mapping[Hashable, Iterable[Hashable]]


def bfs(
    graph: Graph, start: Hashable
) -> tuple[dict[Hashable, int], dict[Hashable, Hashable | None]]:
    """Distance in edges from start, and the parent of each node."""
    dist: dict[Hashable, int] = {start: 0}
    parent: dict[Hashable, Hashable | None] = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nbr in graph[node]:
            if nbr not in dist:  # first time seen: shortest
                dist[nbr] = dist[node] + 1
                parent[nbr] = node
                queue.append(nbr)
    return dist, parent


def path_to(
    parent: Mapping[Hashable, Hashable | None], target: Hashable
) -> list[Hashable]:
    """Follow parents back from target, then reverse."""
    if target not in parent:
        return []
    out: list[Hashable] = []
    node: Hashable | None = target
    while node is not None:
        out.append(node)
        node = parent[node]
    return out[::-1]


def dfs_order(graph: Graph, start: Hashable) -> list[Hashable]:
    """Nodes in the order a depth-first search first reaches them."""
    seen: set[Hashable] = set()
    order: list[Hashable] = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        for nbr in reversed(
            list(graph[node])
        ):  # first neighbour on top
            if nbr not in seen:
                stack.append(nbr)
    return order


def components(graph: Graph) -> list[list[Hashable]]:
    """Groups of nodes connected to each other, by repeated BFS."""
    seen: set[Hashable] = set()
    groups = []
    for node in graph:
        if node not in seen:
            reached, _ = bfs(graph, node)
            seen.update(reached)
            groups.append(sorted(reached, key=str))
    return groups
