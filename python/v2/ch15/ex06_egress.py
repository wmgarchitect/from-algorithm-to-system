"""Egress: doors from every space to the nearest stair, one search."""

from collections import deque

from search import path_to

DOORS = [
    ("Stair A", "Lobby"),
    ("Lobby", "Corridor 1"),
    ("Corridor 1", "Office 101"),
    ("Corridor 1", "Office 102"),
    ("Corridor 1", "Corridor 2"),
    ("Corridor 2", "Meeting"),
    ("Meeting", "Archive"),
    ("Corridor 2", "Office 103"),
    ("Office 103", "Office 104"),
    ("Corridor 2", "Stair B"),
    ("Archive", "Vault"),
    ("Server", "Riser"),
]
EXITS = ["Stair A", "Stair B"]
MAX_DOORS = 3

plan: dict[str, list[str]] = {}
for a, b in DOORS:
    plan.setdefault(a, []).append(b)
    plan.setdefault(b, []).append(a)

dist = {e: 0 for e in EXITS}  # every exit starts at distance 0
parent: dict[str, str | None] = {e: None for e in EXITS}
queue = deque(EXITS)
while queue:
    space = queue.popleft()
    for nbr in plan[space]:
        if nbr not in dist:
            dist[nbr], parent[nbr] = dist[space] + 1, space
            queue.append(nbr)

for space in sorted(plan):
    if space not in dist:
        print(f"{space:11} NO WAY OUT")
    elif dist[space] > MAX_DOORS:
        route = " > ".join(map(str, path_to(parent, space)[::-1]))
        print(f"{space:11} {dist[space]} doors: {route}")
ok = sum(1 for s in plan if s in dist and dist[s] <= MAX_DOORS)
print(f"{ok} of {len(plan)} spaces within {MAX_DOORS} doors of a stair")
