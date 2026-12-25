"""One building, two data models: the door schedule from the
Revit-shaped document against the IFC model of earlier chapters."""

import ifcopenshell.util.element as element

from clinic_full import build
from fake_revit import clinic_doc
from reading import door_rows

model = build()
ifc = {}
for d in model.by_type("IfcDoor"):
    p = element.get_psets(d)["Pset_DoorCommon"]
    ifc[d.Name] = {
        "storey": element.get_container(d).Name,
        "width": round(d.OverallWidth, 3),
        "rating": p.get("FireRating"),
        "closes": p["SelfClosing"],
    }

print(f"{'mark':6}{'type in Revit':16}{'width':>6}  rating  agree")
same = 0
for row in door_rows(clinic_doc()):
    other = ifc[row["mark"]]
    agree = all(row[k] == other[k] for k in other)
    same += agree
    print(
        f"{row['mark']:6}{row['type']:16}{row['width']:6.2f}  "
        f"{str(row['rating']):8}{'yes' if agree else 'NO'}"
    )
print(
    same,
    "of",
    len(ifc),
    "doors agree in storey, width, rating and closing",
)
