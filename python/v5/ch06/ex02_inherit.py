"""The door's own value wins; the library does the merge."""

import ifcopenshell.util.element as element

from clinic_data import build

model = build()
doors = {d.Name: d for d in model.by_type("IfcDoor")}

print(
    f"{'door':6}{'SelfClosing':13}{'FireRating':12}stated on the door"
)
for mark in ("D-08", "D-11", "D-06", "D-02", "D-01"):
    d = doors[mark]
    merged = element.get_psets(d)["Pset_DoorCommon"]
    own = element.get_psets(d, should_inherit=False)
    mine = [k for k in own.get("Pset_DoorCommon", {}) if k != "id"]
    print(
        f"{mark:6}{str(merged.get('SelfClosing')):13}"
        f"{str(merged.get('FireRating')):12}{', '.join(mine) or '-'}"
    )
print("keys of a merged set:", ", ".join(merged))

d1 = element.get_psets(doors["D-01"])
print("sets on D-01:", ", ".join(sorted(d1)))
print(
    "a rating D-02 does not have:",
    element.get_pset(doors["D-02"], "Pset_DoorCommon", "FireRating"),
)
