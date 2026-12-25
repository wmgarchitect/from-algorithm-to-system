"""What bounds a space, and what a door bounds."""

from collections import Counter

from clinic_spaces import build
from spaces import links

model = build()
lobby = next(s for s in model.by_type("IfcSpace") if s.Name == "Lobby")
for rel in lobby.BoundedBy:
    e = rel.RelatedBuildingElement
    print(
        f"{lobby.Name} is bounded by {e.is_a()} {e.Name},",
        rel.InternalOrExternalBoundary.lower(),
    )

joined = links(model)
count = Counter(len(rooms) for rooms in joined.values())
print("connectors that bound two spaces:", count[2])
print(
    "that bound one:",
    sorted(k for k, v in joined.items() if len(v) == 1),
)
doors = {d.Name for d in model.by_type("IfcDoor")}
print("doors that bound none:", sorted(doors - set(joined)))
