"""By hand: predict every line this script prints, then run it."""

from graph import Graph

g = Graph()
for a, b in [
    ("A", "B"),
    ("B", "C"),
    ("C", "A"),
    ("C", "D"),
    ("B", "A"),
]:
    g.add_edge(a, b)
print(len(g), len(g.edges()), g.degree("C"), g.has_edge("D", "C"))

d = Graph(directed=True)
for a, b in [("A", "B"), ("B", "C"), ("C", "A"), ("C", "D")]:
    d.add_edge(a, b)
print(d.degree("C"), d.has_edge("D", "C"), sorted(d.neighbours("C")))
