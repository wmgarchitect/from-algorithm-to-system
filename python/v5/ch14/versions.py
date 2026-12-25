"""Two deliveries of the clinic a week apart, and a re-export that
changes nothing and renumbers everything."""

import re
import uuid

import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid

from clinic_full import NAMESPACE, _new, _run, build


def copy(model):
    return ifcopenshell.file.from_string(model.to_string())


def reexport(model, shift=1000):
    """The same model as another export would write it: every
    instance has a new number."""
    text = re.sub(
        r"#(\d+)",
        lambda m: f"#{int(m.group(1)) + shift}",
        model.to_string(),
    )
    return ifcopenshell.file.from_string(text)


def week1():
    return build()


def week2(first):
    """What the team did between the two deliveries."""
    model = copy(first)
    named = {e.Name: e for e in model.by_type("IfcProduct")}
    types = {t.Name: t for t in model.by_type("IfcDoorType")}
    first_storey = named["First"]

    # 1 the fire door now closes itself
    door = named["D-06"]
    for rel in door.IsDefinedBy:
        for p in rel.RelatingPropertyDefinition.HasProperties:
            if p.Name == "SelfClosing":
                p.NominalValue = model.create_entity("IfcBoolean", True)
    # 2 a door was moved along its wall
    point = named["D-02"].ObjectPlacement.RelativePlacement.Location
    point.Coordinates = (7.0, 3.0, 0.0)
    # 3 a door was changed to a wider type
    named["D-07"].OverallWidth = 1.0
    _run(
        model,
        "type.assign_type",
        related_objects=[named["D-07"]],
        relating_type=types["Access 1000"],
    )
    # 4 a window received its classification
    system = model.by_type("IfcClassification")[0]
    _run(
        model,
        "classification.add_reference",
        products=[named["W-G5"]],
        identification="EF_25_30_97",
        name="Windows",
        classification=system,
    )
    # 5 a wall was renamed
    named["PW-G1"].Name = "PW-G1a"
    # 6 the door that bounded nothing was deleted
    _run(model, "root.remove_product", product=named["D-12"])
    # 7 a new door
    new = _new(
        model, "IfcDoor", "D-15", OverallHeight=2.1, OverallWidth=0.9
    )
    _run(
        model,
        "spatial.assign_container",
        products=[new],
        relating_structure=first_storey,
    )
    _run(
        model,
        "type.assign_type",
        related_objects=[new],
        relating_type=types["Single 900"],
    )
    # 8 a window was deleted and drawn again: same name, new identity
    old = named["W-12"]
    _run(model, "root.remove_product", product=old)
    again = _new(model, "IfcWindow", "W-12")
    key = uuid.uuid5(NAMESPACE, "IfcWindow/W-12/redrawn")
    again.GlobalId = ifcopenshell.guid.compress(key.hex)
    _run(
        model,
        "spatial.assign_container",
        products=[again],
        relating_structure=first_storey,
    )
    return model
