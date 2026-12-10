"""Predict every line before you run it."""


def parts(name):
    return name.split("-")


def head(name):
    return parts(name)[0]


def size(name):
    return len(parts(name))


def label(name):
    return f"{head(name)}/{size(name)}"


print([label(n) for n in ["A-WALL", "S-COL-EXT", "M"]])
graph = {
    "label": ["head", "size"],
    "head": ["parts"],
    "size": ["parts"],
    "parts": [],
}
depth = {}
for f in ["parts", "head", "size", "label"]:
    depth[f] = 1 + max((depth[c] for c in graph[f]), default=-1)
print(depth)
print(sorted(graph, key=lambda f: -depth[f])[:2])
print(sum(len(c) for c in graph.values()))
