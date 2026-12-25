"""Zones group spaces across storeys; areas are summed by zone."""

import ifcopenshell.util.element as element

from clinic_spaces import build
from spaces import zones_of

model = build()
for zone in model.by_type("IfcZone"):
    rooms = zone.IsGroupedBy[0].RelatedObjects
    area = sum(
        element.get_pset(r, "Qto_SpaceBaseQuantities", "NetFloorArea")
        for r in rooms
    )
    storeys = sorted({element.get_aggregate(r).Name for r in rooms})
    print(
        f"{zone.Name:9}{len(rooms)} spaces{area:6.1f} m2  "
        f"{' and '.join(storeys)}"
    )
loose = [s.Name for s in model.by_type("IfcSpace") if not zones_of(s)]
print("in no zone:", ", ".join(loose))
