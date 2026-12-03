"""Breadth first from the entry: doors to every room, and the route."""

from flat import FLAT
from search import bfs, path_to

dist, parent = bfs(FLAT, "Entry")
for room in dist:  # a dict keeps the order rooms were discovered
    print(f"{room:8} doors {dist[room]}, reached from {parent[room]}")
print(" > ".join(map(str, path_to(parent, "Balcony"))))
