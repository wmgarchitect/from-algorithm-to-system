"""The door's own value wins; the library does the merge."""

import ifcopenshell.util.element as element

from clinic_data import build

model = build()
doors = {d.Name: d for d in model.by_type("IfcDoor")}

print(f"{'door':6}{'merged':52}own")
for mark in ("D-08", "D-11", "D-06", "D-02", "D-01"):
    d = doors[mark]
    merged = element.get_psets(d)
    own = element.get_psets(d, should_inherit=False)
    common = {
        k: v for k, v in merged["Pset_DoorCommon"].items() if k != "id"
    }
    mine = {
        k: v
        for k, v in own.get("Pset_DoorCommon", {}).items()
        if k != "id"
    }
    print(f"{mark:6}{str(common):52}{mine or '-'}")

d1 = element.get_psets(doors["D-01"])
print("sets on D-01:", ", ".join(sorted(d1)))
print(
    "a rating D-02 does not have:",
    element.get_pset(doors["D-02"], "Pset_DoorCommon", "FireRating"),
)
