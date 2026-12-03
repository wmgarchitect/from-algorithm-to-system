"""By hand: predict every line this script prints, then run it."""

from dijkstra import dijkstra, route, undirected

g = undirected(
    [
        ("A", "B", 4.0),
        ("A", "C", 1.0),
        ("C", "B", 2.0),
        ("B", "D", 5.0),
        ("C", "D", 8.0),
        ("E", "F", 1.0),
    ]
)
dist, parent = dijkstra(g, ["A"])
print(dist["B"], dist["D"], route(parent, "D"))
print(dist["E"], parent["E"])
dist2, _ = dijkstra(g, ["D", "A"])
print(dist2["C"], dist2["B"])
