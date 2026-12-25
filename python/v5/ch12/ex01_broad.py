"""Boxes first: how many pairs are worth a closer look?"""

from collections import Counter

from clash import STRUCTURE, candidates
from meshes import load
from services import build

meshes = load(build())
kinds = Counter(m.kind for m in meshes.values())
for kind, n in sorted(kinds.items()):
    print(f"{n:4} {kind}")
structure = [m for m in meshes.values() if m.kind in STRUCTURE]
services = [m for m in meshes.values() if m.kind not in STRUCTURE]
print(
    len(structure),
    "structure,",
    len(services),
    "services:",
    len(structure) * len(services),
    "pairs",
)

for tol in (0.0, 0.01):
    pairs, tests = candidates(services, structure, tol)
    print(
        f"tolerance {tol * 1000:.0f} mm: {len(pairs)} candidate pairs"
        f" after {tests} box tests"
    )
grazing = [
    p
    for p in candidates(services, structure, 0.0)[0]
    if p not in candidates(services, structure, 0.01)[0]
]
print(
    "dropped by the tolerance:",
    dict(Counter(a.split("/")[0] for _, a in grazing)),
)
