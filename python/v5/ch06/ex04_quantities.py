"""Quantities are declared numbers, kept apart from properties."""

import ifcopenshell.util.element as element

from clinic_data import build

model = build()
lobby = next(s for s in model.by_type("IfcSpace") if s.Name == "Lobby")

qto = lobby.IsDefinedBy[0].RelatingPropertyDefinition
quantity = qto.Quantities[0]
print(qto.is_a(), qto.Name)
print("  ", quantity.is_a(), quantity.Name, "=", quantity.AreaValue)
print("properties only:", element.get_psets(lobby, psets_only=True))
print(
    "quantities only:",
    {
        k: v
        for k, v in element.get_psets(lobby, qtos_only=True)[
            "Qto_SpaceBaseQuantities"
        ].items()
        if k != "id"
    },
)

total = 0.0
for storey in model.by_type("IfcBuildingStorey"):
    spaces = [
        s
        for s in element.get_decomposition(storey)
        if s.is_a("IfcSpace")
    ]
    area = sum(
        element.get_pset(s, "Qto_SpaceBaseQuantities", "NetFloorArea")
        for s in spaces
    )
    total += area
    print(f"{storey.Name:7}{len(spaces):3} spaces {area:7.1f} m2")
print(f"{'total':7}{total:18.1f} m2")
