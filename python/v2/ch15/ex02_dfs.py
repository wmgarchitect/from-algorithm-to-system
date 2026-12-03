"""Depth first from the entry: one branch to its end, then back."""

from flat import FLAT
from search import bfs, dfs_order

print("depth first:  ", ", ".join(map(str, dfs_order(FLAT, "Entry"))))
dist, _ = bfs(FLAT, "Entry")
print("breadth first:", ", ".join(map(str, dist)))
