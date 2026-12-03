"""Dijkstra traced: each node is settled once, nearest first."""

import heapq
import math

from dijkstra import undirected
from storey import EDGES

graph = undirected(EDGES)
dist = {n: math.inf for n in graph}
dist["Office"] = 0.0
heap = [(0.0, "Office")]
done = set()
while heap:
    d, node = heapq.heappop(heap)
    if node in done:
        print(f"  skip {node} at {d}: already settled")
        continue
    done.add(node)
    changes = []
    for nbr, length in graph[node]:
        if d + length < dist[nbr]:
            dist[nbr] = d + length
            heapq.heappush(heap, (dist[nbr], nbr))
            changes.append(f"{nbr}={dist[nbr]:g}")
    line = f"settle {node:10} at {d:4g} m  " + ", ".join(changes)
    print(line.rstrip())
