"""Relationships are records too, and can be read in both directions."""

from clinic import build

m = build()
named = {(e.category, e.name): e for e in m.elements.values()}

for storey in m.of("Storey"):
    inside = m.sources(storey, "contained_in")
    doors = [e.name for e in inside if e.category == "Door"]
    rooms = [e.name for e in inside if e.category == "Room"]
    print(f"{storey.name}: {len(rooms)} rooms, {len(doors)} doors")

lobby = named["Room", "Lobby"]
print(
    "doors of the Lobby:",
    " ".join(d.name for d in m.sources(lobby, "opens_to")),
)

d7 = named["Door", "D-07"]
print(
    "D-07 joins:",
    " and ".join(r.name for r in m.targets(d7, "opens_to")),
)

stair = named["Room", "Stair"]
print(
    "the Stair is on:",
    ", ".join(s.name for s in m.targets(stair, "contained_in")),
)

one_sided = [
    d.name for d in m.of("Door") if len(m.targets(d, "opens_to")) == 1
]
print("doors with one room only:", " ".join(one_sided))
