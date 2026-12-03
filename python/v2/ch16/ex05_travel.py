"""Travel distance to the nearest stair, checked against a limit."""

from dijkstra import dijkstra, route, undirected

EDGES = [
    ("Stair A", "Lobby", 4.0),
    ("Lobby", "Corridor 1", 8.0),
    ("Corridor 1", "Office 101", 6.5),
    ("Corridor 1", "Office 102", 7.0),
    ("Corridor 1", "Corridor 2", 22.0),
    ("Corridor 2", "Stair B", 5.0),
    ("Corridor 2", "Open plan", 6.0),
    ("Open plan", "Archive", 14.0),
    ("Open plan", "Meeting", 9.5),
    ("Meeting", "Quiet room", 8.0),
    ("Archive", "Store", 9.0),
    ("Office 102", "Open plan", 30.0),
]
LIMIT = 30.0  # metres to the nearest stair, an illustrative rule

graph = undirected(EDGES)
dist, parent = dijkstra(graph, ["Stair A", "Stair B"])

for space in sorted(graph, key=lambda s: -dist[s]):
    if dist[space] > LIMIT:
        path = " > ".join(map(str, route(parent, space)[::-1]))
        print(f"{space:10} {dist[space]:5.1f} m  {path}")
within = sum(1 for s in graph if dist[s] <= LIMIT)
print(
    f"{within} of {len(graph)} spaces within {LIMIT:g} m;"
    f" farthest {max(dist.values()):.1f} m"
)
