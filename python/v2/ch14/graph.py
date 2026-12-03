"""A graph as a dictionary of neighbour sets."""

from collections.abc import Hashable, Iterator


class Graph:
    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self._adj: dict[Hashable, set[Hashable]] = {}

    def add_node(self, n: Hashable) -> None:
        self._adj.setdefault(n, set())

    def add_edge(self, a: Hashable, b: Hashable) -> None:
        self.add_node(a)
        self.add_node(b)
        self._adj[a].add(b)
        if not self.directed:
            self._adj[b].add(a)  # an undirected edge is stored twice

    def remove_edge(self, a: Hashable, b: Hashable) -> None:
        self._adj[a].discard(b)
        if not self.directed:
            self._adj[b].discard(a)

    def has_edge(self, a: Hashable, b: Hashable) -> bool:
        return b in self._adj.get(a, ())

    def neighbours(self, n: Hashable) -> set[Hashable]:
        return self._adj[n]

    def degree(self, n: Hashable) -> int:
        return len(self._adj[n])

    def nodes(self) -> Iterator[Hashable]:
        return iter(self._adj)

    def edges(self) -> list[tuple[Hashable, Hashable]]:
        out = []
        for a, nbrs in self._adj.items():
            for b in nbrs:
                if self.directed or str(a) < str(b):  # each pair once
                    out.append((a, b))
        return sorted(out, key=str)

    def __len__(self) -> int:
        return len(self._adj)
