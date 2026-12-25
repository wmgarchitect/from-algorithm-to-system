"""From the chain to one matrix, and why the order is fixed."""

import ifcopenshell.util.placement

from clinic_geom import build
from placement import apply, chain, frame, times, world

model = build()
room = next(
    s for s in model.by_type("IfcSpace") if s.Name == "Reception"
)
links = chain(room.ObjectPlacement)


def show(title, matrix):
    print(title)
    for row in matrix[:3]:
        print("  " + "".join(f"{v:8.2f}" for v in row))


show("building in site", frame(links[1].RelativePlacement))
show("room in storey", frame(links[3].RelativePlacement))
right = world(room.ObjectPlacement)
show("room in the world", right)

library = ifcopenshell.util.placement.get_local_placement(
    room.ObjectPlacement
)
same = all(
    abs(right[i][j] - library[i][j]) < 1e-9
    for i in range(4)
    for j in range(4)
)
print("same as the library:", same)

wrong = frame(links[-1].RelativePlacement)
for link in links[-2::-1]:
    wrong = times(wrong, frame(link.RelativePlacement))
corner = (5.0, 2.5, 0.0)
for title, matrix in (("outside in", right), ("inside out", wrong)):
    print(
        f"{title}: origin",
        tuple(round(v, 2) for v in apply(matrix, (0.0, 0.0, 0.0))),
        "far corner",
        tuple(round(v, 2) for v in apply(matrix, corner)),
    )
