"""Breadth-first search for a route with the fewest edges."""

from collections import deque


def bfs_route(graph: dict, start: str, goal: str) -> list[str]:
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nbr, _ in graph[node]:  # lengths are ignored
            if nbr not in parent:
                parent[nbr] = node
                queue.append(nbr)
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]
