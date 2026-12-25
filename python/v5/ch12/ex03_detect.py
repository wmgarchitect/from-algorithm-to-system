"""Two clash tests: services against structure, and services
against each other."""

from collections import Counter

from clash import STRUCTURE, detect
from meshes import load
from services import build

meshes = load(build())
structure = [m for m in meshes.values() if m.kind in STRUCTURE]
services = [m for m in meshes.values() if m.kind not in STRUCTURE]

hard = detect(meshes, services, structure)
print(len(hard), "clashes of services with structure")
by = Counter()
for c in hard:
    pair = sorted(
        (meshes[c.a], meshes[c.b]), key=lambda m: m.kind in STRUCTURE
    )
    by[(pair[0].system, pair[1].kind)] += 1
for (system, kind), n in sorted(by.items()):
    print(f"  {system:14}{kind:10}{n:4}")

own = detect(meshes, services, services)
print(len(own), "clashes among the services")
for c in own[:3]:
    print("  ", c.a, "with", c.b)
seen = {(c.a, c.b) for c in own}
print(
    "pairs reported in both orders:",
    sum((b, a) in seen for a, b in seen),
)
