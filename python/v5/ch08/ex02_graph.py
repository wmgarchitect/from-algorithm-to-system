"""Rooms as nodes, doors as edges: who is next to whom, and how
many doors lie between each room and the open air."""

from clinic_spaces import build
from spaces import OUTSIDE, graph, steps_from

g = graph(build())
for room in ("Lobby", "Stair G", "Store"):
    print(f"{room}:")
    for there, by in sorted(g[room].items()):
        print(f"  {there} by {' and '.join(by)}")

steps = steps_from(g, OUTSIDE)
by_steps = {}
for room, n in steps.items():
    if room != OUTSIDE:
        by_steps.setdefault(n, []).append(room)
for n in sorted(by_steps):
    print(f"{n} to pass:")
    print("  " + ", ".join(sorted(by_steps[n])))
