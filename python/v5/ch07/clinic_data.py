"""The clinic of chapter 5.4 with the data a schedule needs: wall
properties, a property set of the office's own, and the net floor
area of every space."""

import uuid

import ifcopenshell.guid

from clinic import NAMESPACE, _pset, _run, build as build_base

# fmt: off
AREAS = {
    "Lobby": 28.0, "Reception": 12.5, "Consult 1": 14.0,
    "Consult 2": 14.0, "WC": 4.5, "Stair G": 9.0, "Stair 1": 9.0,
    "Landing": 16.0, "Treatment": 22.0, "Staff": 12.0, "Store": 6.0,
}
# fmt: on


def _qto(model, product, name, quantities):
    qto = _run(model, "pset.add_qto", product=product, name=name)
    key = uuid.uuid5(NAMESPACE, f"{name}/{product.GlobalId}")
    qto.GlobalId = ifcopenshell.guid.compress(key.hex)
    _run(model, "pset.edit_qto", qto=qto, properties=quantities)


def build():
    model = build_base()
    for wall in model.by_type("IfcWall"):
        if wall.Name.startswith("EW"):
            common = {
                "IsExternal": True,
                "FireRating": "REI 60",
                "ThermalTransmittance": 0.25,
            }
        else:
            common = {"IsExternal": False}
            if wall.Name in ("PW-G4", "PW-14"):
                common["FireRating"] = "EI 60"
        _pset(model, wall, "Pset_WallCommon", common)
    for door in model.by_type("IfcDoor"):
        if door.Name in ("D-01", "D-14"):
            _pset(model, door, "Clinic_Door", {"Ironmongery": "Set B"})
    for space in model.by_type("IfcSpace"):
        _qto(
            model,
            space,
            "Qto_SpaceBaseQuantities",
            {"NetFloorArea": AREAS[space.Name]},
        )
    return model
