"""Which wall hosts each door, and what the relationships give away."""

from clinic_links import build
from relations import parent
from where import door_rows

model = build()
print(f"{'door':6}{'storey':8}{'host':8}{'host is on'}")
for door, storey, wall, wall_storey in door_rows(model):
    flag = "" if storey == wall_storey else "   <-- differs"
    print(f"{door:6}{storey:8}{wall:8}{wall_storey}{flag}")

print()
for opening in model.by_type("IfcOpeningElement"):
    if not opening.HasFillings:
        wall = opening.VoidsElements[0].RelatingBuildingElement
        print(f"opening {opening.Name} in {wall.Name} has no filling")
for e in model.by_type("IfcElement"):
    above = parent(e)
    if above is None:
        print(f"{e.is_a()} {e.Name} is in nothing")
    elif above.is_a("IfcBuilding"):
        print(f"{e.is_a()} {e.Name} is in the building, not a storey")
