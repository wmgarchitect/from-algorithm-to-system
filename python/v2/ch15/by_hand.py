"""By hand: predict every line this script prints, then run it."""

from search import bfs, components, dfs_order, path_to

g = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D"],
    "F": [],
}
dist, parent = bfs(g, "A")
print(dist["E"], path_to(parent, "E"), path_to(parent, "F"))
print(dfs_order(g, "A"), list(dist))
print(len(components(g)))
