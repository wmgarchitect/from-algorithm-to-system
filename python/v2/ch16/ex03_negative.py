"""A negative length breaks Dijkstra's promise."""

from dijkstra import dijkstra

# costs, not lengths: the route through B earns a rebate of 6
graph = {
    "A": [("B", 5.0), ("C", 2.0)],
    "B": [("C", -6.0)],
    "C": [("D", 1.0)],
    "D": [],
}
dist, _ = dijkstra(graph, ["A"])
print("Dijkstra:", dist)

true = {"A": 0.0, "B": 5.0, "C": -1.0, "D": 0.0}  # A, B, C, D
print("true:    ", true)
