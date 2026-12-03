"""Fewest doors is not shortest walk: BFS against Dijkstra."""

from search_bfs import bfs_route

from dijkstra import dijkstra, route, undirected
from storey import EDGES

graph = undirected(EDGES)
doors = bfs_route(graph, "Office", "Stair")
metres = sum(
    dict(graph[a])[b] for a, b in zip(doors, doors[1:], strict=False)
)
print("fewest doors:", " > ".join(doors), f"= {metres} m")

dist, parent = dijkstra(graph, ["Office"])
print(
    "shortest walk:",
    " > ".join(route(parent, "Stair")),
    f"= {dist['Stair']} m",
)
